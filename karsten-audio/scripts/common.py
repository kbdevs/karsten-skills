"""Shared by the other scripts: the tools' own Python, reading and writing sound, loudness, and the tone of a voice."""

import os
from pathlib import Path
import re
import subprocess
import sys

HOME = Path(os.environ.get("KARSTEN_AUDIO_HOME", Path.home() / ".cache" / "karsten-audio"))


def use_own_python():
    """Switch to the Python that setup.sh prepared, whichever Python started the script."""
    python = HOME / "venv" / "bin" / "python"
    if Path(sys.prefix).resolve() == (HOME / "venv").resolve():
        return
    if not python.exists():
        sys.exit(f"Run this first: sh {Path(__file__).with_name('setup.sh')}")
    os.execv(python, [str(python), *sys.argv])


use_own_python()

import numpy as np  # noqa: E402
from scipy.ndimage import gaussian_filter1d as smooth  # noqa: E402
from scipy.signal import butter, lfilter, sosfiltfilt  # noqa: E402
import soundfile  # noqa: E402

RATE = 48000
STEP = 240  # 5 ms, the step used wherever a level is followed over time
BANDS = np.array([40, 50, 63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000,
                  2500, 3150, 4000, 5000, 6300, 8000, 10000, 12500, 16000], float)


def read(path, start=0.0, end=None):
    """Sound of any audio or video file at 48 kHz. One row per sample, one column per microphone, two at most."""
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True)
    if not probe.stdout.strip():
        sys.exit(f"No sound found in {path}. {probe.stderr.strip()}")
    channels = int(re.findall(r"\d+", probe.stdout)[0])
    command = ["ffmpeg", "-nostdin", "-v", "error"]
    if start:
        command += ["-ss", str(start)]
    if end is not None:
        command += ["-t", str(end - start)]
    command += ["-i", str(path), "-map", "0:a:0", "-ar", str(RATE), "-f", "f32le", "-"]
    data = subprocess.run(command, capture_output=True, check=True).stdout
    return np.frombuffer(data, np.float32).reshape(-1, channels)[:, :2]


def mono(path, start=0.0, end=None):
    return read(path, start, end).mean(1, dtype=np.float64)


def write(path, sound):
    """24-bit WAV, the same in both speakers."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    soundfile.write(str(path), np.column_stack([sound, sound]), RATE, subtype="PCM_24")


def through_ffmpeg(sound, filters):
    """Run a one-channel sound through ffmpeg audio filters."""
    command = ["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i", "-", "-af", filters,
               "-ar", str(RATE), "-ac", "1", "-f", "f32le", "-"]
    data = subprocess.run(command, input=sound.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
    out = np.frombuffer(data, np.float32).astype(np.float64)
    return np.pad(out, (0, max(0, len(sound) - len(out))))[: len(sound)]


def loudness(sound):
    """Loudness in LUFS and highest peak in dB, as heard from two speakers."""
    both = np.column_stack([sound, sound]).astype(np.float32)
    command = ["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", str(RATE), "-ac", "2", "-i", "-",
               "-af", "ebur128=framelog=quiet:peak=true", "-f", "null", "-"]
    text = subprocess.run(command, input=both.tobytes(), capture_output=True, check=True).stderr.decode()
    return float(re.findall(r"I:\s+(\S+) LUFS", text)[-1]), float(re.findall(r"Peak:\s+(\S+) dBFS", text)[-1])


def set_loudness(sound, target=-16.0, ceiling=-1.5):
    """Bring a sound to a loudness without letting any peak pass the ceiling, not even between two samples."""
    gain, limit = target - loudness(sound)[0], ceiling
    for _ in range(6):
        out = through_ffmpeg(sound * 10 ** (gain / 20),
                             f"alimiter=limit={10 ** (limit / 20):.4f}:attack=4:release=60:level=disabled:latency=1")
        level, peak = loudness(out)
        if abs(target - level) < 0.1 and peak <= ceiling + 0.05:
            break
        gain += target - level
        limit -= max(0.0, peak - ceiling)
    return out


def band(sound, low, high, order=4):
    return sosfiltfilt(butter(order, [low, high], "bandpass", fs=RATE, output="sos"), sound)


def as_heard(sound):
    """The K weighting from the loudness standard (BS.1770, 48 kHz)."""
    shelf = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585], sound)
    return lfilter([1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621], shelf)


def levels(sound):
    """Level in dB every 5 ms, and the time in the middle of each step."""
    count = len(sound) // STEP
    power = (sound[: count * STEP].reshape(count, STEP) ** 2).mean(1)
    return 10 * np.log10(power + 1e-14), (np.arange(count) + 0.5) * STEP / RATE


def smooth_db(level, sigma):
    """Smooth a level curve by power, not by decibels."""
    return 10 * np.log10(smooth(10 ** (level / 10), sigma) + 1e-14)


def over_time(gain_db, times, length):
    """A gain curve in dB, stretched to one factor per sample."""
    return 10 ** (np.interp(np.arange(length) / RATE, times, gain_db) / 20)


def ease(low, high, value):
    """0 below low, 1 above high, a soft curve in between."""
    t = np.clip((np.asarray(value, float) - low) / (high - low), 0, 1)
    return t * t * (3 - 2 * t)


def tone(sound):
    """The tone of a voice: the level in each third of an octave, against everything from 200 to 3000 Hz.

    Only the loudest 40% of moments count, so pauses and noise do not. Also returns a finer curve for finding narrow rings."""
    size, hop = 8192, 2048
    sound = np.pad(sound, (0, max(size - len(sound), (size - len(sound)) % hop)))  # so the last words count too
    window, f = np.hanning(size + 1)[:-1], np.fft.rfftfreq(size, 1 / RATE)
    moments = np.lib.stride_tricks.sliding_window_view(sound, size)[::hop]
    batches = [moments[i : i + 256] for i in range(0, len(moments), 256)]  # about ten seconds at a time
    spectra = lambda batch: np.abs(np.fft.rfft(batch * window, axis=1)) ** 2 / window.sum() ** 2
    voice = np.concatenate([spectra(b)[:, (f > 150) & (f < 6000)].sum(1) for b in batches])
    loud = voice >= np.percentile(voice, 60)
    power, count = np.zeros(len(f)), 0
    for i, batch in enumerate(batches):
        keep = loud[i * 256 : i * 256 + len(batch)]
        power += spectra(batch)[keep].sum(0)
        count += keep.sum()
    power /= count
    whole = 10 * np.log10(power[(f > 200) & (f < 3000)].sum() + 1e-20)
    thirds = np.array([10 * np.log10(power[(f >= c / 1.122) & (f < c * 1.122)].sum() + 1e-20) for c in BANDS]) - whole
    fine_f = np.geomspace(150, 9000, 240)
    return thirds, fine_f, np.interp(fine_f, f, 10 * np.log10(smooth(power, 1.0) + 1e-20))

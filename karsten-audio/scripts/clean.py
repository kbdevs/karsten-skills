"""Take the echo and hiss out of a recorded voice, without making a new voice.

  clean.py recording.mp4 clean.wav [--from seconds] [--to seconds]

A voice isolator runs on the left microphone, on the right one, and on both together. The three results are lined up and averaged:
the voice is the same in all of them and adds up, while what each one got wrong is different and mostly cancels. Timing never moves,
so the result still fits the picture."""

import argparse
from pathlib import Path
import warnings

import common as c
import numpy as np

warnings.filterwarnings("ignore")
BLOCK, OVERLAP = 180, 2  # seconds given to the model at once


def isolate(model, sound):
    import torch

    peak = np.abs(sound).max() + 1e-9
    out = np.zeros(len(sound), np.float32)
    size, overlap = BLOCK * c.RATE, OVERLAP * c.RATE
    for start in range(0, max(1, len(sound) - overlap), size - overlap):
        piece = sound[start : start + size]
        voice = model.isolate(torch.from_numpy((piece / peak * 0.5).astype(np.float32)), c.RATE)
        voice = voice.detach().cpu().numpy().reshape(-1)[: len(piece)] * np.float32(peak / 0.5)
        fade = np.ones(len(voice), np.float32)
        if start:
            fade[:overlap] = np.linspace(0, 1, overlap)
        if start + size < len(sound):
            fade[-overlap:] = np.linspace(1, 0, overlap)
        out[start : start + len(voice)] += voice * fade
    return out


def offset(a, b, limit=96):
    """How many samples b is behind a, up to 2 ms: the two microphones may not be equally far from the voice."""
    second, stretch = c.RATE, 30 * c.RATE
    if len(a) > stretch:  # the loudest half minute tells as much as the whole recording
        power = np.add.reduceat(a.astype(np.float64) ** 2, np.arange(0, len(a), second))
        start = int(np.argmax(np.convolve(power, np.ones(30), "valid"))) * second
        a, b = a[start : start + stretch], b[start : start + stretch]
    size = 2 ** int(np.ceil(np.log2(len(a) * 2)))
    both = np.fft.irfft(np.fft.rfft(b, size) * np.conj(np.fft.rfft(a, size)), size)
    near = np.concatenate([both[-limit:], both[: limit + 1]])
    return int(np.argmax(np.abs(near))) - limit


def earlier(sound, samples):
    """Move a sound earlier, or later if samples is negative, with silence at the end that opens up."""
    if not samples:
        return sound
    out = np.zeros_like(sound)
    if samples > 0:
        out[:-samples] = sound[samples:]
    else:
        out[-samples:] = sound[:samples]
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("recording")
    parser.add_argument("out")
    parser.add_argument("--from", dest="start", type=float, default=0.0)
    parser.add_argument("--to", dest="end", type=float)
    args = parser.parse_args()

    sound = c.read(args.recording, args.start, args.end)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)  # before the slow part, so a bad folder fails at once
    together = sound.mean(1)
    versions = [together]
    if sound.shape[1] == 2:
        alike = np.corrcoef(sound[:, 0], sound[:, 1])[0, 1]
        print(f"The two microphones are {alike:.2f} alike.")
        if alike < 0.98:
            versions += [sound[:, 0], sound[:, 1]]

    from inworld import voice_isolation

    model = voice_isolation.VoiceIsolator(model="voice-isolator-v1")  # v1 also removes room echo; v1.5 leaves it in
    cleaned = []
    for i, version in enumerate(versions, 1):
        print(f"Cleaning {i} of {len(versions)}", flush=True)
        cleaned.append(isolate(model, version))
    lead = cleaned[0]
    for i in range(1, len(cleaned)):
        behind = offset(lead, cleaned[i])
        cleaned[i] = earlier(cleaned[i], behind)
        if np.dot(cleaned[i], lead) < 0:
            cleaned[i] = -cleaned[i]
    average = sum(cleaned) / len(cleaned)
    share = [float(np.dot(v, average) / (np.dot(v, v) + 1e-12)) for v in cleaned]  # the same voice level in each before the final average
    voice = sum(v * s for v, s in zip(cleaned, share)) / len(cleaned)

    import soundfile

    soundfile.write(args.out, voice, c.RATE, subtype="FLOAT")
    print(f"{args.out}: {len(voice) / c.RATE:.2f} s from {len(versions)} version{'s' if len(versions) > 1 else ''}. Next: voice.py")


if __name__ == "__main__":
    main()

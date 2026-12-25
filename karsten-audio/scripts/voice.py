"""Give a cleaned voice Karsten's sound: even words, a full and soft tone, steady bass, clear consonants, no sharp S.

  voice.py clean.wav final.wav                     his sound, sound 47
  voice.py clean.wav final.wav --bass -2           a little less bass
  voice.py clean.wav final.wav --middle 1 --treble 1.5
  voice.py clean.wav final.wav --s-sounds -3       softer S sounds
  voice.py clean.wav final.wav --cuts 5.05,59.85   also quiets tiny ticks at these edit points
  voice.py clean.wav final.wav --words words.json  evens out real words, from the timings behind the captions

--bass, --middle, --treble and --s-sounds are changes in dB from his sound. "A little" is about 2 dB. Timing never moves."""

import argparse
import json

import common as c
import numpy as np
from scipy.signal import butter, firwin, firwin2, oaconvolve, sosfiltfilt

# How people sound when they tell a story, in dB per ear-width band. Delaram et al. 2024, J. Acoust. Soc. Am. 156:3056, table II.
STORY_F = np.array([87, 123, 163, 208, 258, 313, 375, 444, 520, 605, 700, 806, 924, 1055, 1201, 1364, 1545, 1747, 1972, 2222, 2501,
                    2812, 3158, 3544, 3973, 4451, 4984, 5577, 6237, 6973, 7793, 8706, 9722], float)
STORY = {
    "male": [53, 53.2, 50.2, 53.4, 53, 51.3, 53.2, 55.7, 55.7, 53.3, 49.5, 46.5, 48.6, 50.2, 51, 50.7, 49.2, 47, 45.7, 45.4, 45.7,
             44.6, 43.1, 41.8, 39.9, 37.7, 37.4, 36.7, 36.5, 37.1, 36.6, 35.3, 34],
    "female": [36.1, 44.6, 52.6, 55.8, 53.8, 50.6, 52.5, 55.5, 55.7, 53.8, 51.6, 49.6, 50.1, 50.4, 50.1, 50.3, 50.5, 48.9, 46.5, 44, 43.4,
               42.8, 40.5, 39, 39.7, 38.3, 37.7, 38.6, 38.9, 39.2, 40.2, 41.1, 39.9],
}

# Karsten's taste, as the change from that natural voice (dB).
POINTS = np.array([50, 80, 125, 200, 400, 1000, 2000, 3150, 5000, 8000, 12500, 16000], float)
TASTE = np.array([-2.7, 0.3, 3.3, 2.0, 0.5, -1.0, -3.5, -5.0, -8.0, -11.0, -16.0, -24.0])
BASS = np.array([1, 1, 1, 0.75, 0.2, 0, 0, 0, 0, 0, 0, 0])
MIDDLE = np.array([0, 0, 0, 0, 0.2, 0.7, 1, 0.8, 0.2, 0, 0, 0])
TREBLE = np.array([0, 0, 0, 0, 0, 0, 0.1, 0.4, 1, 1, 1, 1])


def natural(kind):
    """That table as third-octave levels, on the same scale as common.tone."""
    density = np.array(STORY[kind]) - 10 * np.log10(24.7 * (4.37 * STORY_F / 1000 + 1))
    power = lambda low, high: np.mean(10 ** (np.interp(np.log2(np.linspace(low, high, 400)), np.log2(STORY_F), density) / 10)) * (high - low)
    levels = np.array([10 * np.log10(power(b / 1.122, b * 1.122)) for b in c.BANDS]) - 10 * np.log10(power(200, 3000))
    low = c.BANDS < 87
    levels[low] = levels[c.BANDS == 100][0] - np.array([40, 30, 16, 3])
    levels[-2:] -= np.array([3, 8])
    return levels


def pitch(sound):
    """The usual pitch of the voice, in Hz."""
    low = c.band(sound, 70, 900)[::6]
    rate, size = c.RATE // 6, 720
    found = []
    for start in range(0, len(low) - size, 320):
        piece = low[start : start + size] * np.hanning(size)
        same = np.fft.irfft(np.abs(np.fft.rfft(piece, 4096)) ** 2)[: size // 2]
        first, last = rate // 320, rate // 75
        best = first + int(np.argmax(same[first:last]))
        if same[best] > 0.55 * same[0] and same[0] > 0:
            found.append(rate / best)
    return float(np.median(found)) if found else 125.0


def find_words(sound):
    """Word-sized pieces [start, end], found from the dips in level. A cleaned voice is silent between words, so no transcript is needed."""
    level, times = c.levels(c.band(sound, 150, 6000))
    level = c.smooth_db(level, 2)
    speaking = level > np.percentile(level, 95) - 32
    edges = np.flatnonzero(np.diff(np.r_[0, speaking.astype(int), 0]))
    runs = []
    for start, end in edges.reshape(-1, 2):
        if runs and start - runs[-1][1] < 10:  # a gap shorter than 50 ms is inside a word
            runs[-1][1] = end
        else:
            runs.append([start, end])
    soft = c.smooth_db(level, 4)
    pieces = []
    for start, end in runs:
        if end - start < 8:
            continue
        last = start
        for i in range(start + 1, end - 1):
            if i - last < 44 or end - i < 20 or not soft[i - 1] >= soft[i] < soft[i + 1]:
                continue
            if min(soft[last:i].max(), soft[i : min(end, i + 60)].max()) - soft[i] > 5:
                pieces.append([last, i])
                last = i
        pieces.append([last, end])
    return [(times[a], times[min(b, len(times) - 1)]) for a, b in pieces]


def even_words(sound, words, amount=0.8):
    """What a dialogue editor does by hand: every phrase to the same level, buried words up, shouted words down."""
    power = np.r_[0, np.cumsum(c.as_heard(sound) ** 2)]
    at = lambda t: min(len(sound), int(t * c.RATE))
    level = np.array([10 * np.log10((power[at(b)] - power[at(a)]) / max(1, at(b) - at(a)) + 1e-14) for a, b in words])
    length = np.array([b - a for a, b in words])
    phrases, start = [], 0
    for i in range(1, len(words) + 1):
        if i == len(words) or words[i][0] - words[i - 1][1] > 0.22:
            phrases.append((start, i))
            start = i
    phrase_level = [10 * np.log10(np.average(10 ** (level[a:b] / 10), weights=length[a:b])) for a, b in phrases]
    usual = np.median(np.concatenate([[l] * (b - a) for l, (a, b) in zip(phrase_level, phrases)]))
    gain = np.zeros(len(words))
    for l, (a, b) in zip(phrase_level, phrases):
        against = level[a:b] - l
        up = np.where(against < -2.5, np.minimum(-0.6 * (against + 2.5), 4.5), 0)
        down = np.where(against > 2.5, np.minimum(0.5 * (against - 2.5), 3), 0)
        gain[a:b] = np.clip(-0.85 * (l - usual), -6, 7) + up - down
    times = c.levels(sound)[1]
    middle = np.array([(a[1] + b[0]) / 2 for a, b in zip(words, words[1:])])
    steps = gain[np.searchsorted(middle, times)]
    return sound * c.over_time(c.smooth(steps, 5) * amount, times, len(sound))


def tone_filter(sound, target):
    """The filter that gives this recording the wanted tone, with narrow rings from the room or the microphone flattened."""
    now, fine_f, fine = c.tone(sound)
    change = np.clip(target - now, -24, 30)
    change[c.BANDS < 75] = -30  # rumble
    f = np.geomspace(20, c.RATE / 2, 900)
    octave = 900 / np.log2(c.RATE / 40)
    curve = c.smooth(np.interp(np.log2(f), np.log2(c.BANDS), change), octave / 8)
    step = np.log2(fine_f[1] / fine_f[0])
    rings = c.smooth(fine, 0.05 / step) - c.smooth(fine, 0.45 / step)
    rings = np.where((fine_f > 600) & (fine_f < 8000), np.clip(rings, -3, 6), 0)
    curve -= 0.85 * np.interp(np.log2(f), np.log2(fine_f), rings, 0, 0)
    return firwin2(8191, np.r_[0, f[:-1], c.RATE / 2], 10 ** (np.r_[-60, curve[:-1], curve[-1]] / 20), fs=c.RATE)


def passages(words):
    """Stretches of a few seconds, split at pauses."""
    out, start = [], words[0][0]
    for (_, end), (following, _) in zip(words, words[1:]):
        gap, long = following - end, end - start
        if (gap > 0.35 and long > 3) or (gap > 0.12 and long > 9):
            out.append((start, end))
            start = following
    return out + [(start, words[-1][1])]


def same_tone(sound, words, amount=0.4):
    """Keep the tone the same when the head turns away from the microphone: each passage gets a gentle correction of its own."""
    usual = c.tone(sound)[0]
    parts = passages(words)
    edges = [0.0] + [(a[1] + b[0]) / 2 for a, b in zip(parts, parts[1:])] + [len(sound) / c.RATE]
    out, f = np.zeros(len(sound)), np.geomspace(20, c.RATE / 2, 600)
    for (start, end), left, right in zip(parts, edges, edges[1:]):
        if end - start < 1.5:
            start, end = max(0, start - 2), min(len(sound) / c.RATE, end + 2)
        change = usual - c.tone(sound[int(start * c.RATE) : int(end * c.RATE)])[0]
        change[c.BANDS < 95] = change[c.BANDS == 100]
        change = c.smooth(np.clip(change, -9, 9), 1.6)
        change = np.clip(change - change[(c.BANDS > 250) & (c.BANDS < 1300)].mean(), -5, 5) * amount
        curve = np.interp(np.log2(f), np.log2(c.BANDS), change)
        fir = firwin2(2047, np.r_[0, f[:-1], c.RATE / 2], 10 ** (np.r_[curve[0], curve[:-1], curve[-1]] / 20), fs=c.RATE)
        a, b = max(0, int((left - 0.03) * c.RATE)), min(len(sound), int((right + 0.03) * c.RATE))
        pad = max(0, a - 2048)
        piece = oaconvolve(sound[pad : min(len(sound), b + 2048)], fir, "same")[a - pad : a - pad + b - a]
        fade, weight = int(0.06 * c.RATE), np.ones(b - a)
        if a > 0:
            weight[:fade] = c.ease(0, fade, np.arange(fade))
        if b < len(sound):
            weight[-fade:] = 1 - c.ease(0, fade, np.arange(fade))
        out[a:b] += piece * weight
    return out


def steady_bass(sound, hz, amount=0.4):
    """A room makes the lowest part of a voice swell and vanish from note to note. Hold it at a constant share of the voice."""
    low = c.band(sound, 0.66 * hz, 1.48 * hz, 2)
    bottom, times = c.levels(low)
    body = c.levels(c.band(sound, 1.48 * hz, 900, 2))[0]
    bottom, body = c.smooth_db(bottom, 8), c.smooth_db(body, 8)
    speaking = body > np.percentile(body, 95) - 20
    share = bottom - body
    gain = np.clip(-(share - np.median(share[speaking])) * amount, -5, 5) * speaking
    return sound + low * (c.over_time(c.smooth(gain, 8), times, len(sound)) - 1)


def clear_consonants(sound, lift=2.5, limit=19.0):
    """Quiet consonants up, sharp S sounds down. Vowels are left alone, so the voice gets clearer without getting brighter."""
    low = oaconvolve(sound, firwin(511, 2600, fs=c.RATE), "same")
    high = sound - low
    top, times = c.levels(high)
    top, under = c.smooth_db(top, 0.8), c.smooth_db(c.levels(low)[0], 1.5)
    whole = c.levels(sound)[0]
    speaking = whole > np.percentile(whole, 95) - 30
    voice = 10 * np.log10(c.smooth(10 ** (whole / 10) * speaking, 60) / (c.smooth(speaking.astype(float), 60) + 1e-3) + 1e-12)
    consonant = c.ease(-14, -3, top - under)
    against = top - voice
    up = lift * consonant * c.ease(-40, -30, against) * (1 - c.ease(-17, -9, against))
    down = np.maximum(0, against + limit) * 0.7 * consonant
    return low + high * c.over_time(c.smooth(up - down, 1.1), times, len(sound))


def quiet_ticks(sound, words, cuts):
    """Fade out a tiny click left in the silence at an edit point. Words are never touched."""
    high = sosfiltfilt(butter(4, 3000, "highpass", fs=c.RATE, output="sos"), sound)
    level = lambda a, b: 10 * np.log10((high[max(0, a) : b] ** 2).mean() + 1e-16)
    out, half, fade = sound.copy(), int(0.022 * c.RATE), int(0.006 * c.RATE)
    for cut in cuts:
        a, b = int(cut * c.RATE) - half, int(cut * c.RATE) + half
        if a < 2400 or b + 1400 > len(sound) or any(s - 0.012 < cut < e + 0.02 for s, e in words):
            continue
        if max(level(k, k + 144) for k in range(a, b - 144, 72)) > max(level(a - 2400, a - 480), level(b + 480, b + 1400)) + 6:
            window = np.ones(b - a)
            window[:fade] = c.ease(0, fade, np.arange(fade))
            window[-fade:] = 1 - window[:fade]
            out[a:b] *= 1 - 0.92 * window
    return out


def shift(before, after):
    """How far the words moved, in ms. It should be 0."""
    a, b = (np.log(np.sqrt(10 ** (c.levels(x)[0] / 10)) + 1e-4) for x in (before, after))
    if len(a) < 120:  # under 0.6 s there is nothing to compare
        return 0
    a, b = a - a.mean(), b - b.mean()
    scores = [np.dot(a[40:-40], b[40 + d : len(b) - 40 + d]) for d in range(-39, 40)]
    return (int(np.argmax(scores)) - 39) * 5


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("clean")
    parser.add_argument("out")
    for name in ("bass", "middle", "treble", "s-sounds"):
        parser.add_argument(f"--{name}", type=float, default=0.0)
    parser.add_argument("--voice", choices=["male", "female"], help="which natural voice to aim at; chosen by pitch if left out")
    parser.add_argument("--loudness", type=float, default=-16.0, help="LUFS")
    parser.add_argument("--cuts", default="", help="edit points in seconds, separated by commas")
    parser.add_argument("--words", help="JSON list of [word, start, end] or [start, end], in seconds")
    args = parser.parse_args()

    start = c.mono(args.clean)
    sound = start * 0.1 / np.sqrt((start**2).mean() + 1e-20)
    if args.words:
        words = sorted(tuple(w[-2:]) for w in json.load(open(args.words)))
    else:
        words = find_words(sound)
    if len(words) < 3:
        raise SystemExit("No speech found.")
    hz = pitch(sound)
    kind = args.voice or ("female" if hz > 165 else "male")
    print(f"Pitch about {hz:.0f} Hz, aiming at a {kind} voice. {len(words)} {'words' if args.words else 'word-sized pieces'} in {len(sound) / c.RATE:.1f} s.")

    if args.cuts:
        sound = quiet_ticks(sound, words, [float(t) for t in args.cuts.split(",")])
    taste = TASTE + args.bass * BASS + args.middle * MIDDLE + args.treble * TREBLE
    target = natural(kind) + np.interp(np.log2(c.BANDS), np.log2(POINTS), taste)
    sound = even_words(sound, words)
    sound = oaconvolve(sound, tone_filter(sound, target), "same")
    sound = same_tone(sound, words)
    sound = steady_bass(sound, hz)
    sound = clear_consonants(sound, limit=19.0 - args.s_sounds)
    sound = sound * 10 ** ((-20 - c.loudness(sound)[0]) / 20)
    sound = c.through_ffmpeg(sound, "acompressor=threshold=-23dB:ratio=1.96:attack=12:release=140:knee=8")
    sound = c.set_loudness(sound, args.loudness)
    c.write(args.out, sound)
    level, peak = c.loudness(sound)
    print(f"{args.out}: {level:.1f} LUFS, peak {peak:.1f} dB, same length: {len(sound) == len(start)}, words moved by {shift(start, sound)} ms")


if __name__ == "__main__":
    main()

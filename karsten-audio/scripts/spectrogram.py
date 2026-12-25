"""Draw the same words from several versions, one under the other.

  spectrogram.py picture.png --from 0 --to 5 "Raw camera sound=camera.wav" "Sound 23=old.wav" "Sound 47=new.wav"

What to look for: haze between the words is echo and hiss. Clean speech has solid words with dark gaps around them. Bright, unbroken
horizontal lines that ignore the words are rings from the room or the microphone. An empty bottom is a thin voice, an empty top a dull one."""

import argparse
from pathlib import Path

import common as c
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import stft

WIDTH, HEIGHT, LEFT, GAP = 1800, 360, 130, 74
COLOURS = np.array([[0, 0, 4], [40, 11, 84], [101, 21, 110], [159, 42, 99], [212, 72, 66], [245, 125, 21], [250, 193, 39], [252, 255, 164]], float)


def font(size):
    for name in ("/System/Library/Fonts/HelveticaNeue.ttc", "DejaVuSans.ttf", "Arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


def spectrum(sound):
    """Levels in dB, with every version brought to the same loudness first."""
    sound = sound * 10 ** ((-16 - c.loudness(sound)[0]) / 20)
    f, _, values = stft(sound, c.RATE, nperseg=int(0.030 * c.RATE), noverlap=int(0.028 * c.RATE), nfft=4096)
    return f, 10 * np.log10(np.abs(values) ** 2 + 1e-16)


def picture(f, level, brightest):
    level = level - brightest
    rows = np.interp(np.geomspace(12000, 80, HEIGHT), f, np.arange(len(f)))
    low = rows.astype(int)
    share = (rows - low)[:, None]
    level = level[low] * (1 - share) + level[np.minimum(low + 1, len(f) - 1)] * share
    scaled = np.clip((level + 66) / 66, 0, 1) * (len(COLOURS) - 1)
    base = np.minimum(scaled.astype(int), len(COLOURS) - 2)
    share = (scaled - base)[..., None]
    pixels = COLOURS[base] * (1 - share) + COLOURS[base + 1] * share
    return Image.fromarray(pixels.astype(np.uint8)).resize((WIDTH, HEIGHT), Image.LANCZOS)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out")
    parser.add_argument("versions", nargs="+", metavar="label=file")
    parser.add_argument("--from", dest="start", type=float, default=0.0)
    parser.add_argument("--to", dest="end", type=float, required=True)
    args = parser.parse_args()

    if not 0.2 <= args.end - args.start <= 60:
        parser.error("choose a stretch between 0.2 and 60 seconds. A few seconds are the easiest to read")
    labels, paths = zip(*(version.rsplit("=", 1) for version in args.versions))
    spectra = [spectrum(c.mono(path, args.start, args.end)) for path in paths]
    brightest = max(-100.0, *(np.percentile(level, 99.8) for _, level in spectra))  # one scale, so the colours can be compared

    image = Image.new("RGB", (WIDTH + LEFT + 30, 30 + len(args.versions) * (HEIGHT + GAP)), (14, 14, 16))
    draw = ImageDraw.Draw(image)
    y = 64
    for label, (f, level) in zip(labels, spectra):
        draw.text((LEFT, y - 40), label, font=font(28), fill=(235, 235, 235))
        image.paste(picture(f, level, brightest), (LEFT, y))
        for hz, name in ((125, "bass"), (1500, "middle"), (6000, "treble")):
            row = y + HEIGHT - 1 - np.interp(np.log(hz), np.log(np.geomspace(80, 12000, HEIGHT)), np.arange(HEIGHT))
            draw.text((18, row - 14), name, font=font(24), fill=(170, 170, 175))
        y += HEIGHT + GAP
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    image.save(args.out)
    print(args.out)


if __name__ == "__main__":
    main()

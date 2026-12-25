"""Make listening clips to choose from, all at the same loudness.

  clips.py choices --from 0 --to 13 --row-to 8 "23=the sound now=old.wav" "24=less treble=a.wav" "25=more bass=b.wav"

Writes one MP3 per version (24-less-treble.mp3) and one that plays them all in a row with the number spoken before each
(on a Mac). The row uses a shorter stretch, so twenty versions stay listenable. Put the sound he has now first."""

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

import common as c
import numpy as np


def save(path, sound):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(c.RATE), "-ac", "2", "-i", "-",
                    "-c:a", "libmp3lame", "-b:a", "320k", str(path)],
                   input=np.column_stack([sound, sound]).astype(np.float32).tobytes(), check=True)


def ending(sound, seconds=0.06):
    fade = min(int(seconds * c.RATE), len(sound))
    sound = sound.copy()
    if fade:
        sound[-fade:] *= np.linspace(1, 0, fade)
    return sound


def spoken(text):
    if not shutil.which("say"):
        return np.zeros(int(0.8 * c.RATE))
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run(["say", "-o", f"{folder}/number.aiff", text], check=True)
        voice = c.mono(f"{folder}/number.aiff")
    voice = voice * 10 ** ((-19 - c.loudness(np.tile(voice, 3))[0]) / 20)
    return np.concatenate([np.zeros(int(0.25 * c.RATE)), np.clip(voice, -0.8, 0.8), np.zeros(int(0.15 * c.RATE))])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path)
    parser.add_argument("versions", nargs="+", metavar="number=name=file")
    parser.add_argument("--from", dest="start", type=float, default=0.0)
    parser.add_argument("--to", dest="end", type=float, required=True)
    parser.add_argument("--row-to", type=float, help="end of the shorter stretch used in the row")
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=True)

    row, numbers = [], []
    for version in args.versions:
        number, name, path = version.split("=", 2)
        if not re.fullmatch(r"\w+", number):
            parser.error(f"use a plain number before the first =, not {number!r}")
        sound = c.set_loudness(c.mono(path, args.start, args.end))
        slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
        save(args.folder / f"{number}-{slug}.mp3", ending(sound))
        print(f"{number}-{slug}.mp3: {c.loudness(sound)[0]:.1f} LUFS")
        short = c.set_loudness(sound[: int(((args.row_to or args.end) - args.start) * c.RATE)])  # matched again, or a loud start would win
        row += [spoken(number), ending(short, 0.08), np.zeros(int(0.35 * c.RATE))]
        numbers.append(number)
    if len(numbers) > 1:
        out = args.folder / f"in-a-row-{numbers[0]}-to-{numbers[-1]}.mp3"
        save(out, np.concatenate(row))
        print(f"{out.name}: {sum(map(len, row)) / c.RATE:.0f} s")


if __name__ == "__main__":
    main()

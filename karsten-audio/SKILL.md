---
name: karsten-audio
description: Clean up, level and tone a recorded voice until it sounds great to a person, with the sound Karsten picked. Use for talking-head videos, camera or phone recordings, podcasts and voice-overs that sound tinny, echoey, hissy, thin, muffled, uneven, too bright or unclear. Also use to make sound options for him to choose from, to act on notes like “less bright” or “a little less bass”, and to judge a mix you can’t hear.
---

# Karsten Audio

## Check for updates first

At the start of each use, run `python3 scripts/update.py` from the folder that contains this file. It checks the `karsten-audio` folder on `main` in [kbdevs/karsten-skills](https://github.com/kbdevs/karsten-skills) and updates an unmodified installation. If it reports `Updated`, reread this file and any guides already open. Check only once per use, even after a reload.

If the check fails or skips an update, use the installed copy. Preserve local edits. Never ask for credentials just to run this check.

## What he wants to hear

- **Clear words come first,** above all in the opening line.
- **Full and soft.** Real bass, a relaxed middle, little treble, quiet S sounds, no hiss and no echo. His pick is sound 47, the default in `scripts/voice.py`.
- **His own recording.** He turned down an AI-rebuilt voice that had the best scores, because it didn't sound like him. Filters that take away echo and noise are fine. Models that generate speech are not.

## Work in this order

1. **Ask for a closer recording.** A phone or a clip-on microphone near the mouth beats any repair. If the camera's own sound is all there is, carry on.
2. **Look before you change anything.** Draw the opening line with `spectrogram.py`, next to a reference he likes if there is one. Haze between the words is echo and hiss. An empty bottom and an empty top are what make a voice tinny.
3. **Clean the untouched recording, once.** `clean.py` filters each microphone on its own, when the two hear different things, and averages the results. Never run another noise or echo remover before it. That cost more quality than any later step could win back.
4. **Shape it.** `voice.py` evens out the words, brings back the bottom, softens the top, keeps every passage in the same tone and sets the loudness.
5. **Check it**, then **let him choose.** Both are covered below.

```sh
sh scripts/setup.sh                                  # the first time only
python3 scripts/clean.py recording.mp4 clean.wav     # about 40 s per minute of stereo sound on an M3 Max
python3 scripts/voice.py clean.wav final.wav         # his sound
```

The scripts read any video or audio file and never move the timing, so the result drops back under the picture. For an edited video, use the sound of the original takes. Pass the edit points with `--cuts` and the word timings behind the captions with `--words`. `voice.py` needs about 8 GB of memory for a 19-minute recording, so split anything much longer at a pause. Read `references/recipe.md` before you change a step or rebuild the sound in another tool.

## Turn his words into changes

| He says | What to change |
| --- | --- |
| too bright, less treble | Check the bass first, since a thin voice also seems bright. Then `--treble -3`, and `--middle -1` if that isn't enough. |
| tinny | Bring back both ends and remove the echo. Cutting treble alone makes it dull and still tinny. |
| hissy | Clean again from the untouched recording. If only the S sounds hiss, `--s-sounds -3`. |
| more bass, a little less bass | `--bass 3`, `--bass -2`. |
| muffled, can't make out the words | Look for echo first. Then `--middle 2 --treble 2`. |
| doesn't sound like me | Go back to the untouched recording and drop anything that generates speech. |

“A little” is about 2 dB, “less” 3 to 4, “a lot less” 6 or more. For a small note, change only that. Make the version he asked for and one a step further. Given three strengths once, he took the strongest.

## Let him choose

- Send audio files, not video clips, while the sound is still open.
- Give every version a number and never reuse one. Put the sound he has now first.
- Keep every version at the same loudness, because louder always seems better. `clips.py` does this. It also makes one file that plays them in a row, on a Mac with the number spoken before each.
- Make ten to twenty versions when he asks for a wide search, and two or three when he is close. In a wide search, vary one thing per group, such as tone in one group and cleaning in the other, so he can pick one from each.
- Name your pick and the reason in one line. Say that you can't hear it and what you measured instead. His ear decides.

```sh
python3 scripts/clips.py choices --from 0 --to 13 --row-to 8 "46=darker=a.wav" "47=a little less bass=b.wav"
```

## Judge it without hearing it

```sh
python3 scripts/spectrogram.py look.png --from 0 --to 5 "Raw=recording.mp4" "New=final.wav"
python3 scripts/rate.py --say "the exact words in that stretch" --from 0 --to 5 raw=recording.mp4 46=a.wav 47=b.wav
```

`rate.py` compares how clearly the words come across on headphones and on a phone in a noisy room, what listeners would likely score it, how bright it seems and how close it stays to his voice. Use it to drop weak versions and catch damage. Run it on five seconds or more, on the same words for every version. Compare numbers only within one run.

To compare cleaning methods, run each cleaned file through `voice.py` first. They then share one tone and loudness, and only the cleaning differs. When you build a new chain, add one step at a time and keep only the steps that help.

## Check before you send

- **Words.** Transcribe the finished sound and compare it with the script. Look closely at short words like “it” and “a”, which cleaners soften first.
- **Timing.** `voice.py` prints how far the words moved. It has to be 0 ms, with the length unchanged.
- **Voice.** The `you` column should stay close to a version he already approved. The rebuilt voice he rejected was about 0.1 lower.
- **Level.** -16 LUFS with peaks at or below -1.5 dB. No ticks in the silence at the cuts.
- **The real file.** Take the sound back out of the finished video and run these checks on that.

## Mistakes to avoid

- Making everything darker. It hides hiss and then hides the words. On a phone in a noisy room, the darkest versions were about a quarter as clear as sound 23, the one before them.
- Fixing echo with an equalizer. No tone setting removes it.
- Stacking cleaners. The same isolator scored 7.3 out of 10 on the raw sound and 5.9 after another cleaner.
- Cutting the gaps to dead silence. The voice sounds chopped.
- Checking only on headphones. Every version scored about the same there. The differences show up on a phone in noise.
- Trusting one score. Look for agreement between separate tests, then let him listen.

`references/how-it-was-found.md` has the experiments behind all of this, with the numbers, the wrong turns and the sources. Read it before you repeat a search or replace a tool.

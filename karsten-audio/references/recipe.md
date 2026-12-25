# The recipe behind sound 47

These are the steps in `clean.py` and `voice.py`, in order. The order matters: clean before you add any gain, because gain added earlier lifts the echo and hiss too.

## 1. Clean

- Run the [Inworld voice isolator](https://github.com/inworld-ai/voice-isolator), model `voice-isolator-v1`, on the two microphones together, on the left one and on the right one. If the two are more than 0.98 alike, once is enough. Use v1. It also removes room echo, which v1.5 leaves in.
- Line the results up, match their level and average them. The voice adds up. What each pass got wrong mostly cancels.
- Start from the untouched recording. The isolator masks what isn't the voice. It doesn't generate speech.

## 2. Even out the words

What a dialogue editor does by hand with clip gain, before any compression.

- Move each phrase 85% of the way to the usual level, by at most 7 dB up or 6 dB down. A pause longer than 0.22 s starts a new phrase.
- Lift a word that sits more than 2.5 dB under its phrase by 60% of the excess, up to 4.5 dB. Lower one that sticks out by half the excess, up to 3 dB.
- Apply 80% of all that, and glide between words over about 50 ms.

In Karsten's videos the opening words needed this most. “My name is” nearly disappeared in noise.

## 3. Set the tone

Measure the tone of the loudest 40% of moments in thirds of an octave. Then filter it toward a natural speaking voice plus Karsten's taste. The natural voice is the average for men or women telling a story, from table II in [Delaram et al. 2024](https://doi.org/10.1121/10.0034231).

| Frequency (Hz) | 80 | 125 | 200 | 400 | 1000 | 2000 | 3150 | 5000 | 8000 | 12500 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| His taste against a natural voice (dB) | +0.3 | +3.3 | +2 | +0.5 | -1 | -3.5 | -5 | -8 | -11 | -16 |

- Cut everything under 75 Hz. Limit the filter to 30 dB up and 24 dB down. A camera microphone can need more than 25 dB at 125 Hz, and that only works after cleaning.
- Flatten narrow rings between 600 Hz and 8 kHz by 85% of how far they stick out. They come from the room and the microphone.

## 4. Keep it the same throughout

- **Every passage.** A voice gets duller when the head turns away. Correct each stretch of a few seconds, split at pauses, toward the overall tone, by 40% of the difference and at most 2 dB.
- **The bottom.** A room makes low notes swell and vanish. Hold the band from 0.66 to 1.48 times the voice's pitch at a constant share of the voice, by 40% of the deviation and at most 5 dB.

## 5. Consonants and S sounds

Above 2.6 kHz, act only while a consonant is sounding. Vowels stay as they are, so the voice gets clearer without getting brighter.

- Lift quiet consonants by up to 2.5 dB.
- Hold S sounds 19 dB under the voice, by 70% of whatever is above that. `--s-sounds -3` makes it 22.

## 6. Finish

- Compress lightly: ratio 2:1, threshold -23 dB with the voice at -20 LUFS, 12 ms attack, 140 ms release, 8 dB knee.
- Set -16 LUFS with peaks at -1.5 dB. Social video guides often suggest -14, but Karsten chose his sound at -16.

## If the voice isn't Karsten's

`voice.py` measures the pitch and picks the men's or women's average. Override it with `--voice`. The taste curve was chosen by one person for one voice, so offer a few versions around it with `--bass`, `--middle` and `--treble`.

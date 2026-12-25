# How this sound was found

The recordings were talking-head videos shot with a camera a few meters away in a room with brick walls. The only sound came from the camera's own two microphones: thin, echoey and hissy. It took 47 numbered versions. The notes and scores below are from those rounds, so you can start from the end of the search and not the beginning.

## The rounds

1. **A rebuilt voice.** A speech model remade the voice from the recording. It scored best on every quality test at the time. He rejected it at once: it didn't sound like him.
2. **Ten ordinary treatments of the raw sound.** He liked “less echo, warm” but wanted it less bright.
3. **Ten darker versions, then three small steps.** He picked the one closest to a video he likes, then asked for less tinny and less hissy. Given three strengths, he took the strongest. That was sound 23.
4. **Twenty versions of a new recording,** ten tones and ten ways of cleaning. The dark ones hid the hiss and the words with it.
5. **Clarity first.** He asked for the version that says the opening line most clearly, made to sound great to a person. That led to the clean chain in this skill and sound 44, with a brighter and a darker neighbor.
6. **His pick.** The darker neighbor with a little less bass. The bass target came down 2.7 dB and nothing else moved. That is sound 47.

## What the tests showed

**Cleaning mattered most.** Every method was filtered to the same tone and set to the same loudness, and no other step ran.

| Cleaning | Clear in a noisy room (0-100) | Production (1-10) | Listener rating (1-5) |
| --- | --- | --- | --- |
| none | 60 | 5.8 | 2.9 |
| two-microphone echo reduction (WPE) | 82 | 5.8 | 3.1 |
| the echo remover under sound 23 (a MelBand model) | 90 | 5.9 | 3.5 |
| that, then DeepFilterNet | 91 | 6.0 | 3.7 |
| that, then the Mac's own voice isolation | 91 | 5.9 | 3.7 |
| that, then the Inworld isolator | 90 | 5.9 | 3.5 |
| **the Inworld isolator on the raw sound** | **95** | **7.3** | **4.5** |
| the reference video | | 7.1 | 3.8 |

Compare the two Inworld rows. The same isolator lost its whole advantage when another cleaner ran first.

**Tone was a trade between warmth and words.** On the clean sound, warmer versions kept their ratings (7.2 to 7.4, and 4.3 to 4.5) and slowly lost clarity in loud noise: 84 for a natural tone, 77, 65, then 50 for the warmest. Before the better cleaning, the same kind of darkening fell from 81 to 21 in a noisy room.

**Brightness lined up with his notes.** Measured as sharpness, the version he liked but wanted less bright was 1.47. “Good, a little less tinny” was 1.28. Sound 23 was 1.11. Sound 47 is 0.95.

**The small steps added up.** Evening out words, matching passages, steadying the bass, lifting consonants and light compression raised clarity in loud noise from 77 to 85. Most cost a little polish, so they run at reduced strength.

## Wrong turns

- **Blaming the upper middle.** Against older averages from the 1990s, the voice looked 5 dB too strong around 1 to 2 kHz. Newer measurements put it about right. What was missing was both ends: about 15 dB at 125 Hz and 8 to 15 dB above 4 kHz. A voice with only a middle sounds like a phone call.
- **Darkening to hide hiss.** Cleaning removes hiss. Darkening removes consonants.
- **Never retesting an early choice.** The old echo remover helped at first, so it stayed in the chain through sound 43. Test the oldest step again when a better tool arrives.

## Tried, and not worth keeping

Longer two-microphone echo reduction and a beam aimed at the voice before the isolator. Running the echo remover twice. Mixing a little of the room back under the words. None of them moved clarity in a noisy room by more than a point, or a rating by more than 0.2. Word timings are optional too: finding words from the dips in level costs about one point of clarity in noise.

## How the tests work

- **Clarity.** A speech recognition model gets the exact words and reports how sure it is of each letter, first on the clean sound, then through a simulated phone speaker with crowd noise.
- **Listener scores.** [Audiobox Aesthetics](https://github.com/facebookresearch/audiobox-aesthetics) and [DistillMOS](https://github.com/microsoft/Distill-MOS) were trained on people's ratings. Both like a rebuilt voice, so they can't replace his ear.
- **Voice match.** A speaker recognition model compares each version with the untouched recording. Two different passages of the same person score about 0.93. Sound 47 scored 0.93 and the rejected rebuild 0.84.

## Sources

- [Moore and Tan 2003](https://pubmed.ncbi.nlm.nih.gov/12880052/): speech sounds clearly worse once it loses what lies below about 200 Hz or above about 11 kHz, and telephone sound rates very poorly. Tilting the tone costs about the same in either direction.
- [Delaram et al. 2024](https://doi.org/10.1121/10.0034231): the average tone of men's and women's speech.
- [Dialogue mixing for picture](https://www.production-expert.com/production-expert-1/professional-techniques-for-mixing-dialogue-for-picture) and [a spoken-word chain](https://violetrecording.com/how-to-mix-spoken-word-vocals/): clean first, then level, then tone, then light 2:1 to 3:1 compression.
- [Leveling before compression](https://audizer.com/guides/how-to-level-a-vocal-before-compression/): how far to move single words.
- [Consonant boosts](https://link.springer.com/article/10.1007/s10772-014-9254-4) and [Zorila et al. 2012](https://www.isca-archive.org/interspeech_2012/zorila12_interspeech.pdf): lifting weak speech sounds makes words easier to follow in noise.

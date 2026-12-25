"""Compare versions of the same voice without hearing them.

  rate.py --say "the words spoken in this stretch, numbers written as words" --from 0 --to 5 \\
          raw=camera.wav 1=first.wav 2=second.wav

The first file must be the untouched recording. Every version is measured at the same loudness, over the same seconds.

  quiet, noise, loud   how clearly the words come across (0-100): on headphones, on a phone in a noisy room, in a loud one.
                       A speech model knows the words and says how sure it is of every letter it hears.
  production, rating   what people would score the sound (1-10 and 1-5), from two models trained on listener ratings
  bright               how bright it seems to the ear (sharpness, after Zwicker); lower is darker
  you                  how close the voice stays to the untouched recording (1.00 = the same person sounding the same)

These narrow the options. They do not pick the winner: Karsten once turned down the version with the best scores."""

import argparse
import contextlib
import io
import logging
import re
import warnings

import common as c
import numpy as np
from scipy.signal import butter, resample_poly, sosfilt, stft

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

PHONE = np.vstack([butter(4, 420, "highpass", fs=16000, output="sos"), butter(2, 7000, "lowpass", fs=16000, output="sos")])


def crowd(length, seed):
    """Noise with the spectrum of a room full of people, rising and falling like one."""
    rng = np.random.default_rng(seed)
    f = np.maximum(np.fft.rfftfreq(length, 1 / 16000), 20)
    shape = np.interp(np.log2(f), np.log2([20, 80, 125, 500, 1000, 2000, 4000, 8000]), [-40, -15, -4, 0, -8, -13, -17, -19])
    noise = np.fft.irfft(np.fft.rfft(rng.standard_normal(length)) * 10 ** (shape / 20), length)
    steps = np.arange(0, length + 4000, 2000)
    noise *= np.interp(np.arange(length), steps, 1 + 0.45 * rng.standard_normal(len(steps)).clip(-1.6, 1.6))
    return noise / np.sqrt((noise**2).mean())


class Clarity:
    def __init__(self, words):
        import torch
        import torchaudio

        bundle = torchaudio.pipelines.WAV2VEC2_ASR_LARGE_LV60K_960H
        self.torch = torch
        self.device = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
        self.model = bundle.get_model().eval().to(self.device)
        letters = {letter: i for i, letter in enumerate(bundle.get_labels())}
        self.words, self.ids, self.owner = words, [], []
        for i, word in enumerate(words):
            for letter in word + ("|" if i < len(words) - 1 else ""):  # | is the gap between two words
                self.ids.append(letters[letter])
                self.owner.append(i if letter != "|" else -1)

    def align(self, chance):
        """Best path of the known letters through the model's guesses (CTC, 0 is blank). Returns how sure it was of each letter."""
        states = [0]
        for i in self.ids:
            states += [i, 0]
        states, steps = np.array(states), len(chance)
        score = np.full(len(states), -np.inf)
        score[:2] = chance[0, states[:2]]
        back = np.zeros((steps, len(states)), int)
        skip = np.r_[False, False, (states[2:] != 0) & (states[2:] != states[:-2])]
        for t in range(1, steps):
            options = np.stack([score, np.r_[-np.inf, score[:-1]], np.where(skip, np.r_[-np.inf, -np.inf, score[:-2]], -np.inf)])
            back[t] = options.argmax(0)
            score = options.max(0) + chance[t, states]
        state = len(states) - 1 if score[-1] >= score[-2] else len(states) - 2
        heard = [[] for _ in self.ids]
        for t in range(steps - 1, -1, -1):
            if states[state]:
                heard[(state - 1) // 2].append(np.exp(chance[t, states[state]]))
            state -= back[t, state]
        return np.array([np.mean(h) if h else 0.0 for h in heard])

    def __call__(self, sounds):
        torch = self.torch
        batch = torch.tensor(np.stack(sounds), dtype=torch.float32)
        batch = (batch - batch.mean(1, keepdim=True)) / (batch.std(1, keepdim=True) + 1e-7)
        with torch.inference_mode():
            chances = torch.log_softmax(self.model(batch.to(self.device))[0], -1).cpu().numpy()
        out = []
        for chance in chances:
            sure = self.align(chance)
            out.append([100 * np.mean([s for s, o in zip(sure, self.owner) if o == i]) for i in range(len(self.words))])
        return np.array(out)


class Listeners:
    def __init__(self):
        import distillmos
        from audiobox_aesthetics.infer import initialize_predictor

        self.production = initialize_predictor()
        self.rating = distillmos.ConvTransformerSQAModel().eval()

    def __call__(self, sound):
        import torch

        full = torch.tensor(sound, dtype=torch.float32)[None]
        low = torch.tensor(resample_poly(sound, 1, 3), dtype=torch.float32)[None]
        with torch.inference_mode():
            return self.production.forward([{"path": full, "sample_rate": c.RATE}])[0]["PQ"], float(self.rating(low))


class Speaker:
    def __init__(self):
        from huggingface_hub import hf_hub_download
        import onnxruntime

        path = hf_hub_download("Wespeaker/wespeaker-voxceleb-resnet34-LM", "voxceleb_resnet34_LM.onnx")
        self.session = onnxruntime.InferenceSession(path, providers=["CPUExecutionProvider"])

    def __call__(self, sound):
        import torch
        import torchaudio

        low = resample_poly(sound, 1, 3)
        low = torch.tensor(low / np.abs(low).max() * 0.7, dtype=torch.float32)[None]
        features = torchaudio.compliance.kaldi.fbank(low * 32768, num_mel_bins=80, frame_length=25, frame_shift=10,
                                                     sample_frequency=16000, window_type="hamming")
        features = (features - features.mean(0))[None].numpy()
        voice = self.session.run(None, {self.session.get_inputs()[0].name: features})[0][0]
        return voice / np.linalg.norm(voice)


def brightness(sound):
    """Average sharpness of the voiced moments, at a normal listening level."""
    z = np.arange(0.5, 24, 0.5)
    hz = 1960 * (z + 0.53) / (26.28 - z)
    f, _, spectrum = stft(sound * 10 ** (-13 / 20) / 2e-5, c.RATE, nperseg=2048, noverlap=1024)
    power = np.abs(spectrum) ** 2 * 2
    bark = 26.81 * f / (1960 + f) - 0.53
    ear = np.interp(z, [0, 10, 12, 14, 16, 18, 20, 22, 24], [0, 0, 1, 2, 4, 5, 2, -4, -12])
    k = hz / 1000
    silent = 3.64 * k**-0.8 - 6.5 * np.exp(-0.6 * (k - 3.3) ** 2) + 1e-3 * k**4
    level = np.array([10 * np.log10(power[(bark >= b - 0.5) & (bark < b + 0.5)].sum(0) + 1e-9) for b in z]) + ear[:, None]
    for i in range(1, len(z)):  # loud low sounds hide part of what lies above them
        level[i] = np.maximum(level[i], level[i - 1] - 0.5 * np.clip(24 + 230 / hz[i] - 0.2 * level[i - 1], 5, 40))
    loud = 0.08 * (10 ** (silent / 10)[:, None]) ** 0.23 * (np.maximum(0.5 + 0.5 * 10 ** ((level - silent[:, None]) / 10), 1) ** 0.23 - 1)
    total = loud.sum(0) * 0.5
    weight = np.where(z < 15.8, 1, 0.066 * np.exp(0.171 * z))
    sharp = 0.11 * (loud * (weight * z)[:, None]).sum(0) * 0.5 / (total + 1e-9)
    hiss = power[(f > 4000) & (f < 10000)].sum(0) / (power[(f > 150) & (f < 10000)].sum(0) + 1e-12)
    return sharp[(total > np.percentile(total, 40)) & (hiss < 0.15)].mean()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--say", required=True, help="the exact words in this stretch")
    parser.add_argument("--from", dest="start", type=float, default=0.0)
    parser.add_argument("--to", dest="end", type=float, required=True)
    parser.add_argument("versions", nargs="+", metavar="name=file")
    args = parser.parse_args()
    if re.search(r"\d", args.say):
        parser.error("write numbers in --say as words")
    words = re.sub(r"[^A-Z' ]", " ", args.say.upper()).split()

    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        clarity, listeners, speaker = Clarity(words), Listeners(), Speaker()
    print(f"{'':16s} quiet  noise   loud | production  rating | bright |   you | least clear in noise")
    original = None
    for version in args.versions:
        name, path = version.split("=", 1)
        sound = c.mono(path, args.start, args.end)
        sound = sound * 10 ** ((-16 - c.loudness(sound)[0]) / 20)
        low = resample_poly(sound, 1, 3)
        noises = [crowd(len(low), seed) * 0.063 for seed in range(5)]
        heard = clarity([low] + [sosfilt(PHONE, low + n * 0.5) for n in noises] + [sosfilt(PHONE, low + n) for n in noises])
        noisy = heard[1:6].mean(0)
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            production, rating = listeners(sound)
            voice = speaker(sound)
        original = voice if original is None else original
        worst = ", ".join(f"{words[i].lower()} {noisy[i]:.0f}" for i in np.argsort(noisy)[:3])
        print(f"{name:16s} {heard[0].mean():5.1f}  {noisy.mean():5.1f}  {heard[6:].mean():5.1f} | {production:10.2f}  {rating:6.2f} |"
              f" {brightness(sound):6.2f} | {original @ voice:5.2f} | {worst}", flush=True)


if __name__ == "__main__":
    main()

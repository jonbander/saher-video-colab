#!/usr/bin/env python3
"""Create conservative pitch-shift auditions from Maha's original WAV.

These are listening tests only. Pitch shifting also shifts formants and does not
turn an adult voice into a real child's voice. Keep the original untouched.
"""
import argparse
from pathlib import Path

import librosa
import numpy as np
import soundfile as sf

PRESETS = {
    "A": ("A_soft_childlike_plus1p5st.wav", 1.5),
    "B": ("B_childlike_plus2p5st.wav", 2.5),
    "C": ("C_bright_childlike_plus3p5st.wav", 3.5),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_wav", help="Original reference WAV; never overwritten")
    parser.add_argument("--outdir", default="maha_voice_tests")
    args = parser.parse_args()

    audio, sr = sf.read(args.input_wav)
    if audio.ndim > 1:
        audio = audio.mean(axis=1)
    audio = audio.astype(np.float32)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    outputs = []
    for label, (filename, semitones) in PRESETS.items():
        shifted = librosa.effects.pitch_shift(
            audio, sr=sr, n_steps=semitones, bins_per_octave=12,
            res_type="soxr_hq"
        )
        peak = float(np.max(np.abs(shifted)))
        if peak:
            shifted *= 0.89 / peak
        path = outdir / filename
        sf.write(path, shifted, sr, subtype="PCM_16")
        outputs.append((label, path, shifted))

    silence = np.zeros(int(1.2 * sr), dtype=np.float32)
    parts = []
    for _, _, signal in outputs:
        parts.extend([signal, silence])
    comparison = np.concatenate(parts[:-1])
    comparison_path = outdir / "Maha_ABC_comparison.wav"
    sf.write(comparison_path, comparison, sr, subtype="PCM_16")

    print("Original preserved:", args.input_wav)
    for label, path, _ in outputs:
        print(f"{label}: {path}")
    print("A/B/C comparison:", comparison_path)


if __name__ == "__main__":
    main()

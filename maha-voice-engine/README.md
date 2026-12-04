# Maha Voice Engine (initial prototype)

This folder contains a Google Colab workflow for generating new Arabic dialogue using the **same approved Maha voice reference** on each run, plus a local A/B/C audition script for conservative voice pitch experiments.

## Status

- [x] Dedicated Git branch: `maha-voice-engine`
- [x] Colab notebook scaffold for Audar-TTS-V1-Flash
- [x] Reproducible A/B/C pitch-audition script (`voice_age_variants.py`)
- [x] Reference audio is uploaded at runtime; it is deliberately **not** committed to this public repository.
- [ ] Confirm which processed audition sounds best to the user.
- [ ] Add the exact approved Maha master recording and its verbatim transcript to private working storage.
- [ ] Run the first Audar generation and listen-check identity, Levantine pronunciation, and expressive stability.
- [ ] Record a human-approved baseline before treating this as production-ready.

## A/B/C voice audition

The script creates three listening variants from the original WAV:
- **A:** +1.5 semitones — subtle lift.
- **B:** +2.5 semitones — stronger lift.
- **C:** +3.5 semitones — brightest/highest test.

Run:
```bash
pip install librosa soundfile numpy
python voice_age_variants.py /path/to/original.wav --outdir maha_voice_tests
```

It writes three WAVs and a combined A/B/C comparison file. The original file is never overwritten. These are **audition experiments**, not true age conversion: ordinary pitch shifting also shifts formants and can sound artificial. Human listening decides whether any variant is usable.

## Run Audar from Android

1. Open the notebook in Google Colab: [maha_voice_colab.ipynb](./maha_voice_colab.ipynb).
2. Select a GPU runtime if one is available.
3. Run the cells in order.
4. Upload the exact approved Maha reference recording when prompted, then enter the **exact words spoken in that reference segment**.
5. Enter the new dialogue and generate the WAV.

The Audar model recommends a clean 5–15 second reference clip. The current uploaded audition is longer, so select a clean 5–15 second portion and supply its exact transcript for cloning. The reference audio is required each fresh Colab session unless you keep a private copy in Google Drive and mount it yourself. Do not upload the master recording to this public repository.

## Model

- Repository: https://github.com/AudarAI/Audar-TTS-V1
- Flash weights: https://huggingface.co/audarai/Audar-TTS-V1-Flash
- The Flash weights use the AudarAI Open License v1.0, which permits commercial use subject to its conditions. The model code repository has its own Apache-2.0 license; **do not assume the code license also covers model weights or third-party components**.
- The notebook uses zero-shot reference conditioning; it does not fine-tune or train a new speaker model.

## Important limitations

- This is an initial prototype, not a validated production voice service.
- Pitch shifting alone cannot reliably make an adult-sounding voice sound like a real 3–4-year-old child. It may be useful for comparing subtle directions, but should not be presented as age conversion.
- The model can vary in prosody and may mispronounce names, numbers, or dialectal words. Test multiple short lines and listen before using an ad.
- Colab GPU availability and free quotas are not guaranteed.
- Clone only voices for which you have permission. Keep the master recording private.

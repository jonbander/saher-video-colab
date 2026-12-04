# Maha Voice Engine (initial prototype)

This folder contains a Google Colab workflow for generating new Arabic dialogue using the **same approved Maha voice reference** on each run.

## Status

- [x] Dedicated Git branch: `maha-voice-engine`
- [x] Colab notebook scaffold for Audar-TTS-V1-Flash
- [x] Reference audio is uploaded at runtime; it is deliberately **not** committed to this public repository.
- [ ] Add the exact approved Maha master recording and its verbatim transcript to the private working storage.
- [ ] Run the first generation and listen-check identity, Levantine pronunciation, and expressive stability.
- [ ] Record a human-approved baseline before treating this as production-ready.

## Run from Android

1. Open the notebook in Google Colab: [maha_voice_colab.ipynb](./maha_voice_colab.ipynb).
2. Select a GPU runtime if one is available.
3. Run the cells in order.
4. Upload the exact approved Maha reference recording when prompted, then enter the **exact words spoken in that recording**.
5. Enter the new dialogue and generate the WAV.

The reference audio is required each fresh Colab session unless you keep a private copy in Google Drive and mount it yourself. Do not upload the master recording to this public repository.

## Model

- Repository: https://github.com/AudarAI/Audar-TTS-V1
- Flash weights: https://huggingface.co/audarai/Audar-TTS-V1-Flash
- The Flash weights use the AudarAI Open License v1.0, which permits commercial use subject to its conditions. The model code repository has its own Apache-2.0 license; **do not assume the code license also covers model weights or third-party components**.
- The notebook uses zero-shot reference conditioning; it does not fine-tune or train a new speaker model.

## Important limitations

- This is an initial prototype, not a validated production voice service.
- A reference clip of roughly 5–15 seconds with clean speech is recommended. Use the same recording and transcript for every generation.
- The model can vary in prosody and may mispronounce names, numbers, or dialectal words. Test multiple short lines and listen before using an ad.
- Colab GPU availability and free quotas are not guaranteed.
- Clone only voices for which you have permission. Keep the master recording private.

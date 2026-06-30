# DataOrganisms ASR

This repository provides a minimal setup for automatic speech recognition with a Wav2Vec2 model from Hugging Face.

## Features

- Transcribe `.wav`, `.flac`, and `.mp3` files from the command line
- Uses a pretrained Wav2Vec2 ASR model
- Works with CPU by default and can use GPU when available

## Setup

1. Create and activate a virtual environment
   ```powershell
   py -3 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies
   ```powershell
   pip install -r requirements.txt
   ```

3. Run transcription
   ```powershell
   python transcribe.py path\to\audio.wav
   ```

## Example

```powershell
python transcribe.py sample.wav
```

## Notes

The first run will download the pretrained model from Hugging Face, which may take a few minutes depending on your connection.

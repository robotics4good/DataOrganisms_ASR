import argparse
from pathlib import Path

import torch
from transformers import pipeline

MODEL_NAME = "facebook/wav2vec2-base-960h"


def build_pipeline(model_name: str):
    device = 0 if torch.cuda.is_available() else -1
    return pipeline(
        "automatic-speech-recognition",
        model=model_name,
        tokenizer=model_name,
        feature_extractor=model_name,
        device=device,
    )


def transcribe_audio(audio_path: Path, asr_pipeline) -> str:
    result = asr_pipeline(str(audio_path))
    return result["text"]


def main() -> None:
    parser = argparse.ArgumentParser(description="Transcribe an audio file with Wav2Vec2 ASR")
    parser.add_argument("audio", type=Path, help="Path to an audio file")
    parser.add_argument("--model", default=MODEL_NAME, help=f"Hugging Face model ID (default: {MODEL_NAME})")
    args = parser.parse_args()

    print(f"Loading model: {args.model}")
    asr_pipeline = build_pipeline(args.model)

    print(f"Transcribing {args.audio}...")
    text = transcribe_audio(args.audio, asr_pipeline)
    print("\nTranscription:")
    print(text)


if __name__ == "__main__":
    main()

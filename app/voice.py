from __future__ import annotations

from tempfile import NamedTemporaryFile

from faster_whisper import WhisperModel

from app.config import settings


_model = None


def get_model() -> WhisperModel:
    global _model
    if _model is None:
        _model = WhisperModel(settings.whisper_model, device="cpu", compute_type="int8")
    return _model


def transcribe_audio(uploaded_audio) -> str:
    try:
        model = get_model()
        with NamedTemporaryFile(delete=True, suffix=".wav") as temp_file:
            temp_file.write(uploaded_audio.read())
            temp_file.flush()
            segments, _ = model.transcribe(temp_file.name)
            return " ".join(segment.text.strip() for segment in segments).strip()
    except Exception:
        return ""

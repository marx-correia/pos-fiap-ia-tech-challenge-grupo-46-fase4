import os
from faster_whisper import WhisperModel

# ====== VARIÁVEIS GLOBAIS (ajuste aqui) ======
MODEL_NAME = "small"   # tiny | base | small | medium | large-v3
DEVICE = "cpu"         # "cpu" ou "cuda" (se tiver GPU)
COMPUTE_TYPE = "int8"  # CPU: "int8" | GPU: geralmente "float16"


def transcrever_audio(wav_path: str) -> str:
    """Transcreve um .wav em português e retorna o texto."""
    model = WhisperModel(MODEL_NAME, device=DEVICE, compute_type=COMPUTE_TYPE)

    segments, _info = model.transcribe(
        wav_path,
        language="pt",
        task="transcribe",
        vad_filter=True,
    )

    return "".join(seg.text for seg in segments).strip()


def salvar_transcricao(texto: str, out_path: str) -> None:
    """Salva a transcrição em um arquivo .txt (UTF-8)."""
    out_dir = os.path.dirname(out_path) or "."
    os.makedirs(out_dir, exist_ok=True)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(texto + "\n")


# ====== EXEMPLO DE USO ======
#if __name__ == "__main__":
 #   INPUT_WAV = "audios/meu_audio.wav"
 #   OUTPUT_TXT = "transcricoes/meu_audio.txt"
 #   texto_transcrito = transcrever_audio(INPUT_WAV)
  #  salvar_transcricao(texto_transcrito, OUTPUT_TXT)
  #  print(f"Transcrição salva em: {OUTPUT_TXT}")
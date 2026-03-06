"""
Análise simples de áudio para triagem de sinais vocais compatíveis com trauma.
------------------------------------------------------------------------------

Este script processa um arquivo de áudio, extrai métricas acústicas simples
com librosa e gera um relatório JSON com indicadores heurísticos de ansiedade
e trauma vocal.

Uso:
    python analise_audio_triagem.py
"""

import json
import os
import librosa
import numpy as np


# ============================================================
# CONFIGURAÇÕES
# ============================================================

AUDIO_PATH = "audios/audio2.wav"
RELATORIO_PATH = "relatorios/relatorio_audio_triagem2.json"


# ============================================================
# ANÁLISE DE ÁUDIO
# ============================================================

def analisar_audio(caminho_audio: str) -> dict:
    """
    Analisa um áudio e produz indicadores simples compatíveis com trauma vocal.

    Estratégia:
    - Carrega o áudio com librosa
    - Extrai energia, pausas e variação de pitch
    - Gera scores heurísticos de ansiedade e trauma

    Observação:
    O resultado serve apenas como apoio de triagem.
    """
    if not os.path.exists(caminho_audio):
        raise FileNotFoundError(f"Áudio não encontrado: {caminho_audio}")

    y, sr = librosa.load(caminho_audio, sr=16000, mono=True)

    if len(y) == 0:
        raise ValueError("Áudio vazio ou inválido.")

    duracao = len(y) / sr

    # Energia do sinal
    rms = librosa.feature.rms(y=y)[0]
    energia_media = float(np.mean(rms))
    energia_desvio = float(np.std(rms))

    # Pitch estimado
    try:
        f0 = librosa.yin(
            y,
            fmin=librosa.note_to_hz("C2"),
            fmax=librosa.note_to_hz("C7"),
            sr=sr
        )
        f0 = f0[np.isfinite(f0)]
        pitch_medio = float(np.mean(f0)) if len(f0) > 0 else 0.0
        pitch_desvio = float(np.std(f0)) if len(f0) > 0 else 0.0
    except Exception:
        pitch_medio = 0.0
        pitch_desvio = 0.0

    # Pausas aproximadas por baixa energia
    limiar_silencio = max(0.005, energia_media * 0.35)
    taxa_pausas = float(np.sum(rms < limiar_silencio) / len(rms))

    # Heurísticas para análise vocal:
    # - Score de ansiedade vocal: considera variações rápidas na energia (energia_desvio) e instabilidade no pitch (pitch_desvio).
    #   Valores altos (>0.5) sugerem alerta para ansiedade ou agitação vocal; valores baixos (<0.3) normalmente não indicam preocupação.
    score_ansiedade = min(
        1.0,
        (energia_desvio * 4.0) + (pitch_desvio / 120.0)
    )

    # - Score de trauma vocal: considera pausas frequentes (taxa_pausas), instabilidade no pitch e variação de energia.
    #   Valores altos (>0.4) sugerem alerta para possível trauma vocal; valores baixos (<0.2) normalmente não indicam preocupação relevante.
    score_trauma = min(
        1.0,
        (taxa_pausas * 0.6) + (pitch_desvio / 180.0) + (energia_desvio * 2.0)
    )

    return {
        "arquivo": caminho_audio,
        "duracao_segundos": round(float(duracao), 2),
        "energia_media": round(energia_media, 4),
        "energia_desvio": round(energia_desvio, 4),
        "pitch_medio": round(pitch_medio, 2),
        "pitch_desvio": round(pitch_desvio, 2),
        "taxa_pausas": round(taxa_pausas, 3),
        "score_ansiedade_vocal": round(float(score_ansiedade), 3),
        "score_trauma_vocal": round(float(score_trauma), 3),
        "observacao": (
            "Análise vocal baseada em energia, pausas e variação de pitch. "
            "Serve apenas como apoio de triagem."
        )
    }


# ============================================================
# RELATÓRIO
# ============================================================

def salvar_relatorio_audio(resultado: dict, caminho_saida: str) -> None:
    """
    Salva o relatório final em JSON.
    """
    with open(caminho_saida, "w", encoding="utf-8") as arquivo:
        json.dump(resultado, arquivo, ensure_ascii=False, indent=2)


# ============================================================
# EXECUÇÃO
# ============================================================

def main():
    try:
        resultado = analisar_audio(AUDIO_PATH)
        salvar_relatorio_audio(resultado, RELATORIO_PATH)

        print("Análise de áudio concluída com sucesso.")
        print(f"Relatório salvo em: {RELATORIO_PATH}")
        print(json.dumps(resultado, ensure_ascii=False, indent=2))

    except Exception as erro:
        print(f"Erro na análise de áudio: {erro}")


if __name__ == "__main__":
    main()

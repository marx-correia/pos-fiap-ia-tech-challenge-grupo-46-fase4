"""
Análise simples de vídeo para triagem de sinais visuais de desconforto.
-----------------------------------------------------------------------

Este script processa um arquivo .mp4, analisa emoções por frame com DeepFace
e gera um relatório JSON com indicadores simples de desconforto emocional
e risco visual de violência.

Uso:
    python analise_video_triagem.py
"""

import json
import cv2
from deepface import DeepFace


# ============================================================
# CONFIGURAÇÕES
# ============================================================

VIDEO_PATH = "videos/video_neutro.mp4"
RELATORIO_PATH = "relatorios/relatorio_video_triagem_video_neutro.json"

# Processa 1 frame a cada N frames para reduzir custo
FRAME_INTERVALO = 15


# ============================================================
# ANÁLISE DE VÍDEO
# ============================================================

def analisar_video(caminho_video: str) -> dict:
    """
    Analisa um vídeo .mp4 e gera indicadores simples de desconforto emocional.

    Estratégia:
    - Lê o vídeo com OpenCV
    - A cada N frames, usa DeepFace para identificar emoção dominante
    - Consolida as emoções mais frequentes
    - Gera scores heurísticos de desconforto e risco visual

    Observação:
    Este resultado serve apenas como apoio de triagem.
    """
    cap = cv2.VideoCapture(caminho_video)

    if not cap.isOpened():
        raise FileNotFoundError(f"Não foi possível abrir o vídeo: {caminho_video}")

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    frame_atual = 0
    frames_analisados = 0

    contagem_emocoes = {
        "fear": 0,
        "sad": 0,
        "angry": 0,
        "surprise": 0,
        "neutral": 0,
        "happy": 0,
        "disgust": 0
    }

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_atual % FRAME_INTERVALO == 0:
            try:
                resultado = DeepFace.analyze(
                    frame,
                    actions=["emotion"],
                    enforce_detection=False
                )

                if isinstance(resultado, list) and resultado:
                    emocao = resultado[0].get("dominant_emotion", "neutral")
                else:
                    emocao = resultado.get("dominant_emotion", "neutral")

                if emocao in contagem_emocoes:
                    contagem_emocoes[emocao] += 1
                else:
                    contagem_emocoes["neutral"] += 1

                frames_analisados += 1

            except Exception:
                # Em caso de falha em algum frame, apenas continua
                pass

        frame_atual += 1

    cap.release()

    total_validado = sum(contagem_emocoes.values())

    if total_validado == 0:
        return {
            "arquivo": caminho_video,
            "frames_totais": total_frames,
            "frames_analisados": 0,
            "emocao_predominante": "indefinida",
            "score_desconforto": 0.0,
            "score_risco_violencia": 0.0,
            "distribuicao_emocoes": contagem_emocoes,
            "observacao": "Não foi possível analisar emoções no vídeo."
        }

    emocao_predominante = max(contagem_emocoes, key=contagem_emocoes.get)

        # Os pesos abaixo refletem a relevância de cada emoção para indicar desconforto ou risco de violência:
        # - Medo (fear) tem maior peso, pois é fortemente associado a situações de ameaça ou perigo.
        # - Tristeza (sad) e raiva (angry) também são relevantes, indicando sofrimento ou reação a abuso.
        # - Surpresa (surprise) pode indicar reações inesperadas, mas com menor peso.
        # - Para risco de violência, o nojo (disgust) é incluído, pois pode estar presente em situações de repulsa ou abuso.
   # Heurísticas simples para triagem visual
    score_desconforto = (
        contagem_emocoes["fear"] * 0.35 +
        contagem_emocoes["sad"] * 0.30 +
        contagem_emocoes["angry"] * 0.20 +
        contagem_emocoes["surprise"] * 0.15
    ) / total_validado

    score_risco_violencia = (
        contagem_emocoes["fear"] * 0.45 +
        contagem_emocoes["sad"] * 0.25 +
        contagem_emocoes["angry"] * 0.20 +
        contagem_emocoes["disgust"] * 0.10
    ) / total_validado

    return {
        "arquivo": caminho_video,
        "frames_totais": total_frames,
        "frames_analisados": frames_analisados,
        "emocao_predominante": emocao_predominante,
        # Score de desconforto: valores acima de 0.5 sugerem alerta para possível sofrimento ou desconforto emocional significativo. Valores abaixo de 0.3 geralmente não indicam preocupação relevante.
        "score_desconforto": round(float(score_desconforto), 3),
        # Score de risco de violência: valores acima de 0.4 sugerem alerta para risco potencial de violência ou abuso. Valores abaixo de 0.2 normalmente não indicam risco relevante.
        "score_risco_violencia": round(float(score_risco_violencia), 3),
        "distribuicao_emocoes": contagem_emocoes,
        "observacao": (
            "Análise visual baseada em emoções faciais predominantes. "
            "Scores altos sugerem alerta, mas scores baixos não descartam totalmente situações de risco. "
            "Serve apenas como apoio de triagem."
        )
    }


# ============================================================
# RELATÓRIO
# ============================================================

def salvar_relatorio_video(resultado: dict, caminho_saida: str) -> None:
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
        resultado = analisar_video(VIDEO_PATH)
        salvar_relatorio_video(resultado, RELATORIO_PATH)

        print("Análise de vídeo concluída com sucesso.")
        print(f"Relatório salvo em: {RELATORIO_PATH}")
        print(json.dumps(resultado, ensure_ascii=False, indent=2))

    except Exception as erro:
        print(f"Erro na análise de vídeo: {erro}")


if __name__ == "__main__":
    main()

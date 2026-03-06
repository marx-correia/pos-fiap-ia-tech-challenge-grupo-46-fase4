from analise_video_triagem import analisar_video, salvar_relatorio_video
from extrair_audio import extrair_audio_wav
from analise_audio_triagem import analisar_audio, salvar_relatorio_audio
from transcrever_audio import transcrever_audio, salvar_transcricao
from analise_gpt import analisar_transcricao_gpt, salvar_relatorio_md
import os

def processar_video(video_path):
    namefile = os.path.splitext(os.path.basename(video_path))[0]
    # 1. Análise do vídeo
    resultado_video = analisar_video(video_path)
    print("Resultado da análise de vídeo:", resultado_video)
    salvar_relatorio_video(resultado_video, os.path.join("relatorios", "relatorio_video_" + namefile + ".json"))

    # 2. Extração do áudio
    audio_path = os.path.join("audios", namefile + ".wav")
    extrair_audio_wav(video_path, audio_path)
    print(f"Áudio extraído para: {audio_path}")

    # 3. Análise do áudio
    resultado_audio = analisar_audio(audio_path)
    print("Resultado da análise de áudio:", resultado_audio)
    transcricao_path = os.path.join("relatorios", "relatorio_audio_" + namefile + ".txt")
    salvar_relatorio_audio(resultado_audio, transcricao_path)

    # 4. Transcrição do áudio
    texto_transcrito = transcrever_audio(audio_path)
    transcricao_path = os.path.join("transcricoes", namefile + ".txt")
    salvar_transcricao(texto_transcrito, transcricao_path)
    print("Resultado da transcrição de áudio: em:"+transcricao_path)

    # 5. Análise GPT-4o-mini da transcrição
    resposta = analisar_transcricao_gpt(transcricao_path)
    relatorio_path = os.path.join("relatorios", "relatorio_contexto_" + namefile + ".md")
    salvar_relatorio_md(resposta, relatorio_path)


# Exemplo de uso
if __name__ == "__main__":
    caminho_video = "videos/1772756210077.mp4"
    processar_video(caminho_video)
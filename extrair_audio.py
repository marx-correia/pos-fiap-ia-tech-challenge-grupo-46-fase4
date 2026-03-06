# Instale antes: pip install moviepy
from moviepy import VideoFileClip

def extrair_audio_wav(video_path, output_audio_path):
    # Carrega o clipe de vídeo
    video = VideoFileClip(video_path)
    # Extrai e salva o áudio no formato WAV
    video.audio.write_audiofile(output_audio_path)
    # Fecha o clipe
    video.close()

# Exemplo de uso
#extrair_audio_wav("videos/video_feliz.mp4", "audios/video_feliz.wav")
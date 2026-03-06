# Woman-Safe-Monitoring

## Descrição do Projeto
Monitoramento automatizado para detecção de sinais de risco ou vulnerabilidade de mulheres, utilizando análise de vídeo, áudio e processamento de linguagem natural.

**Objetivo:** Trabalho Fase 4 - Pós FIAP — Tech Challenge Grupo 46

---

## Integrantes do Grupo 46
Marx Engels Antunes Correia marx.correia@solutis.com.br RM: 366404

Moacir Maciel Neto moacir.neto@solutis.com.br RM: 366374

Kaliston Silvanio de Sousa kaliston.sousa@solutis.com.br RM: 366377 


---

## Guia Rápido: Ambiente e Execução

### Gerenciador de Pacotes UV
O UV é um gerenciador de pacotes Python de alto desempenho, escrito em Rust, que visa substituir ferramentas como pip e pip-tools. Ele oferece instalação rápida de dependências, gerenciamento de ambientes virtuais e integração com ferramentas Python existentes, sendo projetado para otimizar o fluxo de trabalho do desenvolvedor.

**Instalação do UV:**
```bash
uv python install
```

**Instalação das Bibliotecas**
Instale as dependências principais do projeto:

```bash
uv pip install opencv-python deepface tf-keras librosa moviepy faster_whisper openai
```
---

## Execução do Projeto:
```bash
uv run main.py
```

## Estrutura dos Scripts
- **main.py**: Orquestração das etapas de análise
- **analise_video_triagem.py**: Triagem visual de emoções e risco
- **extrair_audio.py**: Extração de áudio de vídeos
- **analise_audio_triagem.py**: Triagem vocal para ansiedade/trauma
- **transcrever_audio.py**: Transcrição automática de áudio para texto
- **analise_gpt.py**: Análise de risco/vulnerabilidade via modelo OpenAI

---

## Pastas Importantes
- **videos/**: Vídeos para análise
- **audios/**: Áudios extraídos dos vídeos
- **transcricoes/**: Arquivos de texto transcritos dos áudios
- **relatorios/**: Relatórios gerados pelas análises

---

## Observações
Este projeto é um apoio de triagem automatizada e não substitui avaliação profissional. Os scores e relatórios gerados devem ser interpretados com cautela.

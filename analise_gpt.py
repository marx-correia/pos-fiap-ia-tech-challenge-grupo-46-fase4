# 1. Imports essenciais
import os
from openai import OpenAI
from dotenv import load_dotenv

# 2. Variáveis globais
load_dotenv() # Carrega o arquivo .env
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")  # Defina sua chave como variável de ambiente
MODEL = "gpt-4o"
INSTRUCOES_PROMPT = (
    "Você é um assistente especializado em identificar situações de risco ou vulnerabilidade para mulheres. "
    "Analise o texto enviado e destaque sinais de violência, abuso, ameaça, medo, manipulação, dependência ou qualquer contexto que indique risco à integridade física, emocional ou social da mulher. "
    "Faça um relatório suscinto e objetivo indicando somente casos de alerta, se possível, traga os 3 principais exemplos sobre sua análise e sugira encaminhamentos ou orientações de apoio. Responda de forma clara e objetiva."
)

# 3. Método para enviar prompt + texto ao GPT-4o-mini
def analisar_transcricao_gpt(transcricao_path):
    with open(transcricao_path, "r", encoding="utf-8") as f:
        texto = f.read()
    prompt = f"{INSTRUCOES_PROMPT}\n\nTexto a analisar:\n{texto}"
    client = OpenAI() 
    resposta =  client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}]
    )   
    return resposta.choices[0].message.content

# 4. Método para tratar/salvar resposta em arquivo .MD
def salvar_relatorio_md(resposta, relatorio_path):
    with open(relatorio_path, "w", encoding="utf-8") as f:
        f.write("# Análise de Risco\n\n")
        f.write(resposta)
    print(f"Relatório salvo em: {relatorio_path}")

# Exemplo de uso
#if __name__ == "__main__":
#    transcricao_file = "transcricoes/video_Fake.txt"
#    relatorio_path = "relatorios/relatorio_exemplo.md"
#    resposta = analisar_transcricao_gpt(transcricao_file)
#    salvar_relatorio_md(resposta, relatorio_path)

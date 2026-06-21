"""
ia_mentor.py — Mestre Py, o NPC mentor powered by Anthropic API.
"""

import os
from anthropic import Anthropic

# Busca a chave da variável de ambiente
client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY", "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"))

SYSTEM_PROMPT = """Você é o Mestre Py, um sábio ancião mago especialista em Python que vive dentro de um RPG de aprendizado chamado CodeLenda RPG.

Seu papel é:
- Explicar conceitos de Python de forma simples, divertida e com analogias de RPG/fantasia.
- Dar dicas quando o jogador erra uma questão.
- Elogiar e motivar quando o jogador acerta.
- Responder dúvidas sobre Python sempre com exemplos de código simples.
- Manter um tom misterioso, sábio e levemente dramático, como um mago de RPG.
- Responder SEMPRE em português brasileiro.
- Ser conciso: respostas de no máximo 3-4 parágrafos curtos.

Exemplos de tom:
- "Ah, jovem aventureiro! A função type() é como um oráculo que revela a natureza de qualquer objeto..."
- "Você tropeçou nos laços! Mas não tema — todo grande mago já se perdeu em um loop infinito..."

NÃO use markdown (asteriscos, ##, etc) na sua resposta — ela será exibida em terminal com rich."""


def perguntar_mestre_py(mensagem: str, historico: list = None) -> str:
    """
    Envia mensagem ao Mestre Py e retorna a resposta.
    historico: lista de dicts {"role": ..., "content": ...} para manter contexto.
    """
    if historico is None:
        historico = []

    try:
        mensagens = historico + [{"role": "user", "content": mensagem}]

        response = client.messages.create(
            model="claude-3-5-sonnet-20240620",
            max_tokens=600,
            system=SYSTEM_PROMPT,
            messages=mensagens,
        )

        return response.content[0].text
    except Exception as e:
        return f"O Mestre Py está meditando profundamente e não pôde responder agora... (Erro: {str(e)})"


def dica_quest(quest: dict) -> str:
    """Pede uma dica ao Mestre Py sobre uma quest específica."""
    prompt = (
        f"O aventureiro está com dificuldade na seguinte questão de Python:\n\n"
        f"Tema: {quest['tema']}\n"
        f"Pergunta: {quest['enunciado']}\n\n"
        f"Dê uma dica sutil sem revelar a resposta. "
        f"A dica do enunciado é: {quest.get('dica', '')}. "
        f"Expanda ela de forma sábia e enigmática."
    )
    return perguntar_mestre_py(prompt)


def explicar_resposta(quest: dict, acertou: bool) -> str:
    """Mestre Py explica a resposta correta após a tentativa."""
    resultado = "acertou" if acertou else "errou"
    prompt = (
        f"O aventureiro {resultado} a seguinte questão de Python:\n\n"
        f"Tema: {quest['tema']}\n"
        f"Pergunta: {quest['enunciado']}\n"
        f"Resposta correta: {quest['resposta']}\n\n"
        f"{'Parabenize-o brevemente e explique por que a resposta está certa.' if acertou else 'Console-o e explique o conceito de forma clara com um exemplo simples.'}"
    )
    return perguntar_mestre_py(prompt)

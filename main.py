"""
main.py — CodeLenda RPG | Loop principal do jogo
Projeto acadêmico — ADS UNIFECAF
"""

import importlib.util
import random
import sys
import builtins

_console_module = importlib.util.find_spec("rich.console")
_prompt_module = importlib.util.find_spec("rich.prompt")
if _console_module and _prompt_module:
    from rich.console import Console
    from rich.prompt import Prompt
else:
    class Console:
        def print(self, *args, **kwargs):
            builtins.print(*args, **kwargs)

        def input(self, prompt=""):
            return builtins.input(prompt)

    class Prompt:
        @staticmethod
        def ask(prompt, **kwargs):
            return builtins.input(str(prompt) + " ")

import ui
import quests as banco
from personagem import (
    criar_personagem,
    carregar_personagem,
    salvar_personagem,
    ganhar_xp,
    exibir_status,
    exibir_level_up,
)
from ia_mentor import dica_quest, explicar_resposta, perguntar_mestre_py
from music_manager import manager as music_manager

console = Console()


# ──────────────────────────────────────────────
#  FLUXO DE QUEST
# ──────────────────────────────────────────────

def executar_quest(personagem: dict, quest: dict):
    total_quests = len(banco.QUESTS)
    completas = len(personagem["quests_completas"])

    ui.exibir_quest(quest, completas + 1, total_quests)

    # Embaralha alternativas para evitar decoreba por posição
    alternativas = quest["alternativas"][:]
    random.shuffle(alternativas)
    resposta_jogador = ui.exibir_alternativas(alternativas)

    acertou = resposta_jogador == quest["resposta"]

    if acertou:
        ui.tela_acerto(quest["xp"])
        level_up = ganhar_xp(personagem, quest["xp"])
        if quest["id"] not in personagem["quests_completas"]:
            personagem["quests_completas"].append(quest["id"])
        salvar_personagem(personagem)
        if level_up:
            exibir_level_up(personagem)
    else:
        ui.tela_erro(quest["resposta"])

    # Mestre Py explica
    console.print()
    ui.animacao_carregando("Consultando o Mestre Py")
    explicacao = explicar_resposta(quest, acertou)
    ui.msg_mestre(explicacao)

    ui.pausar()


def fluxo_quest_aleatoria(personagem: dict):
    quest = banco.get_quest_aleatoria(personagem["quests_completas"])
    if quest is None:
        ui.msg_sucesso("🎉 Parabéns! Você completou TODAS as quests disponíveis!")
        ui.pausar()
        return
    executar_quest(personagem, quest)


def fluxo_quest_por_tema(personagem: dict):
    temas = banco.get_temas()
    tema = ui.menu_temas(temas)
    if tema is None:
        return

    disponiveis = banco.get_quests_por_tema(tema, personagem["quests_completas"])
    if not disponiveis:
        ui.msg_info(f"Você já completou todas as quests de '{tema}'!")
        ui.pausar()
        return

    quest = random.choice(disponiveis)
    executar_quest(personagem, quest)


# ──────────────────────────────────────────────
#  CHAT COM MESTRE PY
# ──────────────────────────────────────────────

def fluxo_chat_mestre(personagem: dict):
    historico = []
    ui.separador()
    ui.msg_info("Você entra na sala do Mestre Py. Digite 'sair' para voltar.")
    console.print()

    ui.msg_mestre(
        f"Ah, {personagem['nome']}! Que ventos do destino te trazem até mim? "
        "Pergunta o que desejas sobre os arcanos do Python!"
    )

    while True:
        pergunta = console.input("\n[bold cyan]Você: [/bold cyan]").strip()
        if pergunta.lower() in ("sair", "voltar", "exit", "quit"):
            ui.msg_info("Você saiu da sala do Mestre Py.")
            break
        if not pergunta:
            continue

        ui.animacao_carregando("Mestre Py está meditando")
        resposta = perguntar_mestre_py(pergunta, historico)
        historico.append({"role": "user", "content": pergunta})
        historico.append({"role": "assistant", "content": resposta})
        ui.msg_mestre(resposta)

    ui.pausar()


# ──────────────────────────────────────────────
#  INICIALIZAÇÃO
# ──────────────────────────────────────────────

def inicializar_personagem() -> dict:
    personagem = carregar_personagem()
    if personagem:
        ui.msg_sucesso(f"Bem-vindo de volta, [bold]{personagem['nome']}[/bold]!")
        console.print()
        exibir_status(personagem)
        ui.pausar()
        return personagem

    # Novo personagem
    console.print("\n[bold yellow]✦ NOVO AVENTUREIRO ✦[/bold yellow]\n")
    nome = Prompt.ask("[bold]Como você se chama, aventureiro[/bold]")
    personagem = criar_personagem(nome.strip() or "Aventureiro")
    salvar_personagem(personagem)
    ui.msg_sucesso(f"Personagem [bold]{personagem['nome']}[/bold] criado! Que sua jornada comece!")
    console.print()
    exibir_status(personagem)
    ui.pausar()
    return personagem


# ──────────────────────────────────────────────
#  LOOP PRINCIPAL
# ──────────────────────────────────────────────

def main():
    # Inicia a música de fundo
    music_manager.start_music()
    
    try:
        ui.tela_titulo()
        personagem = inicializar_personagem()

        while True:
            ui.tela_titulo()
            exibir_status(personagem)
            opcao = ui.menu_principal()

            if opcao == "1":
                fluxo_quest_aleatoria(personagem)

            elif opcao == "2":
                fluxo_quest_por_tema(personagem)

            elif opcao == "3":
                fluxo_chat_mestre(personagem)

            elif opcao == "4":
                ui.tela_titulo()
                ui.tabela_quests_completas(
                    personagem["quests_completas"],
                    banco.QUESTS,
                )
                ui.pausar()

            elif opcao == "5":
                salvar_personagem(personagem)
                console.print("\n[bold yellow]Até a próxima aventura, herói! ⚔[/bold yellow]\n")
                break

            else:
                ui.msg_erro("Opção inválida.")
    finally:
        # Garante que a música pare ao fechar o jogo
        music_manager.stop_music()


if __name__ == "__main__":
    main()

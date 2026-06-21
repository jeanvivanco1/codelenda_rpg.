"""
ui.py — Toda a interface visual do CodeLenda RPG usando Rich.
"""

import random
import time
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.columns import Columns
from rich.align import Align
from rich import box

console = Console()

LOGO = r"""
   ██████╗ ██████╗ ██████╗ ███████╗██╗     ███████╗███╗   ██╗██████╗  █████╗
  ██╔════╝██╔═══██╗██╔══██╗██╔════╝██║     ██╔════╝████╗  ██║██╔══██╗██╔══██╗
  ██║     ██║   ██║██║  ██║█████╗  ██║     █████╗  ██╔██╗ ██║██║  ██║███████║
  ██║     ██║   ██║██║  ██║██╔══╝  ██║     ██╔══╝  ██║╚██╗██║██║  ██║██╔══██║
  ╚██████╗╚██████╔╝██████╔╝███████╗███████╗███████╗██║ ╚████║██████╔╝██║  ██║
   ╚═════╝ ╚═════╝ ╚═════╝ ╚══════╝╚══════╝╚══════╝╚═╝  ╚═══╝╚═════╝ ╚═╝  ╚═╝
"""


def limpar():
    console.clear()


def tela_titulo():
    limpar()
    console.print(f"[bold yellow]{LOGO}[/bold yellow]", justify="center")
    console.print(Align.center("[bold cyan]⚔  R P G  de  A p r e n d i z a d o  P y t h o n  ⚔[/bold cyan]"))
    console.print(Align.center("[dim]Aventure-se pelo mundo do código e evolua seu personagem![/dim]"))
    console.print()


def separador():
    console.print("[dim yellow]" + "─" * 60 + "[/dim yellow]")


def msg_erro(texto: str):
    console.print(f"[bold red]✗ {texto}[/bold red]")


def msg_sucesso(texto: str):
    console.print(f"[bold green]✔ {texto}[/bold green]")


def msg_info(texto: str):
    console.print(f"[bold cyan]ℹ {texto}[/bold cyan]")


def msg_mestre(texto: str):
    console.print(Panel(
        f"[italic cyan]{texto}[/italic cyan]",
        title="[bold magenta]🧙 Mestre Py[/bold magenta]",
        border_style="magenta",
        padding=(1, 2),
    ))


def animacao_carregando(texto: str = "Mestre Py está pensando"):
    with console.status(f"[magenta]{texto}...[/magenta]", spinner="moon"):
        time.sleep(1.0)


def exibir_quest(quest: dict, numero: int, total: int):
    icone = quest.get("icone", "📜")
    tema = quest["tema"]
    enunciado = quest["enunciado"]
    xp = quest["xp"]

    console.print(Panel(
        f"[bold white]{enunciado}[/bold white]\n\n"
        f"  [dim]Recompensa: [yellow]+{xp} XP[/yellow][/dim]",
        title=f"[bold cyan]{icone} QUEST [{numero}/{total}] — {tema.upper()}[/bold cyan]",
        border_style="cyan",
        padding=(1, 2),
    ))


def exibir_alternativas(alternativas: list) -> str:
    """Exibe alternativas numeradas e retorna a escolha do jogador."""
    for i, alt in enumerate(alternativas, 1):
        console.print(f"  [bold yellow]{i}.[/bold yellow] {alt}")
    console.print()

    while True:
        escolha = console.input("[bold]→ Sua escolha (número): [/bold]").strip()
        if escolha.isdigit() and 1 <= int(escolha) <= len(alternativas):
            return alternativas[int(escolha) - 1]
        msg_erro("Opção inválida. Digite um número da lista.")


def tela_acerto(xp_ganho: int):
    console.print()
    console.print(Panel(
        f"[bold green]⭐ RESPOSTA CORRETA! +{xp_ganho} XP[/bold green]",
        border_style="green",
        padding=(0, 2),
    ))


def tela_erro(resposta_certa: str):
    console.print()
    console.print(Panel(
        f"[bold red]✗ Resposta errada![/bold red]\n"
        f"  A correta era: [bold yellow]{resposta_certa}[/bold yellow]",
        border_style="red",
        padding=(0, 2),
    ))


def tabela_quests_completas(quests_ids: list, todas_quests: list):
    if not quests_ids:
        msg_info("Você ainda não completou nenhuma quest!")
        return

    tabela = Table(title="📜 Quests Completadas", box=box.ROUNDED,
                   border_style="cyan", header_style="bold yellow")
    tabela.add_column("ID", style="dim")
    tabela.add_column("Tema", style="cyan")
    tabela.add_column("Quest")
    tabela.add_column("XP", justify="right", style="green")

    for q in todas_quests:
        if q["id"] in quests_ids:
            enunciado_curto = q["enunciado"].split("\n")[0][:50] + ("..." if len(q["enunciado"]) > 50 else "")
            tabela.add_row(q["id"], q["tema"], enunciado_curto, f"+{q['xp']}")

    console.print(tabela)


def menu_principal() -> str:
    separador()
    console.print("[bold yellow]O QUE DESEJA FAZER?[/bold yellow]\n")
    console.print("  [bold cyan]1.[/bold cyan] ⚔  Iniciar Quest aleatória")
    console.print("  [bold cyan]2.[/bold cyan] 🗺  Escolher quest por tema")
    console.print("  [bold cyan]3.[/bold cyan] 🧙 Conversar com Mestre Py")
    console.print("  [bold cyan]4.[/bold cyan] 📋 Ver quests completadas")
    console.print("  [bold cyan]5.[/bold cyan] 🚪 Sair do jogo")
    console.print()
    return console.input("[bold]→ Escolha: [/bold]").strip()


def menu_temas(temas: list) -> str | None:
    separador()
    console.print("[bold yellow]ESCOLHA UM TEMA:[/bold yellow]\n")
    for i, tema in enumerate(temas, 1):
        console.print(f"  [bold cyan]{i}.[/bold cyan] {tema}")
    console.print(f"  [bold cyan]{len(temas)+1}.[/bold cyan] [dim]Voltar[/dim]")
    console.print()
    escolha = console.input("[bold]→ Tema: [/bold]").strip()
    if escolha.isdigit() and 1 <= int(escolha) <= len(temas):
        return temas[int(escolha) - 1]
    return None


def pausar():
    console.print()
    console.input("[dim]Pressione ENTER para continuar...[/dim]")

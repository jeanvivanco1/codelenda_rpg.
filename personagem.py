import json
import os
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

SAVE_FILE = os.path.join(os.path.dirname(__file__), "saves", "jogador.json")

XP_POR_LEVEL = 100

TITULOS = {
    1: "Aprendiz de Código",
    2: "Iniciante Pythônico",
    3: "Aventureiro do Terminal",
    4: "Mago das Funções",
    5: "Arquiteto de Lógica",
    6: "Mestre Pythônico",
    7: "Lendário do Bytecode",
}


def criar_personagem(nome: str) -> dict:
    return {
        "nome": nome,
        "level": 1,
        "xp": 0,
        "quests_completas": [],
        "titulo": TITULOS[1],
    }


def salvar_personagem(personagem: dict):
    os.makedirs(os.path.dirname(SAVE_FILE), exist_ok=True)
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(personagem, f, ensure_ascii=False, indent=2)
    except Exception as e:
        console.print(f"[bold red]Erro ao salvar progresso: {e}[/bold red]")


def carregar_personagem() -> dict | None:
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return None
    return None


def ganhar_xp(personagem: dict, quantidade: int) -> bool:
    """Adiciona XP e retorna True se houve level up."""
    personagem["xp"] += quantidade
    level_up = False
    while personagem["xp"] >= XP_POR_LEVEL:
        personagem["level"] += 1
        personagem["xp"] -= XP_POR_LEVEL
        level_up = True
    
    nivel = personagem["level"]
    personagem["titulo"] = TITULOS.get(nivel, TITULOS[max(TITULOS.keys())])
    return level_up


def exibir_status(personagem: dict):
    nivel = personagem["level"]
    xp_atual = personagem["xp"]
    titulo = personagem.get("titulo", TITULOS[1])
    quests = len(personagem.get("quests_completas", []))

    # Barra de XP
    progresso = min(xp_atual / XP_POR_LEVEL, 1.0)
    bar_len = 20
    filled = int(bar_len * progresso)
    bar = "[green]" + "█" * filled + "[/green][dim]" + "░" * (bar_len - filled) + "[/dim]"

    grid = Table.grid(padding=(0, 2))
    grid.add_column(style="bold yellow", justify="right")
    grid.add_column()

    grid.add_row("⚔  Herói", f"[bold white]{personagem['nome']}[/bold white]")
    grid.add_row("🏅 Título", f"[cyan]{titulo}[/cyan]")
    grid.add_row("⚡ Level", f"[bold magenta]{nivel}[/bold magenta]")
    grid.add_row("✨ XP", f"{bar}  [yellow]{xp_atual}[/yellow][dim]/100[/dim]")
    grid.add_row("📜 Quests", f"[green]{quests}[/green] completas")

    console.print(Panel(grid, title="[bold yellow]◈ STATUS DO PERSONAGEM ◈[/bold yellow]",
                        border_style="yellow", padding=(1, 2)))


def exibir_level_up(personagem: dict):
    nivel = personagem["level"]
    titulo = personagem.get("titulo", "")
    console.print()
    console.print(Panel(
        f"[bold yellow]✦ LEVEL UP! ✦[/bold yellow]\n\n"
        f"  Você alcançou o [bold magenta]Level {nivel}[/bold magenta]!\n"
        f"  Novo título: [bold cyan]{titulo}[/bold cyan]",
        border_style="bright_yellow",
        style="on grey11",
        padding=(1, 4),
    ))
    console.print()

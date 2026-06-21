import random

# Banco de quests organizadas por tema
QUESTS = [
    # ── VARIÁVEIS E TIPOS ──────────────────────────────────────────────
    {
        "id": "var_01",
        "tema": "Variáveis",
        "icone": "📦",
        "enunciado": "Qual função retorna o tipo de uma variável em Python?",
        "tipo": "multipla",
        "alternativas": ["typeof()", "type()", "gettype()", "vartype()"],
        "resposta": "type()",
        "xp": 20,
        "dica": "É uma função nativa do Python com 4 letras.",
    },
    {
        "id": "var_02",
        "tema": "Variáveis",
        "icone": "📦",
        "enunciado": "Qual será o resultado de: type(3.14)?",
        "tipo": "multipla",
        "alternativas": ["<class 'int'>", "<class 'str'>", "<class 'float'>", "<class 'double'>"],
        "resposta": "<class 'float'>",
        "xp": 20,
        "dica": "3.14 tem casas decimais.",
    },
    {
        "id": "var_03",
        "tema": "Variáveis",
        "icone": "📦",
        "enunciado": "Em Python, qual das opções é um nome de variável INVÁLIDO?",
        "tipo": "multipla",
        "alternativas": ["nome_usuario", "_privado", "2nome", "nomeCompleto"],
        "resposta": "2nome",
        "xp": 25,
        "dica": "Nomes de variáveis não podem começar com números.",
    },

    # ── CONDICIONAIS ───────────────────────────────────────────────────
    {
        "id": "cond_01",
        "tema": "Condicionais",
        "icone": "🔀",
        "enunciado": "Qual palavra-chave é usada para uma condição alternativa em Python?",
        "tipo": "multipla",
        "alternativas": ["else if", "elsif", "elif", "elseif"],
        "resposta": "elif",
        "xp": 20,
        "dica": "Python usa uma versão abreviada de 'else if'.",
    },
    {
        "id": "cond_02",
        "tema": "Condicionais",
        "icone": "🔀",
        "enunciado": "O que será impresso?\n\n  x = 10\n  if x > 5:\n      print('A')\n  else:\n      print('B')",
        "tipo": "multipla",
        "alternativas": ["B", "A", "AB", "Nada"],
        "resposta": "A",
        "xp": 20,
        "dica": "10 é maior que 5?",
    },

    # ── LAÇOS ─────────────────────────────────────────────────────────
    {
        "id": "loop_01",
        "tema": "Laços",
        "icone": "🔁",
        "enunciado": "Quantas vezes o loop abaixo executa?\n\n  for i in range(3):\n      print(i)",
        "tipo": "multipla",
        "alternativas": ["2", "4", "3", "1"],
        "resposta": "3",
        "xp": 20,
        "dica": "range(3) gera os valores 0, 1, 2.",
    },
    {
        "id": "loop_02",
        "tema": "Laços",
        "icone": "🔁",
        "enunciado": "Qual comando interrompe imediatamente um laço em Python?",
        "tipo": "multipla",
        "alternativas": ["stop", "exit", "break", "return"],
        "resposta": "break",
        "xp": 25,
        "dica": "A palavra em inglês significa 'quebrar'.",
    },

    # ── FUNÇÕES ───────────────────────────────────────────────────────
    {
        "id": "func_01",
        "tema": "Funções",
        "icone": "⚙️",
        "enunciado": "Qual palavra-chave define uma função em Python?",
        "tipo": "multipla",
        "alternativas": ["function", "func", "def", "define"],
        "resposta": "def",
        "xp": 20,
        "dica": "Abreviação de 'define'.",
    },
    {
        "id": "func_02",
        "tema": "Funções",
        "icone": "⚙️",
        "enunciado": "O que a função abaixo retorna?\n\n  def dobro(n):\n      return n * 2\n\n  print(dobro(5))",
        "tipo": "multipla",
        "alternativas": ["5", "52", "10", "Erro"],
        "resposta": "10",
        "xp": 25,
        "dica": "5 multiplicado por 2.",
    },

    # ── LISTAS ────────────────────────────────────────────────────────
    {
        "id": "lista_01",
        "tema": "Listas",
        "icone": "📋",
        "enunciado": "Como acessar o primeiro elemento de uma lista?\n\n  frutas = ['maçã', 'banana', 'uva']",
        "tipo": "multipla",
        "alternativas": ["frutas[1]", "frutas(0)", "frutas[0]", "frutas.first()"],
        "resposta": "frutas[0]",
        "xp": 20,
        "dica": "Índices em Python começam em 0.",
    },
    {
        "id": "lista_02",
        "tema": "Listas",
        "icone": "📋",
        "enunciado": "Qual método adiciona um elemento ao final de uma lista?",
        "tipo": "multipla",
        "alternativas": ["add()", "insert()", "append()", "push()"],
        "resposta": "append()",
        "xp": 20,
        "dica": "Em inglês, 'append' significa acrescentar.",
    },

    # ── DICIONÁRIOS ───────────────────────────────────────────────────
    {
        "id": "dict_01",
        "tema": "Dicionários",
        "icone": "🗂️",
        "enunciado": "Como acessar o valor da chave 'nome' no dicionário?\n\n  pessoa = {'nome': 'Ana', 'idade': 25}",
        "tipo": "multipla",
        "alternativas": ["pessoa.nome", "pessoa('nome')", "pessoa[0]", "pessoa['nome']"],
        "resposta": "pessoa['nome']",
        "xp": 25,
        "dica": "Dicionários usam chaves entre colchetes.",
    },

    # ── POO ───────────────────────────────────────────────────────────
    {
        "id": "poo_01",
        "tema": "POO",
        "icone": "🏛️",
        "enunciado": "Qual palavra-chave define uma classe em Python?",
        "tipo": "multipla",
        "alternativas": ["object", "class", "struct", "type"],
        "resposta": "class",
        "xp": 30,
        "dica": "A mesma palavra usada em Java e C#.",
    },
    {
        "id": "poo_02",
        "tema": "POO",
        "icone": "🏛️",
        "enunciado": "O que é o parâmetro 'self' em um método de classe?",
        "tipo": "multipla",
        "alternativas": [
            "Uma variável global",
            "Referência à própria instância da classe",
            "O nome da classe",
            "Um parâmetro opcional qualquer",
        ],
        "resposta": "Referência à própria instância da classe",
        "xp": 35,
        "dica": "Permite acessar atributos e métodos do objeto atual.",
    },
]


def get_quest_por_id(quest_id: str) -> dict | None:
    for q in QUESTS:
        if q["id"] == quest_id:
            return q
    return None


def get_quests_disponiveis(quests_completas: list) -> list:
    """Retorna quests que o jogador ainda não completou."""
    return [q for q in QUESTS if q["id"] not in quests_completas]


def get_quest_aleatoria(quests_completas: list) -> dict | None:
    disponiveis = get_quests_disponiveis(quests_completas)
    if not disponiveis:
        return None
    return random.choice(disponiveis)


def get_temas() -> list[str]:
    return sorted(list(set(q["tema"] for q in QUESTS)))


def get_quests_por_tema(tema: str, quests_completas: list) -> list:
    return [q for q in QUESTS if q["tema"] == tema and q["id"] not in quests_completas]

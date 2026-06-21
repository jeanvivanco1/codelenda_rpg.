


## 📁 Estrutura do Projeto Atualizada

```text
codelenda_rpg/
├── main.py            # Loop al e fluxos do jogo (Atualizado com áudio)
├── personagem.py      # Sistema de XP, level up, save/load (Revisado)
├── quests.py          # Banco de perguntas sobre Python
├── ia_mentor.py       # Mestre Py — NPC com IA (Anthropic API)
├── ui.py              # Interface visual com Rich (Animações melhoradas)
├── music_manager.py   # NOVO: Gerenciador de trilha sonora
├── music/
│   └── trilha_rpg.mp3 # Trilha sonora épica gerada por IA
├── saves/
│   └── jogador.json   # Progresso salvo automaticamente
└── README_ATUALIZADO.md
```

---

## 📦 Bibliotecas Necessárias

Para rodar o jogo com música, você precisará instalar:

```bash
pip install rich anthropic pygame
```

*Nota: O `pygame` é utilizado apenas para o motor de áudio. Se ele não estiver instalado, o jogo rodará normalmente em modo silencioso.*

---

## ▶ Como Executar

### 1. Configurar a API Key da Anthropic
Certifique-se de que sua chave está configurada no ambiente:
```bash
# Windows
set ANTHROPIC_API_KEY=sua-chave-aqui
# Linux/Mac
export ANTHROPIC_API_KEY="sua-chave-aqui"
```

### 2. Rodar o jogo
```bash
python main.py
```

---

## 🔊 

- **Trilha Sonora Dinâmica**: Música épica de RPG que toca em loop durante toda a jornada.
- **Sistema de Fallback**: Se o sistema de som do computador falhar ou a biblioteca faltar, o jogo ignora o erro e continua funcionando.
- **Melhoria no Level Up**: Corrigido bug que impedia ganhar múltiplos níveis de uma vez.
- **Animações de IA**: Agora o Mestre Py tem uma animação de "meditação" enquanto processa as respostas.

---

*Desenvolvido com Python 3.11+ | Rich | Anthropic SDK | Pygame*

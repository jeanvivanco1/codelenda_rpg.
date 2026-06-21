import sys
import os

def test_imports():
    try:
        import main
        import ui
        import quests
        import personagem
        import ia_mentor
        import music_manager
        print("✅ Todos os módulos foram importados com sucesso!")
    except Exception as e:
        print(f"❌ Erro na importação: {e}")
        sys.exit(1)

def test_save_system():
    try:
        from personagem import criar_personagem, salvar_personagem, carregar_personagem
        p = criar_personagem("Teste")
        salvar_personagem(p)
        loaded = carregar_personagem()
        if loaded and loaded["nome"] == "Teste":
            print("✅ Sistema de save/load funcionando!")
        else:
            print("❌ Falha no sistema de save/load.")
            sys.exit(1)
    except Exception as e:
        print(f"❌ Erro no sistema de save: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_imports()
    test_save_system()
    print("🚀 Projeto CodeLenda RPG está PRONTO para apresentação!")

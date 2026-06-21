"""
music_manager.py — Gerenciador de áudio para o CodeLenda RPG.
Usa pygame para tocar música em segundo plano.
"""

import os
import threading
import time

# Tenta importar pygame, se não tiver, o jogo continua sem música
try:
    import pygame
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False

class MusicManager:
    def __init__(self):
        self.music_path = os.path.join(os.path.dirname(__file__), "music", "trilha_rpg.mp3")
        self.is_playing = False
        self.enabled = PYGAME_AVAILABLE

    def start_music(self):
        """Inicia a música em loop em uma thread separada para não travar o jogo."""
        if not self.enabled:
            return

        if not os.path.exists(self.music_path):
            return

        thread = threading.Thread(target=self._play_loop, daemon=True)
        thread.start()

    def _play_loop(self):
        try:
            pygame.mixer.init()
            pygame.mixer.music.load(self.music_path)
            pygame.mixer.music.set_volume(0.5)
            pygame.mixer.music.play(-1)  # -1 para loop infinito
            self.is_playing = True
            
            # Mantém a thread viva enquanto a música toca
            while self.is_playing:
                time.sleep(1)
        except Exception:
            self.enabled = False

    def stop_music(self):
        if self.enabled and self.is_playing:
            pygame.mixer.music.stop()
            self.is_playing = False

# Instância global para facilitar o uso
manager = MusicManager()

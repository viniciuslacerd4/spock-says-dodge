from pathlib import Path

import pygame

LARGURA_TELA = 800
ALTURA_TELA = 600
QUADROS_POR_SEGUNDO = 60
TITULO_JANELA = "USS Enterprise NCC-1701-E"

MAXIMO_MUNICAO = 30
MAXIMO_VIDA = 3

ANGULOS_ORIENTACAO = {"cima": 0, "direita": 90, "baixo": 180, "esquerda": 270}

PRETO = (0, 0, 0)
FUNDO_ESCURO = (3, 4, 12)
BRANCO = (255, 255, 255)
AMARELO = (255, 215, 0)
VERMELHO = (200, 25, 25)
VERDE = (0, 200, 70)
LARANJA = (220, 100, 25)
AZUL_BRILHO = (80, 160, 255)
CIANO = (0, 210, 230)

CASCO_NAVE = (148, 152, 158)
ESCURO_NAVE = (55, 62, 72)
BORDA_NAVE = (182, 188, 196)
VERMELHO_NAVE = (148, 16, 16)
LARANJA_NAVE = (205, 90, 22)
AZUL_NAVE = (75, 155, 248)

CAMINHO_FONTE = Path(__file__).with_name("joystix.otf")

def carregar_fontes():
    try:
        return {
            "grande": pygame.font.Font(str(CAMINHO_FONTE), 32),
            "media": pygame.font.Font(str(CAMINHO_FONTE), 18),
            "pequena": pygame.font.Font(str(CAMINHO_FONTE), 13),
            "extra_pequena": pygame.font.Font(str(CAMINHO_FONTE), 10),
        }
    except Exception:
        return {
            "grande": pygame.font.SysFont("monospace", 32, bold=True),
            "media": pygame.font.SysFont("monospace", 18, bold=True),
            "pequena": pygame.font.SysFont("monospace", 13, bold=True),
            "extra_pequena": pygame.font.SysFont("monospace", 10, bold=True),
        }
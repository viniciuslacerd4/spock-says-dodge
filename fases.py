"""Configuração e controle do progresso entre fases."""

import math
import random

from entidades import Asteroide


CONFIGURACAO_FASES = [
    {"quantidade": 6, "geracao": 0, "velocidade_y": (2.2, 3.5), "velocidade_x": (-1.2, 1.2), "intervalo": 80},
    {"quantidade": 9, "geracao": 0, "velocidade_y": (2.8, 4.2), "velocidade_x": (-1.8, 1.8), "intervalo": 65},
    {"quantidade": 12, "geracao": 0, "velocidade_y": (3.4, 5.0), "velocidade_x": (-2.2, 2.2), "intervalo": 52},
    {"quantidade": 16, "geracao": 0, "velocidade_y": (4.0, 6.0), "velocidade_x": (-2.6, 2.6), "intervalo": 40},
    {"chefe": True},
]


class GerenciadorDeFase:
    def __init__(self):
        self.fase_atual = 0
        self.asteroides = []
        self.fila_de_spawn = []
        self.quadro = 0
        self.chefe = None
        self.chefe_morto = False
        self.modo_destrocos = False
        self.concluida = False

    def iniciar_fase(self, largura_tela, altura_tela):
        self.asteroides = []
        self.fila_de_spawn = []
        self.quadro = 0
        self.chefe = None
        self.chefe_morto = False
        self.modo_destrocos = False
        self.concluida = False
        configuracao = CONFIGURACAO_FASES[self.fase_atual]

        if configuracao.get("chefe"):
            self.chefe = Asteroide(largura_tela // 2, -80, geracao=-1, velocidade_x=0, velocidade_y=0.3)
        else:
            intervalo = configuracao["intervalo"]
            for indice in range(configuracao["quantidade"]):
                posicao_x = random.randint(50, largura_tela - 50)
                velocidade_y = random.uniform(*configuracao["velocidade_y"])
                velocidade_x = random.uniform(*configuracao["velocidade_x"])
                self.fila_de_spawn.append((indice * intervalo, Asteroide(posicao_x, -50, geracao=configuracao["geracao"], velocidade_x=velocidade_x, velocidade_y=velocidade_y)))

    def atualizar(self, largura_tela, altura_tela):
        self.quadro += 1

        while self.fila_de_spawn and self.fila_de_spawn[0][0] <= self.quadro:
            _, asteroide = self.fila_de_spawn.pop(0)
            self.asteroides.append(asteroide)

        for asteroide in self.asteroides:
            asteroide.atualizar(largura_tela, altura_tela)
        self.asteroides = [asteroide for asteroide in self.asteroides if asteroide.vivo]

        if self.chefe and not self.modo_destrocos:
            self.chefe.atualizar(largura_tela, altura_tela)
            if self.chefe.y >= 150:
                self.chefe.velocidade_y = 0
                self.chefe.velocidade_x = math.sin(self.quadro * 0.018) * 1.8

        tudo_spawnado = not self.fila_de_spawn
        if not self.chefe and tudo_spawnado and not self.asteroides and not self.concluida:
            if not self.modo_destrocos:
                self.concluida = True

        if self.modo_destrocos and not self.asteroides:
            self.concluida = True

    def atingir_chefe(self):
        if not self.chefe or not self.chefe.vivo:
            return []
        self.chefe.sofrer_impacto()
        self.chefe.tempo_impacto = 10
        if not hasattr(self.chefe, "pontos_vida"):
            self.chefe.pontos_vida = 30
        self.chefe.pontos_vida -= 1
        if self.chefe.pontos_vida <= 0:
            destrocos = self.chefe.partir()
            self.chefe.vivo = False
            self.chefe = None
            self.chefe_morto = True
            self.modo_destrocos = True
            self.asteroides = destrocos
            return destrocos
        return []

    def adicionar_fragmentos(self, fragmentos):
        self.asteroides.extend(fragmentos)

    @property
    def fase_de_chefe(self):
        return CONFIGURACAO_FASES[self.fase_atual].get("chefe", False)

    @property
    def pontos_vida_chefe(self):
        return getattr(self.chefe, "pontos_vida", 30) if self.chefe else 0

    @property
    def pontos_vida_maxima_chefe(self):
        return 30
import math
import random

import pygame

from configuracao import AZUL_BRILHO, CIANO, BRANCO


def rotacionar_pontos(pontos, angulo_em_graus, centro_x=0, centro_y=0):
    radianos = math.radians(angulo_em_graus)
    cosseno, seno = math.cos(radianos), math.sin(radianos)
    return [
        (int(centro_x + cosseno * px - seno * py), int(centro_y + seno * px + cosseno * py))
        for px, py in pontos
    ]


class Estrela:
    def __init__(self, largura_tela, altura_tela, y_aleatorio=True):
        self.x = random.randint(0, largura_tela)
        self.y = random.randint(0, altura_tela) if y_aleatorio else 0
        self.velocidade = random.uniform(0.3, 1.4)
        self.tamanho = random.randint(1, 2)
        self.brilho = random.randint(80, 220)

    def atualizar(self, largura_tela, altura_tela):
        self.y += self.velocidade
        if self.y > altura_tela:
            self.x = random.randint(0, largura_tela)
            self.y = 0

    def desenhar(self, superficie):
        nivel = self.brilho
        pygame.draw.circle(superficie, (nivel, nivel, nivel), (int(self.x), int(self.y)), self.tamanho)


class Torpedo:
    def __init__(self, x, y):
        self.x, self.y = float(x), float(y)
        self.velocidade = 14
        self.vivo = True

    def atualizar(self):
        self.y -= self.velocidade
        if self.y < -10:
            self.vivo = False

    def desenhar(self, superficie):
        centro_x, centro_y = int(self.x), int(self.y)
        pygame.draw.line(superficie, (60, 120, 200), (centro_x, centro_y + 14), (centro_x, centro_y), 2)
        pygame.draw.circle(superficie, AZUL_BRILHO, (centro_x, centro_y), 5)
        pygame.draw.circle(superficie, BRANCO, (centro_x, centro_y), 3)
        pygame.draw.circle(superficie, CIANO, (centro_x, centro_y), 1)

    def obter_retangulo(self):
        return pygame.Rect(self.x - 5, self.y - 5, 10, 10)


def _criar_rocha(raio, semente):
    gerador = random.Random(semente)
    quantidade = gerador.randint(8, 13)
    pontos = []
    for indice in range(quantidade):
        angulo = math.radians(indice * 360 / quantidade + gerador.uniform(-12, 12))
        raio_variado = raio * gerador.uniform(0.65, 1.30)
        pontos.append((math.cos(angulo) * raio_variado, math.sin(angulo) * raio_variado))
    return pontos


class Asteroide:
    TAMANHO_POR_GERACAO = {-1: 118, 0: 32, 1: 20, 2: 12}
    COR_POR_GERACAO = {
        -1: (100, 85, 65),
        0: (92, 78, 58),
        1: (80, 68, 52),
        2: (70, 60, 46),
    }

    def __init__(self, x, y, geracao=0, velocidade_x=None, velocidade_y=None):
        self.x, self.y = float(x), float(y)
        self.geracao = geracao
        self.tamanho = self.TAMANHO_POR_GERACAO.get(geracao, 24)
        self.velocidade_x = velocidade_x if velocidade_x is not None else random.uniform(-1.0, 1.0)
        self.velocidade_y = velocidade_y if velocidade_y is not None else random.uniform(1.2, 2.8)
        self.vivo = True
        self.rotacao = random.uniform(0, 360)
        self.velocidade_rotacao = random.uniform(-1.5, 1.5)
        self.semente = random.randint(0, 9999)
        self._pontos = _criar_rocha(self.tamanho, self.semente)
        cor_base = self.COR_POR_GERACAO.get(geracao, (85, 72, 55))
        self.cor = (
            cor_base[0] + random.randint(-8, 8),
            cor_base[1] + random.randint(-8, 8),
            cor_base[2] + random.randint(-8, 8),
        )
        self.tempo_impacto = 0

    def atualizar(self, largura_tela, altura_tela):
        self.x += self.velocidade_x
        self.y += self.velocidade_y
        self.rotacao = (self.rotacao + self.velocidade_rotacao) % 360
        if self.tempo_impacto > 0:
            self.tempo_impacto -= 1
        if self.x < self.tamanho:
            self.x = self.tamanho
            self.velocidade_x = abs(self.velocidade_x)
        if self.x > largura_tela - self.tamanho:
            self.x = largura_tela - self.tamanho
            self.velocidade_x = -abs(self.velocidade_x)
        if self.y > altura_tela + self.tamanho + 20 or self.y < -self.tamanho - 40:
            self.vivo = False

    def desenhar(self, superficie):
        pontos = rotacionar_pontos(self._pontos, self.rotacao, self.x, self.y)
        cor = (255, 140, 80) if self.tempo_impacto > 0 else self.cor
        borda = (min(255, cor[0] + 35), min(255, cor[1] + 28), min(255, cor[2] + 20))
        pygame.draw.polygon(superficie, cor, pontos)
        pygame.draw.polygon(superficie, borda, pontos, 2)
        centro_x, centro_y = int(self.x), int(self.y)
        cor_cratera = (max(0, cor[0] - 25), max(0, cor[1] - 20), max(0, cor[2] - 15))
        if self.tamanho >= 20:
            pygame.draw.circle(superficie, cor_cratera, (centro_x + self.tamanho // 4, centro_y - self.tamanho // 4), self.tamanho // 5, 2)
        if self.tamanho >= 30:
            pygame.draw.circle(superficie, cor_cratera, (centro_x - self.tamanho // 3, centro_y + self.tamanho // 5), self.tamanho // 6, 2)

    def obter_retangulo(self):
        tamanho_caixa = int(self.tamanho * 0.75)
        return pygame.Rect(self.x - tamanho_caixa, self.y - tamanho_caixa, tamanho_caixa * 2, tamanho_caixa * 2)

    def partir(self):
        if self.geracao == -1:
            fragmentos = []
            for _ in range(22):
                angulo = random.uniform(0, 360)
                velocidade = random.uniform(2.5, 5.5)
                velocidade_x = math.cos(math.radians(angulo)) * velocidade
                velocidade_y = math.sin(math.radians(angulo)) * velocidade + 0.5
                fragmentos.append(Asteroide(self.x, self.y, geracao=2, velocidade_x=velocidade_x, velocidade_y=velocidade_y))
            return fragmentos
        if self.geracao >= 2:
            return []
        quantidade = random.choices([0, 2, 3], weights=[4, 4, 2])[0]
        fragmentos = []
        for _ in range(quantidade):
            angulo = random.uniform(0, 360)
            velocidade = random.uniform(2.0, 4.0)
            velocidade_x = math.cos(math.radians(angulo)) * velocidade
            velocidade_y = math.sin(math.radians(angulo)) * velocidade + 0.5
            fragmentos.append(Asteroide(self.x, self.y, geracao=self.geracao + 1, velocidade_x=velocidade_x, velocidade_y=velocidade_y))
        return fragmentos

    def sofrer_impacto(self):
        self.tempo_impacto = 8
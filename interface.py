"""Desenho da nave, diálogo, HUD e telas de estado."""

import math

import pygame

from configuracao import AZUL_BRILHO, AZUL_NAVE, BORDA_NAVE, BRANCO, CIANO, ESCURO_NAVE, FUNDO_ESCURO, PRETO, VERDE, MAXIMO_MUNICAO, MAXIMO_VIDA, VERMELHO, VERMELHO_NAVE, CASCO_NAVE, LARANJA_NAVE, AMARELO


def desenhar_nave(superficie, centro_x, centro_y, piscando):
    if piscando:
        return

    def pontos_relativos(pontos):
        return [(int(centro_x + px), int(centro_y + py)) for px, py in pontos]

    def ponto_relativo(x, y):
        return (int(centro_x + x), int(centro_y + y))

    pescoco = pontos_relativos([(-11, 10), (11, 10), (14, 52), (-14, 52)])
    pygame.draw.polygon(superficie, ESCURO_NAVE, pescoco)
    pygame.draw.polygon(superficie, BORDA_NAVE, pescoco, 1)

    disco = [(math.cos(math.radians(indice * 15 - 90)) * 58, math.sin(math.radians(indice * 15 - 90)) * 50) for indice in range(24)]
    pygame.draw.polygon(superficie, CASCO_NAVE, pontos_relativos(disco))
    pygame.draw.polygon(superficie, ESCURO_NAVE, pontos_relativos(disco), 2)

    for raio_x, raio_y in [(48, 41), (36, 31), (22, 19)]:
        anel = [(math.cos(math.radians(indice * 15 - 90)) * raio_x, math.sin(math.radians(indice * 15 - 90)) * raio_y) for indice in range(24)]
        pygame.draw.polygon(superficie, ESCURO_NAVE, pontos_relativos(anel), 1)

    for raio_x, raio_y in [(50, 43), (51, 44)]:
        faixa = [(math.cos(math.radians(indice * 15 - 90)) * raio_x, math.sin(math.radians(indice * 15 - 90)) * raio_y) for indice in range(24)]
        pygame.draw.polygon(superficie, VERMELHO_NAVE, pontos_relativos(faixa), 1)

    centro = [(math.cos(math.radians(indice * 22.5 - 90)) * 18, math.sin(math.radians(indice * 22.5 - 90)) * 15) for indice in range(16)]
    pygame.draw.polygon(superficie, ESCURO_NAVE, pontos_relativos(centro))

    ponte = ponto_relativo(0, -42)
    pygame.draw.circle(superficie, CASCO_NAVE, ponte, 9)
    pygame.draw.circle(superficie, ESCURO_NAVE, ponte, 5)

    pilar_direito = pontos_relativos([(12, 28), (24, 28), (50, 56), (40, 56)])
    pilar_esquerdo = pontos_relativos([(-12, 28), (-24, 28), (-50, 56), (-40, 56)])
    for pilar in (pilar_direito, pilar_esquerdo):
        pygame.draw.polygon(superficie, ESCURO_NAVE, pilar)
        pygame.draw.polygon(superficie, BORDA_NAVE, pilar, 1)

    for nacela_x in (48, -48):
        nacela = [(nacela_x + math.cos(math.radians(indice * 22.5 - 90)) * 9, 60 + math.sin(math.radians(indice * 22.5 - 90)) * 30) for indice in range(16)]
        pygame.draw.polygon(superficie, ESCURO_NAVE, pontos_relativos(nacela))
        pygame.draw.polygon(superficie, BORDA_NAVE, pontos_relativos(nacela), 2)

        coletor_laranja = ponto_relativo(nacela_x, 32)
        pygame.draw.ellipse(superficie, LARANJA_NAVE, (coletor_laranja[0] - 8, coletor_laranja[1] - 5, 16, 10))
        pygame.draw.ellipse(superficie, (255, 140, 40), (coletor_laranja[0] - 5, coletor_laranja[1] - 3, 10, 6))

        brilho_nacela = ponto_relativo(nacela_x, 88)
        pygame.draw.ellipse(superficie, AZUL_NAVE, (brilho_nacela[0] - 8, brilho_nacela[1] - 5, 16, 10))
        pygame.draw.ellipse(superficie, BRANCO, (brilho_nacela[0] - 5, brilho_nacela[1] - 3, 10, 6))


def desenhar_spock(superficie, centro_x, centro_y):
    tom_pele = (205, 170, 135)
    cabelo = (18, 18, 18)
    uniforme = (25, 55, 130)

    pygame.draw.rect(superficie, uniforme, (centro_x - 20, centro_y - 15, 40, 65))
    pygame.draw.polygon(superficie, (15, 35, 100), [(centro_x - 20, centro_y - 15), (centro_x + 20, centro_y - 15), (centro_x + 16, centro_y - 30), (centro_x - 16, centro_y - 30)])
    pygame.draw.rect(superficie, (15, 15, 25), (centro_x - 18, centro_y + 50, 14, 30))
    pygame.draw.rect(superficie, (15, 15, 25), (centro_x + 4, centro_y + 50, 14, 30))
    pygame.draw.rect(superficie, tom_pele, (centro_x - 7, centro_y - 30, 14, 16))
    pygame.draw.ellipse(superficie, tom_pele, (centro_x - 18, centro_y - 70, 36, 42))
    pygame.draw.ellipse(superficie, cabelo, (centro_x - 18, centro_y - 72, 36, 22))
    pygame.draw.rect(superficie, cabelo, (centro_x - 18, centro_y - 62, 36, 10))
    pygame.draw.polygon(superficie, tom_pele, [(centro_x - 18, centro_y - 54), (centro_x - 26, centro_y - 62), (centro_x - 18, centro_y - 48)])
    pygame.draw.polygon(superficie, tom_pele, [(centro_x + 18, centro_y - 54), (centro_x + 26, centro_y - 62), (centro_x + 18, centro_y - 48)])
    pygame.draw.polygon(superficie, (180, 145, 110), [(centro_x - 18, centro_y - 54), (centro_x - 25, centro_y - 61), (centro_x - 18, centro_y - 50)], 1)
    pygame.draw.polygon(superficie, (180, 145, 110), [(centro_x + 18, centro_y - 54), (centro_x + 25, centro_y - 61), (centro_x + 18, centro_y - 50)], 1)
    pygame.draw.line(superficie, cabelo, (centro_x - 14, centro_y - 42), (centro_x - 4, centro_y - 46), 2)
    pygame.draw.line(superficie, cabelo, (centro_x + 4, centro_y - 46), (centro_x + 14, centro_y - 42), 2)
    pygame.draw.ellipse(superficie, (50, 70, 35), (centro_x - 11, centro_y - 40, 7, 5))
    pygame.draw.ellipse(superficie, (50, 70, 35), (centro_x + 4, centro_y - 40, 7, 5))
    pygame.draw.polygon(superficie, AMARELO, [(centro_x - 5, centro_y - 10), (centro_x, centro_y - 16), (centro_x + 5, centro_y - 10), (centro_x, centro_y - 4)])
    pygame.draw.polygon(superficie, (200, 160, 0), [(centro_x - 5, centro_y - 10), (centro_x, centro_y - 16), (centro_x + 5, centro_y - 10), (centro_x, centro_y - 4)], 1)


def desenhar_dialogo(superficie, linhas, pagina, total_paginas, estrelas, largura_tela, altura_tela, fontes):
    superficie.fill(FUNDO_ESCURO)
    for estrela in estrelas:
        estrela.desenhar(superficie)

    pygame.draw.rect(superficie, (8, 10, 22), (0, altura_tela - 220, largura_tela, 220))
    pygame.draw.line(superficie, AMARELO, (0, altura_tela - 220), (largura_tela, altura_tela - 220), 2)
    desenhar_spock(superficie, 80, altura_tela - 90)

    caixa_x, caixa_y, caixa_largura, caixa_altura = 160, altura_tela - 215, largura_tela - 170, 210
    pygame.draw.rect(superficie, (12, 14, 30), (caixa_x, caixa_y, caixa_largura, caixa_altura), border_radius=10)
    pygame.draw.rect(superficie, AMARELO, (caixa_x, caixa_y, caixa_largura, caixa_altura), 2, border_radius=10)
    pygame.draw.polygon(superficie, (12, 14, 30), [(caixa_x, caixa_y + 80), (caixa_x - 18, caixa_y + 100), (caixa_x, caixa_y + 120)])
    pygame.draw.line(superficie, AMARELO, (caixa_x, caixa_y + 80), (caixa_x - 18, caixa_y + 100), 2)
    pygame.draw.line(superficie, AMARELO, (caixa_x - 18, caixa_y + 100), (caixa_x, caixa_y + 120), 2)

    for indice, linha in enumerate(linhas):
        cor = CIANO if linha.startswith("*") else BRANCO
        texto = fontes["pequena"].render(linha, True, cor)
        superficie.blit(texto, (caixa_x + 14, caixa_y + 10 + indice * 18))

    if total_paginas > 1:
        pagina_texto = fontes["extra_pequena"].render(f"[{pagina + 1}/{total_paginas}]", True, (100, 100, 100))
        superficie.blit(pagina_texto, (caixa_x + caixa_largura - pagina_texto.get_width() - 10, caixa_y + caixa_altura - 18))

    dica = fontes["extra_pequena"].render("PRESSIONE ESPACO PARA CONTINUAR", True, AMARELO)
    superficie.blit(dica, (largura_tela - dica.get_width() - 20, altura_tela - 38))


def desenhar_hud(superficie, pontuacao, vida, municao, numero_fase, municao_infinita, largura_tela, altura_tela, fontes, gerenciador_chefe=None):
    pygame.draw.rect(superficie, PRETO, (0, 0, largura_tela, 46))
    pygame.draw.line(superficie, AMARELO, (0, 46), (largura_tela, 46), 2)
    superficie.blit(fontes["media"].render(f"PONTUACAO: {pontuacao:05d}", True, AMARELO), (10, 13))
    texto_fase = fontes["media"].render(f"FASE {numero_fase}/5", True, CIANO)
    superficie.blit(texto_fase, (largura_tela // 2 - texto_fase.get_width() // 2, 13))

    superficie.blit(fontes["extra_pequena"].render("ESCUDOS", True, AZUL_BRILHO), (largura_tela - 310, 6))
    for indice in range(MAXIMO_VIDA):
        cor = AZUL_BRILHO if indice < vida else (22, 40, 70)
        base_x = largura_tela - 263 + indice * 38
        pygame.draw.polygon(superficie, cor, [(base_x + 12, 8), (base_x + 24, 20), (base_x + 12, 34), (base_x, 20)])
        pygame.draw.polygon(superficie, AMARELO, [(base_x + 12, 8), (base_x + 24, 20), (base_x + 12, 34), (base_x, 20)], 1)

    pygame.draw.rect(superficie, PRETO, (0, altura_tela - 28, largura_tela, 28))
    pygame.draw.line(superficie, (40, 40, 70), (0, altura_tela - 28), (largura_tela, altura_tela - 28), 1)
    if municao_infinita:
        cor_municao = CIANO
        texto_municao = "PLASMA: INFINITO"
    else:
        cor_municao = VERDE if municao > 10 else (AMARELO if municao > 0 else VERMELHO)
        texto_municao = f"TORPEDOS: {municao:02d}/{MAXIMO_MUNICAO}"
    superficie.blit(fontes["pequena"].render(texto_municao, True, cor_municao), (10, altura_tela - 22))
    superficie.blit(fontes["extra_pequena"].render("SETA=MOVER  ESPACO=ATIRAR", True, (55, 55, 55)), (largura_tela - 280, altura_tela - 20))

    if gerenciador_chefe and gerenciador_chefe.chefe:
        largura_barra, altura_barra = 280, 14
        base_x = largura_tela // 2 - largura_barra // 2
        base_y = 50
        pygame.draw.rect(superficie, (40, 0, 0), (base_x, base_y, largura_barra, altura_barra))
        largura_hp = int(largura_barra * gerenciador_chefe.pontos_vida_chefe / gerenciador_chefe.pontos_vida_maxima_chefe)
        pygame.draw.rect(superficie, VERMELHO, (base_x, base_y, largura_hp, altura_barra))
        pygame.draw.rect(superficie, AMARELO, (base_x, base_y, largura_barra, altura_barra), 2)
        etiqueta = fontes["extra_pequena"].render(
            f"ASTEROIDE CENTRAL  {gerenciador_chefe.pontos_vida_chefe}/{gerenciador_chefe.pontos_vida_maxima_chefe}",
            True,
            AMARELO,
        )
        superficie.blit(etiqueta, (largura_tela // 2 - etiqueta.get_width() // 2, base_y - 14))


def desenhar_sobreposicao(superficie, linhas, largura_tela, altura_tela, fontes, subtitulo=None, pontuacao=None):
    camada = pygame.Surface((largura_tela, altura_tela), pygame.SRCALPHA)
    camada.fill((0, 0, 0, 170))
    superficie.blit(camada, (0, 0))
    posicao_y = altura_tela // 2 - 80
    for texto, cor, fonte in linhas:
        renderizado = fonte.render(texto, True, cor)
        superficie.blit(renderizado, (largura_tela // 2 - renderizado.get_width() // 2, posicao_y))
        posicao_y += renderizado.get_height() + 8
    if pontuacao is not None:
        renderizado = fontes["media"].render(f"PONTUACAO: {pontuacao:05d}", True, AMARELO)
        superficie.blit(renderizado, (largura_tela // 2 - renderizado.get_width() // 2, posicao_y + 8))
        posicao_y += renderizado.get_height() + 14
    if subtitulo:
        renderizado = fontes["pequena"].render(subtitulo, True, BRANCO)
        superficie.blit(renderizado, (largura_tela // 2 - renderizado.get_width() // 2, posicao_y + 8))
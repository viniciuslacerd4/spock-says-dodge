"""Ponto de entrada do jogo."""

import pygame

from configuracao import AMARELO, ALTURA_TELA, BRANCO, CIANO, FUNDO_ESCURO, LARGURA_TELA, PRETO, QUADROS_POR_SEGUNDO, TITULO_JANELA, VERDE, VERMELHO, carregar_fontes
from dialogos import FALAS
from entidades import Estrela, Torpedo
from fases import CONFIGURACAO_FASES, GerenciadorDeFase
from interface import desenhar_dialogo, desenhar_hud, desenhar_nave, desenhar_sobreposicao


pygame.init()
FONTES = carregar_fontes()
RELOGIO = pygame.time.Clock()
TELA = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA), pygame.RESIZABLE)
pygame.display.set_caption(TITULO_JANELA)


def iniciar_jogo(largura_tela, altura_tela):
    gerenciador_fase = GerenciadorDeFase()
    return {
        "pontuacao": 0,
        "vida": 3,
        "municao": 30,
        "posicao_x": float(largura_tela // 2),
        "posicao_y": float(altura_tela - 110),
        "direcao_x": 0,
        "direcao_y": 0,
        "velocidade_jogador": 5,
        "invencivel": 0,
        "tempo_recarga_tiro": 0,
        "torpedos": [],
        "estrelas": [Estrela(largura_tela, altura_tela) for _ in range(200)],
        "gerenciador_fase": gerenciador_fase,
        "estado": "dialogo",
        "fase_dialogo": 0,
        "pagina_dialogo": 0,
        "tempo_limpeza": 0,
        "municao_infinita": False,
        "fim_de_jogo": False,
        "vitoria": False,
    }


def executar_jogo():
    jogo = iniciar_jogo(*TELA.get_size())
    jogo["gerenciador_fase"].iniciar_fase(*TELA.get_size())

    while True:
        largura_tela, altura_tela = pygame.display.get_surface().get_size()
        RELOGIO.tick(QUADROS_POR_SEGUNDO)
        gerenciador_fase = jogo["gerenciador_fase"]

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r and jogo["estado"] in ("fim_de_jogo", "vitoria"):
                    jogo = iniciar_jogo(largura_tela, altura_tela)
                    jogo["gerenciador_fase"].iniciar_fase(largura_tela, altura_tela)
                    continue

                if evento.key == pygame.K_SPACE and jogo["estado"] == "dialogo":
                    conjunto_dialogo = FALAS[jogo["fase_dialogo"]]
                    proxima_pagina = jogo["pagina_dialogo"] + 1
                    if proxima_pagina >= len(conjunto_dialogo):
                        if jogo["fase_dialogo"] == 5:
                            jogo["estado"] = "vitoria"
                        else:
                            jogo["estado"] = "jogando"
                            if jogo["fase_dialogo"] == 4:
                                jogo["municao_infinita"] = True
                            jogo["gerenciador_fase"].iniciar_fase(largura_tela, altura_tela)
                    else:
                        jogo["pagina_dialogo"] = proxima_pagina
                    continue

                if jogo["estado"] == "jogando":
                    if evento.key == pygame.K_UP:
                        jogo["direcao_y"] = -1
                    elif evento.key == pygame.K_DOWN:
                        jogo["direcao_y"] = 1
                    elif evento.key == pygame.K_LEFT:
                        jogo["direcao_x"] = -1
                    elif evento.key == pygame.K_RIGHT:
                        jogo["direcao_x"] = 1
                    elif evento.key == pygame.K_SPACE:
                        pode_atirar = jogo["municao_infinita"] or jogo["municao"] > 0
                        if jogo["tempo_recarga_tiro"] <= 0 and pode_atirar:
                            jogo["torpedos"].append(Torpedo(jogo["posicao_x"], jogo["posicao_y"] - 50))
                            if not jogo["municao_infinita"]:
                                jogo["municao"] -= 1
                            jogo["tempo_recarga_tiro"] = 14

            if evento.type == pygame.KEYUP and jogo["estado"] == "jogando":
                if evento.key in (pygame.K_UP, pygame.K_DOWN):
                    jogo["direcao_y"] = 0
                if evento.key in (pygame.K_LEFT, pygame.K_RIGHT):
                    jogo["direcao_x"] = 0

        if jogo["estado"] == "dialogo":
            for estrela in jogo["estrelas"]:
                estrela.atualizar(largura_tela, altura_tela)
            conjunto_dialogo = FALAS[jogo["fase_dialogo"]]
            desenhar_dialogo(TELA, conjunto_dialogo[jogo["pagina_dialogo"]], jogo["pagina_dialogo"], len(conjunto_dialogo), jogo["estrelas"], largura_tela, altura_tela, FONTES)
            pygame.display.flip()
            continue

        if jogo["estado"] == "fase_concluida":
            jogo["tempo_limpeza"] -= 1
            if jogo["tempo_limpeza"] <= 0:
                proxima_fase = gerenciador_fase.fase_atual + 1
                if proxima_fase >= len(CONFIGURACAO_FASES):
                    jogo["estado"] = "dialogo"
                    jogo["fase_dialogo"] = 5
                    jogo["pagina_dialogo"] = 0
                else:
                    gerenciador_fase.fase_atual = proxima_fase
                    jogo["estado"] = "dialogo"
                    jogo["fase_dialogo"] = proxima_fase
                    jogo["pagina_dialogo"] = 0
            TELA.fill(FUNDO_ESCURO)
            for estrela in jogo["estrelas"]:
                estrela.desenhar(TELA)
            desenhar_sobreposicao(
                TELA,
                [(f"FASE {gerenciador_fase.fase_atual} CONCLUIDA!", VERDE, FONTES["grande"])],
                largura_tela,
                altura_tela,
                FONTES,
                subtitulo="Preparando proxima fase...",
            )
            pygame.display.flip()
            continue

        if jogo["estado"] == "vitoria":
            TELA.fill(FUNDO_ESCURO)
            for estrela in jogo["estrelas"]:
                estrela.atualizar(largura_tela, altura_tela)
                estrela.desenhar(TELA)
            desenhar_sobreposicao(
                TELA,
                [("MISSAO CONCLUIDA", AMARELO, FONTES["grande"]), ("Campo de asteroides eliminado!", CIANO, FONTES["media"])],
                largura_tela,
                altura_tela,
                FONTES,
                subtitulo="PRESSIONE R PARA JOGAR NOVAMENTE",
                pontuacao=jogo["pontuacao"],
            )
            pygame.display.flip()
            continue

        if jogo["estado"] == "fim_de_jogo":
            TELA.fill(FUNDO_ESCURO)
            for estrela in jogo["estrelas"]:
                estrela.atualizar(largura_tela, altura_tela)
                estrela.desenhar(TELA)
            desenhar_sobreposicao(
                TELA,
                [("ENTERPRISE DESTRUIDA", VERMELHO, FONTES["grande"]), ('"Logicamente... previsto."', CIANO, FONTES["media"]), ("         - Spock", BRANCO, FONTES["pequena"])],
                largura_tela,
                altura_tela,
                FONTES,
                subtitulo="PRESSIONE R PARA REINICIAR",
                pontuacao=jogo["pontuacao"],
            )
            pygame.display.flip()
            continue

        for estrela in jogo["estrelas"]:
            estrela.atualizar(largura_tela, altura_tela)

        jogo["posicao_x"] = max(60, min(largura_tela - 60, jogo["posicao_x"] + jogo["direcao_x"] * jogo["velocidade_jogador"]))
        jogo["posicao_y"] = max(50, min(altura_tela - 50, jogo["posicao_y"] + jogo["direcao_y"] * jogo["velocidade_jogador"]))
        if jogo["invencivel"] > 0:
            jogo["invencivel"] -= 1
        if jogo["tempo_recarga_tiro"] > 0:
            jogo["tempo_recarga_tiro"] -= 1

        for torpedo in jogo["torpedos"]:
            torpedo.atualizar()
        jogo["torpedos"] = [torpedo for torpedo in jogo["torpedos"] if torpedo.vivo]

        gerenciador_fase.atualizar(largura_tela, altura_tela)

        asteroides_em_jogo = gerenciador_fase.asteroides[:]
        if gerenciador_fase.chefe:
            retangulo_chefe = gerenciador_fase.chefe.obter_retangulo()

        for torpedo in jogo["torpedos"]:
            if not torpedo.vivo:
                continue
            if gerenciador_fase.chefe and gerenciador_fase.chefe.vivo:
                if torpedo.obter_retangulo().colliderect(retangulo_chefe):
                    torpedo.vivo = False
                    gerenciador_fase.atingir_chefe()
                    jogo["pontuacao"] += 3
                    continue
            for asteroide in asteroides_em_jogo:
                if asteroide.vivo and torpedo.obter_retangulo().colliderect(asteroide.obter_retangulo()):
                    torpedo.vivo = False
                    asteroide.sofrer_impacto()
                    fragmentos = asteroide.partir()
                    asteroide.vivo = False
                    gerenciador_fase.adicionar_fragmentos(fragmentos)
                    jogo["pontuacao"] += 10 if asteroide.geracao == 0 else (5 if asteroide.geracao == 1 else 2)
                    break

        gerenciador_fase.asteroides = [asteroide for asteroide in gerenciador_fase.asteroides if asteroide.vivo]
        jogo["torpedos"] = [torpedo for torpedo in jogo["torpedos"] if torpedo.vivo]

        retangulo_nave = pygame.Rect(jogo["posicao_x"] - 22, jogo["posicao_y"] - 18, 44, 36)
        if jogo["invencivel"] == 0:
            sofreu_impacto = False
            for asteroide in gerenciador_fase.asteroides:
                if asteroide.vivo and retangulo_nave.colliderect(asteroide.obter_retangulo()):
                    sofreu_impacto = True
                    asteroide.vivo = False
                    break
            if gerenciador_fase.chefe and gerenciador_fase.chefe.vivo and retangulo_nave.colliderect(gerenciador_fase.chefe.obter_retangulo()):
                sofreu_impacto = True
            if sofreu_impacto:
                jogo["vida"] -= 1
                jogo["invencivel"] = 100
                if jogo["vida"] <= 0:
                    jogo["estado"] = "fim_de_jogo"

        if gerenciador_fase.concluida:
            jogo["estado"] = "fase_concluida"
            jogo["tempo_limpeza"] = 120

        TELA.fill(FUNDO_ESCURO)
        for estrela in jogo["estrelas"]:
            estrela.desenhar(TELA)

        for asteroide in gerenciador_fase.asteroides:
            asteroide.desenhar(TELA)
        if gerenciador_fase.chefe and gerenciador_fase.chefe.vivo:
            gerenciador_fase.chefe.desenhar(TELA)

        for torpedo in jogo["torpedos"]:
            torpedo.desenhar(TELA)

        piscando = jogo["invencivel"] > 0 and jogo["invencivel"] % 8 < 4
        desenhar_nave(TELA, int(jogo["posicao_x"]), int(jogo["posicao_y"]), piscando)

        arg_chefe = gerenciador_fase if gerenciador_fase.fase_de_chefe else None
        desenhar_hud(TELA, jogo["pontuacao"], jogo["vida"], jogo["municao"], gerenciador_fase.fase_atual + 1, jogo["municao_infinita"], largura_tela, altura_tela, FONTES, arg_chefe)

        if gerenciador_fase.modo_destrocos:
            mensagem = FONTES["media"].render("DESVIE DOS DESTROCOS!", True, VERMELHO)
            TELA.blit(mensagem, (largura_tela // 2 - mensagem.get_width() // 2, altura_tela // 2 - 14))

        pygame.display.flip()


if __name__ == "__main__":
    executar_jogo()
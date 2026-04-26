# Guia de Slides para NotebookLM

Este documento foi preparado para servir como base de geração de slides no NotebookLM sobre o jogo USS Enterprise NCC-1701-E — Asteroid Dodger.

## Objetivo da apresentação

Apresentar o conceito do jogo, as mecânicas principais, decisões técnicas e possíveis evoluções do projeto.

## Resumo executivo (30 segundos)

Asteroid Dodger é um jogo arcade 2D feito com Python e Pygame.
O jogador controla a Enterprise em um campo de asteroides com dificuldade crescente.
O jogo combina ação, HUD estratégica (vida e munição) e narrativa leve com falas do Spock entre fases.

## Estrutura sugerida de slides

### Slide 1 - Título

Título sugerido:
USS Enterprise NCC-1701-E — Asteroid Dodger

Subtítulo sugerido:
Arcade 2D em Python com Pygame

Mensagem principal:
Projeto de jogo com foco em jogabilidade rápida e progressão de desafio.

### Slide 2 - Problema e proposta

Pontos:
- Criar um jogo simples, divertido e com identidade visual própria.
- Entregar curva de dificuldade clara em fases.
- Combinar ação com elementos narrativos curtos.

Mensagem principal:
A proposta foi equilibrar simplicidade de implementação com experiência de jogo consistente.

### Slide 3 - Visão geral da jogabilidade

Pontos:
- Movimento com setas.
- Disparo com espaço.
- 3 vidas (escudos) e munição limitada nas fases iniciais.
- Fase final com munição infinita e chefe.

Mensagem principal:
O jogador alterna entre decisão defensiva (desviar) e ofensiva (atirar) o tempo todo.

### Slide 4 - Progressão por fases

Pontos:
- 5 fases no total.
- Fases 1 a 4: aumento de quantidade e velocidade de asteroides.
- Fase 5: asteroide central (chefe) com múltiplos impactos e explosão em destroços.

Mensagem principal:
A progressão usa parâmetros de fase para elevar o desafio de forma previsível.

### Slide 5 - Mecânicas centrais

Pontos:
- Asteroides podem se fragmentar ao serem atingidos.
- Sistema de invencibilidade temporária após dano.
- Colisão de torpedo com chefe e asteroides comuns.
- Pontuação por destruição de alvos.

Mensagem principal:
As mecânicas se combinam para criar pressão constante no jogador.

### Slide 6 - Interface e feedback

Pontos:
- HUD com pontuação, fase, escudos e munição.
- Barra de vida do chefe na fase final.
- Alertas visuais de estado (vitória, fim de jogo, fase concluída).
- Efeito visual de piscar da nave quando invencível.

Mensagem principal:
Cada ação relevante recebe feedback visual direto, facilitando leitura de risco.

### Slide 7 - Narrativa e identidade

Pontos:
- Falas do Spock entre fases.
- Tom temático inspirado em Star Trek.
- Integração narrativa curta para não quebrar o ritmo arcade.

Mensagem principal:
A narrativa adiciona personalidade sem comprometer a fluidez da jogabilidade.

### Slide 8 - Arquitetura do projeto

Pontos:
- principal.py: loop principal e orquestração.
- configuracao.py: constantes e carregamento de fontes.
- entidades.py: estrelas, torpedos e asteroides.
- fases.py: progressão e gerenciamento de chefe.
- interface.py: renderização de nave, HUD e telas.
- dialogos.py: conteúdo de narrativa.

Mensagem principal:
A separação por responsabilidade reduziu acoplamento e facilitou manutenção.

### Slide 9 - Decisões técnicas

Pontos:
- Pygame para render e entrada em tempo real.
- Máquina de estados para controlar fluxo do jogo.
- Configuração de fases em estrutura declarativa.
- Organização modular com nomes em português.

Mensagem principal:
As escolhas privilegiam clareza de código e evolução incremental do projeto.

### Slide 10 - Resultados e aprendizados

Pontos:
- Jogo funcional com loop completo (início, progressão, vitória e derrota).
- Base pronta para novas funcionalidades.
- Evolução de arquitetura: de arquivo único para módulos.

Mensagem principal:
O projeto atingiu uma versão sólida e didática para estudo e demonstração.

### Slide 11 - Próximos passos

Pontos:
- Efeitos sonoros e trilha.
- Novos tipos de inimigos e power-ups.
- Sistema de recordes.
- Balanceamento fino da dificuldade.

Mensagem principal:
A estrutura atual permite escalar o jogo sem reescrever o núcleo.

### Slide 12 - Encerramento

Frase sugerida:
Viva longamente e prospere.

Mensagem final:
Obrigado pela atenção. Perguntas?

## Roteiro de fala (resumido)

Tempo total sugerido: 6 a 10 minutos.

- Abertura (1 min): contexto e objetivo do jogo.
- Núcleo (4 a 6 min): jogabilidade, mecânicas, fases e arquitetura.
- Fechamento (1 a 2 min): resultados, melhorias e conclusão.

## Palavras-chave para o NotebookLM

Use estas palavras para ajudar a IA a estruturar o deck:

- jogo arcade 2D
- Python Pygame
- progressão por fases
- HUD e feedback visual
- máquina de estados
- arquitetura modular
- projeto acadêmico

## Versão curta para abertura automática no NotebookLM

Asteroid Dodger é um jogo 2D em Python e Pygame, com navegação, tiro, colisões e progressão em 5 fases. O projeto evoluiu de um arquivo único para uma arquitetura modular com separação de responsabilidades. A apresentação destaca conceito, mecânicas, estrutura técnica, resultados e próximos passos.

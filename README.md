# 🚀 USS Enterprise NCC-1701-E — Asteroid Dodger

> *"Fascinante. Os asteroides estão se aproximando a fator warp 3... sugiro ativarmos os canhões de plasma."* — Spock

Um jogo 2D de arcade feito em Python com Pygame, onde você pilota a USS Enterprise NCC-1701-E em meio a um campo de asteroides hostil, em 5 fases de dificuldade crescente, com diálogos do Spock entre cada uma.

## Jogabilidade

- 5 fases progressivas de asteroides
- Fases 1 a 4: campo de asteroides com velocidade e quantidade crescentes
- Fase 5: chefe final, um asteroide gigante que explode em 22 fragmentos
- Sistema de escudos: 3 vidas representadas por ícones na HUD
- Torpedos de plasma: 30 munições limitadas, com munição infinita na fase 5
- Asteroides fragmentados: ao ser atingido, divide em 2 ou 3 pedaços menores
- Campo estelar com 200 estrelas em scroll contínuo

## Controles

| Tecla | Ação |
|-------|------|
| ← / → | Mover a nave horizontalmente |
| ↑ / ↓ | Mover a nave verticalmente |
| Espaço | Atirar torpedo de plasma |
| Enter | Avançar diálogos do Spock |

## Como executar

### Pré-requisitos

- Python 3.8+
- Pygame

### Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/TDE-2.git
cd TDE-2

# Instale a dependência
pip install pygame

# Execute o jogo
python principal.py
```

## Estrutura do projeto

```text
TDE-2/
├── principal.py      # Ponto de entrada do jogo
├── configuracao.py   # Constantes e configuração visual
├── entidades.py      # Estrelas, torpedos e asteroides
├── dialogos.py       # Falas do Spock
├── interface.py      # Desenho da UI e da nave
├── fases.py          # Controle de fases e chefe
└── joystix.otf       # Fonte pixel art personalizada
```

## Tecnologias

- Python 3
- Pygame
- Arquitetura: máquina de estados (`dialogue → playing → phase_clear → victory / game_over`)

## Fases e dificuldade

| Fase | Asteroides | Velocidade | Munição |
|------|------------|------------|---------|
| 1 | 6 | Baixa | 30 torpedos |
| 2 | 9 | Média | 30 torpedos |
| 3 | 12 | Alta | 30 torpedos |
| 4 | 16 | Muito alta | 30 torpedos |
| 5 (Chefe) | 1 gigante + 22 fragmentos | - | Infinita |

## Créditos

- Desenvolvido como projeto acadêmico (TDE-2)
- Inspirado no universo Star Trek
- Fonte: [Joystix](https://www.dafont.com/joystix.font) por Raymond Larabie

*"Viva longamente e prospere."* 🖖

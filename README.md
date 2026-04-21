# 🚀 USS Enterprise NCC-1701-E — Asteroid Dodger

> *"Fascinating. The asteroids are approaching at warp factor 3... I suggest we engage the plasma cannons."* — Spock

Um jogo 2D de arcade feito em Python com Pygame, onde você pilota a USS Enterprise NCC-1701-E em meio a um campo de asteroides hostil — em 5 fases de dificuldade crescente, com diálogos do Spock entre cada uma.

---

## Screenshots

<!-- Substitua pelos seus prints se quiser -->
![Gameplay](https://i.imgur.com/placeholder.png)

---

## Gameplay

- **5 fases** progressivas de asteroides
- **Fase 1–4:** campo de asteroides com velocidade e quantidade crescentes
- **Fase 5:** Boss final — um asteroide gigante que explode em 22 fragmentos
- **Sistema de escudos:** 3 vidas representadas por ícones na HUD
- **Plasma Torpedos:** 30 munições limitadas (na fase 5 ficam infinitos — equações de Boltzmann entram em ação)
- **Asteroides fragmentados:** ao ser atingido, divide em 2–3 pedaços menores
- **Campo estelar parallax** com 200 estrelas em scroll contínuo

---

## Controles

| Tecla | Ação |
|-------|------|
| `←` / `→` | Mover a nave horizontalmente |
| `↑` / `↓` | Mover a nave verticalmente |
| `Espaço` | Atirar torpedo de plasma |
| `Enter` | Avançar diálogos do Spock |

---

## Como rodar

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

# Rode o jogo
python main.py
```

---

## Estrutura do projeto

```
TDE-2/
├── main.py        # Código completo do jogo (860 linhas)
└── joystix.otf    # Fonte pixel art personalizada
```

---

## Tecnologias

- **Python 3** — linguagem principal
- **Pygame** — engine gráfica 2D, input, colisão, áudio
- **Arquitetura:** máquina de estados (`dialogue → playing → phase_clear → victory / game_over`)

---

## Fases e dificuldade

| Fase | Asteroides | Velocidade | Munição |
|------|-----------|------------|---------|
| 1 | 6 | Baixa | 30 torpedos |
| 2 | 8 | Média | 30 torpedos |
| 3 | 10 | Alta | 30 torpedos |
| 4 | 16 | Muito alta | 30 torpedos |
| 5 (Boss) | 1 gigante + 22 fragmentos | — | ∞ Infinito |

---

## Créditos

- Desenvolvido como projeto acadêmico (TDE-2)
- Inspirado no universo Star Trek
- Fonte: [Joystix](https://www.dafont.com/joystix.font) por Raymond Larabie

---

*"Live long and prosper."* 🖖

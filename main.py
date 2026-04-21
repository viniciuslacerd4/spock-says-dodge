import pygame
import random
import math

pygame.init()
FPS   = 60
CLOCK = pygame.time.Clock()

SCREEN_X, SCREEN_Y = 800, 600
SURFACE = pygame.display.set_mode((SCREEN_X, SCREEN_Y), pygame.RESIZABLE)
pygame.display.set_caption("USS Enterprise NCC-1701-E")

# ── Cores ─────────────────────────────────────────────────────────────────────
BLACK    = (0,   0,   0)
DARK_BG  = (3,   4,  12)
WHITE    = (255, 255, 255)
YELLOW   = (255, 215,   0)
RED      = (200,  25,  25)
GREEN    = (0,  200,  70)
ORANGE   = (220, 100,  25)
BLUE_GL  = (80,  160, 255)
CYAN     = (0,   210, 230)

# Paleta Enterprise
E_HULL   = (148, 152, 158)
E_DARK   = (55,  62,  72)
E_EDGE   = (182, 188, 196)
E_RED    = (148,  16,  16)
E_ORANGE = (205,  90,  22)
E_BLUE   = (75,  155, 248)

try:
    FONT_LG = pygame.font.Font("joystix.otf", 32)
    FONT_MD = pygame.font.Font("joystix.otf", 18)
    FONT_SM = pygame.font.Font("joystix.otf", 13)
    FONT_XS = pygame.font.Font("joystix.otf", 10)
except Exception:
    FONT_LG = pygame.font.SysFont("monospace", 32, bold=True)
    FONT_MD = pygame.font.SysFont("monospace", 18, bold=True)
    FONT_SM = pygame.font.SysFont("monospace", 13, bold=True)
    FONT_XS = pygame.font.SysFont("monospace", 10, bold=True)

MAX_AMMO   = 30
MAX_HEALTH = 3
FACING_ANGLES = {"up": 0, "right": 90, "down": 180, "left": 270}


def rot_pts(pts, angle_deg, cx=0, cy=0):
    r = math.radians(angle_deg)
    c, s = math.cos(r), math.sin(r)
    return [(int(cx + c*px - s*py), int(cy + s*px + c*py)) for px, py in pts]


# ══════════════════════════════════════════════════════════════════════════════
# ESTRELAS
# ══════════════════════════════════════════════════════════════════════════════
class Star:
    def __init__(self, rnd_y=True):
        self.x  = random.randint(0, SCREEN_X)
        self.y  = random.randint(0, SCREEN_Y) if rnd_y else 0
        self.sp = random.uniform(0.3, 1.4)
        self.sz = random.randint(1, 2)
        self.br = random.randint(80, 220)

    def update(self):
        self.y += self.sp
        if self.y > SCREEN_Y:
            self.x = random.randint(0, SCREEN_X)
            self.y = 0

    def draw(self, surf):
        c = self.br
        pygame.draw.circle(surf, (c, c, c), (int(self.x), int(self.y)), self.sz)


# ══════════════════════════════════════════════════════════════════════════════
# TORPEDO FOTÔNICO (tiro)
# ══════════════════════════════════════════════════════════════════════════════
class Torpedo:
    def __init__(self, x, y):
        self.x, self.y = float(x), float(y)
        self.spd  = 14
        self.alive = True

    def update(self):
        self.y -= self.spd
        if self.y < -10:
            self.alive = False

    def draw(self, surf):
        cx, cy = int(self.x), int(self.y)
        pygame.draw.line(surf, (60, 120, 200), (cx, cy + 14), (cx, cy), 2)
        pygame.draw.circle(surf, BLUE_GL,  (cx, cy), 5)
        pygame.draw.circle(surf, WHITE,    (cx, cy), 3)
        pygame.draw.circle(surf, CYAN,     (cx, cy), 1)

    def get_rect(self):
        return pygame.Rect(self.x - 5, self.y - 5, 10, 10)


# ══════════════════════════════════════════════════════════════════════════════
# ASTEROIDE
# ══════════════════════════════════════════════════════════════════════════════
def _make_rock(radius, seed):
    rng = random.Random(seed)
    n   = rng.randint(8, 13)
    pts = []
    for i in range(n):
        angle = math.radians(i * 360 / n + rng.uniform(-12, 12))
        r     = radius * rng.uniform(0.65, 1.30)
        pts.append((math.cos(angle) * r, math.sin(angle) * r))
    return pts


class Asteroid:
    # generation: 0=grande, 1=médio, 2=pequeno, -1=boss
    SIZE_MAP = {-1: 118, 0: 32, 1: 20, 2: 12}
    COLOR_MAP = {
        -1: (100, 85, 65),
        0:  (92,  78, 58),
        1:  (80,  68, 52),
        2:  (70,  60, 46),
    }

    def __init__(self, x, y, gen=0, vx=None, vy=None):
        self.x, self.y = float(x), float(y)
        self.gen  = gen
        self.size = self.SIZE_MAP.get(gen, 24)
        self.vx   = vx if vx is not None else random.uniform(-1.0, 1.0)
        self.vy   = vy if vy is not None else random.uniform(1.2, 2.8)
        self.alive      = True
        self.rotation   = random.uniform(0, 360)
        self.rot_speed  = random.uniform(-1.5, 1.5)
        self.seed       = random.randint(0, 9999)
        self._pts       = _make_rock(self.size, self.seed)
        bc              = self.COLOR_MAP.get(gen, (85, 72, 55))
        self.color      = (bc[0] + random.randint(-8, 8),
                           bc[1] + random.randint(-8, 8),
                           bc[2] + random.randint(-8, 8))
        self.hit_t      = 0

    def update(self):
        self.x        += self.vx
        self.y        += self.vy
        self.rotation  = (self.rotation + self.rot_speed) % 360
        if self.hit_t > 0: self.hit_t -= 1
        # Rebate nas bordas laterais
        if self.x < self.size:  self.x = self.size;              self.vx =  abs(self.vx)
        if self.x > SCREEN_X - self.size: self.x = SCREEN_X - self.size; self.vx = -abs(self.vx)
        # Sai pelo fundo OU pelo topo — fragmentos que voam pra cima também morrem
        if self.y > SCREEN_Y + self.size + 20 or self.y < -self.size - 40:
            self.alive = False

    def draw(self, surf):
        pts   = rot_pts(self._pts, self.rotation, self.x, self.y)
        col   = (255, 140, 80) if self.hit_t > 0 else self.color
        edge  = (min(255, col[0] + 35), min(255, col[1] + 28), min(255, col[2] + 20))
        pygame.draw.polygon(surf, col,  pts)
        pygame.draw.polygon(surf, edge, pts, 2)
        # Cratera(s) de detalhe
        cx, cy = int(self.x), int(self.y)
        cr_col = (max(0, col[0]-25), max(0, col[1]-20), max(0, col[2]-15))
        if self.size >= 20:
            pygame.draw.circle(surf, cr_col, (cx + self.size//4, cy - self.size//4), self.size//5, 2)
        if self.size >= 30:
            pygame.draw.circle(surf, cr_col, (cx - self.size//3, cy + self.size//5), self.size//6, 2)

    def get_rect(self):
        s = int(self.size * 0.75)
        return pygame.Rect(self.x - s, self.y - s, s*2, s*2)

    def split(self):
        """Retorna lista de asteroides filhos ao ser destruído."""
        if self.gen == -1:
            # Boss explode em muitos pedaços
            pieces = []
            for _ in range(22):
                angle = random.uniform(0, 360)
                spd   = random.uniform(2.5, 5.5)
                vx    = math.cos(math.radians(angle)) * spd
                vy    = math.sin(math.radians(angle)) * spd + 0.5
                pieces.append(Asteroid(self.x, self.y, gen=2, vx=vx, vy=vy))
            return pieces
        if self.gen >= 2:
            return []  # muito pequeno, some
        # Chance: 40% some, 40% vira 2, 20% vira 3
        n = random.choices([0, 2, 3], weights=[4, 4, 2])[0]
        pieces = []
        for i in range(n):
            angle = random.uniform(0, 360)
            spd   = random.uniform(2.0, 4.0)
            vx    = math.cos(math.radians(angle)) * spd
            vy    = math.sin(math.radians(angle)) * spd + 0.5
            pieces.append(Asteroid(self.x, self.y, gen=self.gen + 1, vx=vx, vy=vy))
        return pieces

    def hit(self):
        self.hit_t = 8


# ══════════════════════════════════════════════════════════════════════════════
# USS ENTERPRISE NCC-1701-E (top-down, facing UP)
# ══════════════════════════════════════════════════════════════════════════════
def draw_enterprise(surf, cx, cy, flicker):
    if flicker:
        return

    def rp(pts):
        return [(int(cx + px), int(cy + py)) for px, py in pts]

    def rpt(x, y):
        return (int(cx + x), int(cy + y))

    # ── Casco secundário / pescoço ─────────────────────────────────────────
    neck = rp([(-11,10),( 11,10),(14,52),(-14,52)])
    pygame.draw.polygon(surf, E_DARK, neck)
    pygame.draw.polygon(surf, E_EDGE, neck, 1)

    # ── Seção primária: disco ──────────────────────────────────────────────
    saucer = [(math.cos(math.radians(i*15-90))*58,
               math.sin(math.radians(i*15-90))*50) for i in range(24)]
    pygame.draw.polygon(surf, E_HULL, rp(saucer))
    pygame.draw.polygon(surf, E_DARK, rp(saucer), 2)

    # Anéis de detalhe concêntricos
    for rx, ry in [(48,41),(36,31),(22,19)]:
        ring = [(math.cos(math.radians(i*15-90))*rx,
                 math.sin(math.radians(i*15-90))*ry) for i in range(24)]
        pygame.draw.polygon(surf, E_DARK, rp(ring), 1)

    # Listras vermelhas (deflector stripe)
    for rx, ry in [(50,43),(51,44)]:
        stripe = [(math.cos(math.radians(i*15-90))*rx,
                   math.sin(math.radians(i*15-90))*ry) for i in range(24)]
        pygame.draw.polygon(surf, E_RED, rp(stripe), 1)

    # Seção escura central
    center = [(math.cos(math.radians(i*22.5-90))*18,
               math.sin(math.radians(i*22.5-90))*15) for i in range(16)]
    pygame.draw.polygon(surf, E_DARK, rp(center))

    # Cúpula da ponte (frente do saucer)
    bridge = rpt(0, -42)
    pygame.draw.circle(surf, E_HULL, bridge, 9)
    pygame.draw.circle(surf, E_DARK, bridge, 5)

    # ── Pylons das nacelas ─────────────────────────────────────────────────
    r_pylon = rp([(12,28),(24,28),(50,56),(40,56)])
    l_pylon = rp([(-12,28),(-24,28),(-50,56),(-40,56)])
    for pylon in (r_pylon, l_pylon):
        pygame.draw.polygon(surf, E_DARK, pylon)
        pygame.draw.polygon(surf, E_EDGE, pylon, 1)

    # ── Nacelas (cápsulas longas) ──────────────────────────────────────────
    for nx in (48, -48):
        nac = [(nx + math.cos(math.radians(i*22.5-90))*9,
                60  + math.sin(math.radians(i*22.5-90))*30) for i in range(16)]
        pygame.draw.polygon(surf, E_DARK, rp(nac))
        pygame.draw.polygon(surf, E_EDGE, rp(nac), 2)

        # Coletor Bussard (frente, laranja)
        bc = rpt(nx, 32)
        pygame.draw.ellipse(surf, E_ORANGE, (bc[0]-8, bc[1]-5, 16, 10))
        pygame.draw.ellipse(surf, (255,140,40), (bc[0]-5, bc[1]-3, 10, 6))

        # Brilho da nacela (traseira, azul)
        ne = rpt(nx, 88)
        pygame.draw.ellipse(surf, E_BLUE, (ne[0]-8, ne[1]-5, 16, 10))
        pygame.draw.ellipse(surf, WHITE,   (ne[0]-5, ne[1]-3, 10, 6))


# ══════════════════════════════════════════════════════════════════════════════
# DIÁLOGO DO SPOCK
# ══════════════════════════════════════════════════════════════════════════════

# Linhas por fase. Cada fase tem páginas (lista de listas). SPACE avança.
DIALOGUES = [
    # fase 1
    [[
        "Capitao, sensores detectaram",
        "um campo de asteroides a frente.",
        "Nossos torpedos de fotons",
        "sao limitados. Use-os com",
        "parcimonia.",
        " ",
        "*levanta uma sobrancelha*",
        "Isso seria... logico.",
    ]],
    # fase 2
    [[
        "Fascinante.",
        "O campo esta mais denso.",
        "Estatisticamente, isso e ruim.",
        " ",
        "Aumente a velocidade de evasao.",
    ]],
    # fase 3
    [[
        "Capitao, os asteroides estao",
        "se fragmentando ao serem",
        "atingidos. Podem virar 2 ou 3.",
        " ",
        "A probabilidade de",
        "sobrevivermos e de 73.6%.",
        " ",
        "*levanta sobrancelha dupla*",
        "Subotimo.",
    ]],
    # fase 4
    [[
        "O campo esta quase no limite",
        "do suportavel, capitao.",
        " ",
        "Mas a matematica nao mente.",
        "Estamos quase la.",
        " ",
        "Nao morra agora.",
        "Seria... inconveniente.",
    ]],
    # fase 5 (2 paginas)
    [
        [
            "Capitao. O asteroide central",
            "gerou um campo de taquions",
            "de nivel 9, provocando uma",
            "ressonancia quantica de",
            "Heisenberg tipo IV...",
            " ",
            "[ESPACO para continuar]",
        ],
        [
            "Em termos simples para",
            "uma mente nao-vulcana:",
            "e uma pedra MUITO GRANDE.",
            " ",
            "POREM: usei as equacoes de",
            "Boltzmann para recarregar",
            "nossos canhoes de plasma.",
            "Municao: INFINITA.",
            " ",
            "*levanta sobrancelha*",
            "Ate eu acho isso satisfatorio.",
        ],
    ],
    # vitória (fase 6 fictícia)
    [[
        "A probabilidade de",
        "sobrevivermos era 0.0000042%.",
        " ",
        "Altamente ilógico.",
        " ",
        "Mas bem feito, capitao.",
        " ",
        "*levanta AMBAS as sobrancelhas*",
    ]],
]


def draw_spock(surf, cx, cy):
    """Desenha o Spock em pé (simples mas reconhecível)."""
    SKIN  = (205, 170, 135)
    HAIR  = (18,  18,  18)
    SHIRT = (25,  55, 130)   # uniforme azul (Sciences division)

    # Corpo (uniforme)
    pygame.draw.rect(surf, SHIRT, (cx-20, cy-15, 40, 65))
    pygame.draw.polygon(surf, (15,35,100), [(cx-20,cy-15),(cx+20,cy-15),(cx+16,cy-30),(cx-16,cy-30)])

    # Pernas
    pygame.draw.rect(surf, (15,15,25), (cx-18, cy+50, 14, 30))
    pygame.draw.rect(surf, (15,15,25), (cx+4,  cy+50, 14, 30))

    # Pescoço
    pygame.draw.rect(surf, SKIN, (cx-7, cy-30, 14, 16))

    # Cabeça (oval)
    pygame.draw.ellipse(surf, SKIN, (cx-18, cy-70, 36, 42))

    # Cabelo (franja reta — bowl cut vulcano)
    pygame.draw.ellipse(surf, HAIR, (cx-18, cy-72, 36, 22))
    pygame.draw.rect(surf, HAIR,   (cx-18, cy-62, 36, 10))

    # Orelhas pontudas (o detalhe mais importante!)
    pygame.draw.polygon(surf, SKIN, [(cx-18, cy-54), (cx-26, cy-62), (cx-18, cy-48)])
    pygame.draw.polygon(surf, SKIN, [(cx+18, cy-54), (cx+26, cy-62), (cx+18, cy-48)])
    pygame.draw.polygon(surf, (180,145,110), [(cx-18,cy-54),(cx-25,cy-61),(cx-18,cy-50)], 1)
    pygame.draw.polygon(surf, (180,145,110), [(cx+18,cy-54),(cx+25,cy-61),(cx+18,cy-50)], 1)

    # Sobrancelhas (esquerda reta, direita levantada — expressão icônica)
    pygame.draw.line(surf, HAIR, (cx-14, cy-42), (cx-4, cy-46), 2)  # esq levantada (lado de cá)
    pygame.draw.line(surf, HAIR, (cx+4,  cy-46), (cx+14, cy-42), 2) # dir reta

    # Olhos
    pygame.draw.ellipse(surf, (50, 70, 35), (cx-11, cy-40, 7, 5))
    pygame.draw.ellipse(surf, (50, 70, 35), (cx+4,  cy-40, 7, 5))

    # Insígnia Starfleet
    pygame.draw.polygon(surf, YELLOW,
        [(cx-5,cy-10),(cx,cy-16),(cx+5,cy-10),(cx,cy-4)])
    pygame.draw.polygon(surf, (200,160,0),
        [(cx-5,cy-10),(cx,cy-16),(cx+5,cy-10),(cx,cy-4)], 1)


def draw_dialogue(surf, lines, page, total_pages, stars):
    """Tela de diálogo: fundo space + Spock + balão."""
    surf.fill(DARK_BG)
    for s in stars: s.draw(surf)

    # Fundo do painel de diálogo
    pygame.draw.rect(surf, (8, 10, 22), (0, SCREEN_Y-220, SCREEN_X, 220))
    pygame.draw.line(surf, YELLOW, (0, SCREEN_Y-220), (SCREEN_X, SCREEN_Y-220), 2)

    # Spock à esquerda
    draw_spock(surf, 80, SCREEN_Y - 90)

    # Balão de fala
    bx, by, bw, bh = 160, SCREEN_Y-215, SCREEN_X-170, 210
    pygame.draw.rect(surf, (12, 14, 30), (bx, by, bw, bh), border_radius=10)
    pygame.draw.rect(surf, YELLOW, (bx, by, bw, bh), 2, border_radius=10)

    # Seta do balão apontando para o Spock
    pygame.draw.polygon(surf, (12,14,30),
        [(bx, by+80), (bx-18, by+100), (bx, by+120)])
    pygame.draw.line(surf, YELLOW, (bx, by+80),  (bx-18, by+100), 2)
    pygame.draw.line(surf, YELLOW, (bx-18, by+100), (bx, by+120), 2)

    # Texto
    for i, line in enumerate(lines):
        col = CYAN if line.startswith("*") else WHITE
        t   = FONT_SM.render(line, True, col)
        surf.blit(t, (bx + 14, by + 10 + i * 18))

    # Indicador de página
    if total_pages > 1:
        pg = FONT_XS.render(f"[{page+1}/{total_pages}]", True, (100,100,100))
        surf.blit(pg, (bx + bw - pg.get_width() - 10, by + bh - 18))

    # Hint
    hint = FONT_XS.render("PRESSIONE ESPACO PARA CONTINUAR", True, YELLOW)
    surf.blit(hint, (SCREEN_X - hint.get_width() - 20, SCREEN_Y - 38))


# ══════════════════════════════════════════════════════════════════════════════
# GERENCIADOR DE FASES
# ══════════════════════════════════════════════════════════════════════════════
PHASE_CFG = [
    # count, gen, vy_range,     vx_range,       spawn_interval
    {"count":  6, "gen": 0, "vy": (2.2, 3.5), "vx": (-1.2, 1.2), "interval": 80},
    {"count":  9, "gen": 0, "vy": (2.8, 4.2), "vx": (-1.8, 1.8), "interval": 65},
    {"count": 12, "gen": 0, "vy": (3.4, 5.0), "vx": (-2.2, 2.2), "interval": 52},
    {"count": 16, "gen": 0, "vy": (4.0, 6.0), "vx": (-2.6, 2.6), "interval": 40},
    # Fase 5: boss
    {"boss": True},
]


class PhaseManager:
    def __init__(self):
        self.phase       = 0      # 0-indexed (fase 1 = índice 0)
        self.asteroids   = []
        self.spawn_queue = []     # [(frame_to_spawn, Asteroid), ...]
        self.frame       = 0
        self.boss        = None
        self.boss_dead   = False
        self.debris_mode = False  # após boss morrer, só desviar
        self.cleared     = False  # fase concluída

    def start_phase(self):
        self.asteroids   = []
        self.spawn_queue = []
        self.frame       = 0
        self.boss        = None
        self.boss_dead   = False
        self.debris_mode = False
        self.cleared     = False
        cfg = PHASE_CFG[self.phase]

        if cfg.get("boss"):
            # Boss entra devagar do centro do topo
            self.boss = Asteroid(SCREEN_X//2, -80, gen=-1, vx=0, vy=0.3)
        else:
            interval = cfg["interval"]
            for i in range(cfg["count"]):
                x  = random.randint(50, SCREEN_X - 50)
                vy = random.uniform(*cfg["vy"])
                vx = random.uniform(*cfg["vx"])
                self.spawn_queue.append((i * interval, Asteroid(x, -50, gen=cfg["gen"], vx=vx, vy=vy)))

    def update(self):
        self.frame += 1

        # Spawnar da fila
        while self.spawn_queue and self.spawn_queue[0][0] <= self.frame:
            _, a = self.spawn_queue.pop(0)
            self.asteroids.append(a)

        for a in self.asteroids: a.update()
        self.asteroids = [a for a in self.asteroids if a.alive]

        if self.boss and not self.debris_mode:
            self.boss.update()
            # Boss para no centro após entrar
            if self.boss.y >= 150:
                self.boss.vy  = 0
                self.boss.vx  = math.sin(self.frame * 0.018) * 1.8  # sweep suave

        # Verificar se fase foi limpa
        all_spawned = not self.spawn_queue
        if not self.boss and all_spawned and not self.asteroids and not self.cleared:
            if not self.debris_mode:
                self.cleared = True

        if self.debris_mode and not self.asteroids:
            self.cleared = True

    def hit_boss(self):
        """Retorna lista de debris se o boss morrer."""
        if not self.boss or not self.boss.alive:
            return []
        self.boss.hit()
        self.boss.hit_t = 10
        # Boss tem HP implícito via tamanho — usamos contador separado
        if not hasattr(self.boss, "hp"):
            self.boss.hp = 30
        self.boss.hp -= 1
        if self.boss.hp <= 0:
            debris = self.boss.split()
            self.boss.alive = False
            self.boss = None
            self.boss_dead  = True
            self.debris_mode = True
            self.asteroids  = debris
            return debris
        return []

    def add_fragments(self, frags):
        self.asteroids.extend(frags)

    @property
    def is_boss_phase(self):
        return PHASE_CFG[self.phase].get("boss", False)

    @property
    def boss_hp(self):
        return getattr(self.boss, "hp", 30) if self.boss else 0

    @property
    def boss_max_hp(self):
        return 30


# ══════════════════════════════════════════════════════════════════════════════
# HUD
# ══════════════════════════════════════════════════════════════════════════════
def draw_hud(surf, score, health, ammo, phase_num, infinite_ammo, boss_pm=None):
    pygame.draw.rect(surf, (0, 0, 0), (0, 0, SCREEN_X, 46))
    pygame.draw.line(surf, YELLOW, (0, 46), (SCREEN_X, 46), 2)

    surf.blit(FONT_MD.render(f"SCORE: {score:05d}", True, YELLOW), (10, 13))

    ph = FONT_MD.render(f"FASE {phase_num}/5", True, CYAN)
    surf.blit(ph, (SCREEN_X//2 - ph.get_width()//2, 13))

    # Saúde (escudos)
    surf.blit(FONT_XS.render("ESCUDOS", True, BLUE_GL), (SCREEN_X-310, 6))
    for i in range(MAX_HEALTH):
        col = BLUE_GL if i < health else (22, 40, 70)
        bx  = SCREEN_X - 263 + i * 38
        pygame.draw.polygon(surf, col,    [(bx+12,8),(bx+24,20),(bx+12,34),(bx,20)])
        pygame.draw.polygon(surf, YELLOW, [(bx+12,8),(bx+24,20),(bx+12,34),(bx,20)], 1)

    # Rodapé ammo
    pygame.draw.rect(surf, BLACK, (0, SCREEN_Y-28, SCREEN_X, 28))
    pygame.draw.line(surf, (40,40,70), (0, SCREEN_Y-28), (SCREEN_X, SCREEN_Y-28), 1)
    if infinite_ammo:
        ac = CYAN
        at = "PLASMA: INFINITO"
    else:
        ac = GREEN if ammo > 10 else (YELLOW if ammo > 0 else RED)
        at = f"TORPEDOS: {ammo:02d}/{MAX_AMMO}"
    surf.blit(FONT_SM.render(at, True, ac), (10, SCREEN_Y-22))
    surf.blit(FONT_XS.render("SETAS=MOVER  ESPACO=ATIRAR", True, (55,55,55)),
              (SCREEN_X-280, SCREEN_Y-20))

    # Barra de HP do Boss
    if boss_pm and boss_pm.boss:
        bw, bh = 280, 14
        bx = SCREEN_X//2 - bw//2
        by = 50
        pygame.draw.rect(surf, (40, 0, 0), (bx, by, bw, bh))
        hp_w = int(bw * boss_pm.boss_hp / boss_pm.boss_max_hp)
        pygame.draw.rect(surf, RED, (bx, by, hp_w, bh))
        pygame.draw.rect(surf, YELLOW, (bx, by, bw, bh), 2)
        lbl = FONT_XS.render(f"ASTEROIDE CENTRAL  {boss_pm.boss_hp}/{boss_pm.boss_max_hp}", True, YELLOW)
        surf.blit(lbl, (SCREEN_X//2 - lbl.get_width()//2, by - 14))


def draw_overlay(surf, lines, sub=None, score=None):
    ov = pygame.Surface((SCREEN_X, SCREEN_Y), pygame.SRCALPHA)
    ov.fill((0, 0, 0, 170))
    surf.blit(ov, (0, 0))
    y = SCREEN_Y//2 - 80
    for text, col, font in lines:
        s = font.render(text, True, col)
        surf.blit(s, (SCREEN_X//2 - s.get_width()//2, y))
        y += s.get_height() + 8
    if score is not None:
        s = FONT_MD.render(f"PONTUACAO: {score:05d}", True, YELLOW)
        surf.blit(s, (SCREEN_X//2 - s.get_width()//2, y + 8))
        y += s.get_height() + 14
    if sub:
        s = FONT_SM.render(sub, True, WHITE)
        surf.blit(s, (SCREEN_X//2 - s.get_width()//2, y + 8))


# ══════════════════════════════════════════════════════════════════════════════
# ESTADO GLOBAL
# ══════════════════════════════════════════════════════════════════════════════
def init_game():
    pm = PhaseManager()
    return {
        "score":        0,
        "health":       MAX_HEALTH,
        "ammo":         MAX_AMMO,
        "px":           float(SCREEN_X // 2),
        "py":           float(SCREEN_Y - 110),
        "pdx":          0,
        "pdy":          0,
        "pspeed":       5,
        "invincible":   0,
        "shoot_cd":     0,
        "torpedoes":    [],
        "stars":        [Star() for _ in range(200)],
        "pm":           pm,
        "state":        "dialogue",   # dialogue | playing | phase_clear | victory_dlg | victory | game_over
        "dlg_phase":    0,            # qual conjunto de diálogo exibir (= fase)
        "dlg_page":     0,            # página atual dentro do diálogo
        "clear_timer":  0,
        "infinite_ammo": False,
        "game_over":    False,
        "victory":      False,
    }


g = init_game()
g["pm"].start_phase()   # já carrega fase 1 mas não spawna — dialogue vem antes


# ══════════════════════════════════════════════════════════════════════════════
# LOOP PRINCIPAL
# ══════════════════════════════════════════════════════════════════════════════
while True:
    SCREEN_X, SCREEN_Y = pygame.display.get_surface().get_size()
    CLOCK.tick(FPS)

    pm = g["pm"]

    # ── Eventos ───────────────────────────────────────────────────────────────
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); exit()

        if event.type == pygame.KEYDOWN:

            # Reiniciar do game over / vitória
            if event.key == pygame.K_r and g["state"] in ("game_over", "victory"):
                g = init_game()
                g["pm"].start_phase()
                continue

            # Avançar diálogo
            if event.key == pygame.K_SPACE and g["state"] == "dialogue":
                dlg_set  = DIALOGUES[g["dlg_phase"]]
                next_page = g["dlg_page"] + 1
                if next_page >= len(dlg_set):
                    # Diálogo terminou → jogar
                    if g["dlg_phase"] == 5:       # diálogo de vitória final
                        g["state"] = "victory"
                    else:
                        g["state"]  = "playing"
                        if g["dlg_phase"] == 4:   # fase 5 = infinite ammo
                            g["infinite_ammo"] = True
                        g["pm"].start_phase()
                else:
                    g["dlg_page"] = next_page
                continue

            if g["state"] == "playing":
                if event.key == pygame.K_UP:    g["pdy"] = -1
                elif event.key == pygame.K_DOWN: g["pdy"] =  1
                elif event.key == pygame.K_LEFT: g["pdx"] = -1
                elif event.key == pygame.K_RIGHT:g["pdx"] =  1
                elif event.key == pygame.K_SPACE:
                    can_shoot = g["infinite_ammo"] or g["ammo"] > 0
                    if g["shoot_cd"] <= 0 and can_shoot:
                        g["torpedoes"].append(Torpedo(g["px"], g["py"] - 50))
                        if not g["infinite_ammo"]:
                            g["ammo"] -= 1
                        g["shoot_cd"] = 14

        if event.type == pygame.KEYUP and g["state"] == "playing":
            if event.key in (pygame.K_UP, pygame.K_DOWN):   g["pdy"] = 0
            if event.key in (pygame.K_LEFT, pygame.K_RIGHT): g["pdx"] = 0

    # ══════════════════════════════════════════════════════════════════════════
    # ESTADOS
    # ══════════════════════════════════════════════════════════════════════════

    # ── DIÁLOGO ───────────────────────────────────────────────────────────────
    if g["state"] == "dialogue":
        for s in g["stars"]: s.update()
        dlg_set = DIALOGUES[g["dlg_phase"]]
        draw_dialogue(SURFACE, dlg_set[g["dlg_page"]],
                      g["dlg_page"], len(dlg_set), g["stars"])
        pygame.display.flip()
        continue

    # ── PAUSA ENTRE FASES ─────────────────────────────────────────────────────
    if g["state"] == "phase_clear":
        g["clear_timer"] -= 1
        if g["clear_timer"] <= 0:
            next_phase = pm.phase + 1
            if next_phase >= len(PHASE_CFG):
                # Vitória! Diálogo final do Spock
                g["state"]     = "dialogue"
                g["dlg_phase"] = 5
                g["dlg_page"]  = 0
            else:
                pm.phase       = next_phase
                g["state"]     = "dialogue"
                g["dlg_phase"] = next_phase
                g["dlg_page"]  = 0
        SURFACE.fill(DARK_BG)
        for s in g["stars"]: s.draw(SURFACE)
        draw_overlay(SURFACE, [
            (f"FASE {pm.phase} CONCLUIDA!", GREEN, FONT_LG),
        ], sub="Preparando proxima fase...")
        pygame.display.flip()
        continue

    # ── VITÓRIA ───────────────────────────────────────────────────────────────
    if g["state"] == "victory":
        SURFACE.fill(DARK_BG)
        for s in g["stars"]: s.update(); s.draw(SURFACE)
        draw_overlay(SURFACE,
            [("MISSAO CONCLUIDA", YELLOW, FONT_LG),
             ("Campo de asteroides eliminado!", CYAN, FONT_MD)],
            sub="PRESSIONE R PARA JOGAR NOVAMENTE", score=g["score"])
        pygame.display.flip()
        continue

    # ── GAME OVER ─────────────────────────────────────────────────────────────
    if g["state"] == "game_over":
        SURFACE.fill(DARK_BG)
        for s in g["stars"]: s.update(); s.draw(SURFACE)
        draw_overlay(SURFACE,
            [("ENTERPRISE DESTRUIDA", RED, FONT_LG),
             ("\"Logicamente... previsto.\"", CYAN, FONT_MD),
             ("         - Spock", WHITE, FONT_SM)],
            sub="PRESSIONE R PARA REINICIAR", score=g["score"])
        pygame.display.flip()
        continue

    # ══════════════════════════════════════════════════════════════════════════
    # PLAYING — update
    # ══════════════════════════════════════════════════════════════════════════
    for s in g["stars"]: s.update()

    # Jogador
    g["px"] = max(60, min(SCREEN_X-60, g["px"] + g["pdx"] * g["pspeed"]))
    g["py"] = max(50, min(SCREEN_Y-50, g["py"] + g["pdy"] * g["pspeed"]))
    if g["invincible"] > 0: g["invincible"] -= 1
    if g["shoot_cd"]   > 0: g["shoot_cd"]   -= 1

    # Torpedos
    for t in g["torpedoes"]: t.update()
    g["torpedoes"] = [t for t in g["torpedoes"] if t.alive]

    # Fase
    pm.update()

    # ── Colisão torpedo × asteroide ───────────────────────────────────────────
    all_rocks = pm.asteroids[:]
    if pm.boss:
        boss_rect = pm.boss.get_rect()

    for t in g["torpedoes"]:
        if not t.alive: continue
        # vs boss
        if pm.boss and pm.boss.alive:
            if t.get_rect().colliderect(boss_rect):
                t.alive = False
                pm.hit_boss()
                g["score"] += 3
                continue
        # vs asteroides
        for a in all_rocks:
            if a.alive and t.get_rect().colliderect(a.get_rect()):
                t.alive = False
                a.hit()
                frags = a.split()
                a.alive = False
                pm.add_fragments(frags)
                g["score"] += 10 if a.gen == 0 else (5 if a.gen == 1 else 2)
                break

    pm.asteroids = [a for a in pm.asteroids if a.alive]
    g["torpedoes"] = [t for t in g["torpedoes"] if t.alive]

    # ── Colisão Enterprise × asteroide ───────────────────────────────────────
    ship_rect = pygame.Rect(g["px"]-22, g["py"]-18, 44, 36)
    if g["invincible"] == 0:
        hit_any = False
        for a in pm.asteroids:
            if a.alive and ship_rect.colliderect(a.get_rect()):
                hit_any = True
                a.alive = False
                break
        if pm.boss and pm.boss.alive and ship_rect.colliderect(pm.boss.get_rect()):
            hit_any = True
        if hit_any:
            g["health"]     -= 1
            g["invincible"]  = 100
            if g["health"] <= 0:
                g["state"] = "game_over"

    # ── Fase concluída → próxima ──────────────────────────────────────────────
    if pm.cleared:
        g["state"]      = "phase_clear"
        g["clear_timer"] = 120

    # ══════════════════════════════════════════════════════════════════════════
    # RENDER
    # ══════════════════════════════════════════════════════════════════════════
    SURFACE.fill(DARK_BG)
    for s in g["stars"]: s.draw(SURFACE)

    # Asteroides
    for a in pm.asteroids: a.draw(SURFACE)
    if pm.boss and pm.boss.alive: pm.boss.draw(SURFACE)

    # Torpedos
    for t in g["torpedoes"]: t.draw(SURFACE)

    # Nave (com flicker ao ser atingida)
    flicker = g["invincible"] > 0 and g["invincible"] % 8 < 4
    draw_enterprise(SURFACE, int(g["px"]), int(g["py"]), flicker)

    # HUD
    boss_arg = pm if pm.is_boss_phase else None
    draw_hud(SURFACE, g["score"], g["health"], g["ammo"],
             pm.phase + 1, g["infinite_ammo"], boss_arg)

    # Aviso: modo debris
    if pm.debris_mode:
        msg = FONT_MD.render("DESVIE DOS DESTROCOS!", True, RED)
        SURFACE.blit(msg, (SCREEN_X//2 - msg.get_width()//2, SCREEN_Y//2 - 14))

    pygame.display.flip()

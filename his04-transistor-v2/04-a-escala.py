"""A escala: de um a trilhões — frente História (Quem construiu isto), sépia/dourado.
Cabeçalho e helpers P0 copiados de scenes/_template.py."""
"""Template de cena da série. Copie o cabeçalho para cada arquivo de cena
(o render recebe só o sceneCode, sem imports locais).
Checklist completo em scenes/GUIA-DE-CENAS.md."""
from manim import *
import numpy as np

# Guardrail: 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo.
    Em ThreeDScene, fixe o grupo no frame e remova após o FadeOut
    (ver 04-a-paisagem-do-custo.py)."""
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)

def caixa(texto, cor=BLUE, w=2.8, h=0.85, fs=30):
    """Caixa com margem interna mínima de 0.35 por lado: a caixa cresce
    com o texto, o texto nunca encosta nem vaza (feedback 2026-12-11)."""
    t = Text(texto, font_size=fs)
    w = max(w, t.width + 0.7)
    h = max(h, t.height + 0.36)
    r = RoundedRectangle(corner_radius=0.14, width=w, height=h, color=cor,
                         fill_color=cor, fill_opacity=0.16, stroke_width=3)
    t.move_to(r.get_center())
    return VGroup(r, t)


def chip(texto, cor=BLUE, fs=30):
    t = Text(texto, font_size=fs)
    r = RoundedRectangle(corner_radius=0.12, width=max(1.0, t.width + 0.7),
                         height=max(0.66, t.height + 0.36), color=cor,
                         fill_color=cor, fill_opacity=0.18, stroke_width=3)
    t.move_to(r.get_center())
    return VGroup(r, t)


# --- Helpers P0 (inspirados no 3Blue1Brown, código nosso; ver
# ANALISE-3B1B.md). Copiar junto com o cabeçalho para cada cena. ---

def valor_cor(v, vmax=1.0):
    """Número -> cor: positivo azul, negativo vermelho, perto de zero
    quase branco; intensidade = magnitude (teto em vmax)."""
    t = min(abs(v) / vmax, 1.0) if vmax else 0.0
    base = BLUE if v >= 0 else RED
    return interpolate_color(WHITE, base, 0.25 + 0.75 * t)


def _ponto_na_borda(obj, direcao):
    """Ponto onde o raio centro+direcao sai da caixa envolvente de obj."""
    c = obj.get_center()
    dx, dy = direcao[0], direcao[1]
    ts = []
    if abs(dx) > 1e-6:
        ts.append((obj.width / 2) / abs(dx))
    if abs(dy) > 1e-6:
        ts.append((obj.height / 2) / abs(dy))
    return c + direcao * (min(ts) if ts else 0)


def seta_entre(a, b, rotulo=None, cor=GREY_B, fs=26):
    """Seta da borda de a até a borda de b (respiro 0.08 nas pontas,
    comprimento visível) com rótulo fora da linha, deslocado na
    perpendicular para cima. Devolve VGroup(seta[, rótulo])."""
    ca, cb = a.get_center(), b.get_center()
    d = cb - ca
    norma = np.linalg.norm(d[:2])
    direcao = d / norma if norma > 1e-6 else RIGHT
    inicio = _ponto_na_borda(a, direcao) + direcao * 0.08
    fim = _ponto_na_borda(b, -direcao) - direcao * 0.08
    seta = Arrow(inicio, fim, buff=0, color=cor, stroke_width=4,
                 max_tip_length_to_length_ratio=0.18)
    grupo = VGroup(seta)
    if rotulo is not None:
        t = Text(rotulo, font_size=fs, color=cor)
        perp = np.array([-direcao[1], direcao[0], 0.0])
        if perp[1] < 0:
            perp = -perp
        meio = (inicio + fim) / 2
        t.move_to(meio + perp * (t.height / 2 + 0.15))
        grupo.add(t)
    return grupo


def _esticar_fundo(item, largura=None, altura=None):
    """Uniformiza sem distorcer o texto: numa caixa()/chip() (VGroup
    fundo+texto) só o fundo estica e o texto recentra; objeto simples
    escala proporcionalmente."""
    if isinstance(item, VGroup) and len(item.submobjects) >= 2:
        fundo = item.submobjects[0]
        if largura is not None:
            fundo.stretch_to_fit_width(largura)
        if altura is not None:
            fundo.stretch_to_fit_height(altura)
        for resto in item.submobjects[1:]:
            resto.move_to(fundo.get_center())
    elif largura is not None:
        item.scale(largura / item.width)
    elif altura is not None:
        item.scale(altura / item.height)


def coluna(itens, buff=0.25):
    """Blocos empilhados com respiro >=0.25 e todos da mesma largura
    (a do maior bloco) — regra 'blocos do mesmo tamanho' num passo."""
    itens = list(itens)
    largura = max(i.width for i in itens)
    for i in itens:
        if i.width < largura - 1e-6:
            _esticar_fundo(i, largura=largura)
    return VGroup(*itens).arrange(DOWN, buff=buff)


def fileira(itens, buff=0.25):
    """Blocos lado a lado com respiro >=0.25 e todos da mesma altura."""
    itens = list(itens)
    altura = max(i.height for i in itens)
    for i in itens:
        if i.height < altura - 1e-6:
            _esticar_fundo(i, altura=altura)
    return VGroup(*itens).arrange(RIGHT, buff=buff)


def destaque(obj, cor=YELLOW, buff=0.18):
    """Destaque com teto: moldura entra, pulsa uma vez e sai; nunca
    cobre o diagrama. Amarelo é só para o foco do beat (um por vez).
    Uso: self.play(destaque(bloco))"""
    moldura = SurroundingRectangle(obj, buff=buff, color=cor,
                                   stroke_width=4, corner_radius=0.12)
    return Succession(
        Create(moldura, run_time=0.35),
        moldura.animate.set_stroke(width=7),
        moldura.animate.set_stroke(width=4),
        FadeOut(moldura, run_time=0.35),
    )


def cascata(grupo, anim=FadeIn, lag=None, run_time=1.2, **kw):
    """Entrada em cascata padronizada: lag proporcional ao tamanho do
    grupo (grupos grandes cascateiam suave, sem arrastar)."""
    itens = list(grupo.submobjects) if isinstance(grupo, VGroup) else list(grupo)
    if lag is None:
        lag = min(0.15, 1.0 / max(len(itens), 1))
    return LaggedStart(*[anim(i, **kw) for i in itens],
                       lag_ratio=lag, run_time=run_time)


def trocar_texto(scene, antigo, novo_texto, fs=None, cor=None, run_time=0.6):
    """Troca um texto por outro na mesma posição (FadeOut+FadeIn, nunca
    Transform entre textos) e DEVOLVE a referência nova:
    leg = trocar_texto(self, leg, 'novo texto')."""
    if fs is None:
        fs = getattr(antigo, "font_size", 30) if antigo is not None else 30
    if cor is None and antigo is not None:
        cor = antigo.get_color()
    novo = Text(novo_texto, font_size=fs, color=cor or WHITE)
    if novo.width > 12.4:
        novo.scale_to_fit_width(12.4)
    if antigo is None:
        scene.play(FadeIn(novo, shift=UP * 0.15), run_time=run_time)
        return novo
    novo.move_to(antigo.get_center())
    scene.play(AnimationGroup(FadeOut(antigo, shift=UP * 0.15),
                              FadeIn(novo, shift=UP * 0.15),
                              lag_ratio=0.35),
               run_time=run_time)
    return novo


def anotacao(texto):
    """Explicação curta do papel de um elemento (não só o nome):
    font 25, GREY_B, posicionar ao lado com next_to, fora de setas."""
    return Text(texto, font_size=25, color=GREY_B)



DOURO = ManimColor('#E3B341')
SEPIA = ManimColor('#C89B6A')


TEAL_H = ManimColor('#2EC4B6')
VERM = ManimColor('#E4572E')

def rotulo(txt, cor=WHITE, fs=30):
    return Text(txt, font_size=fs, color=cor)

def onda(x0, y0, largura, amp, cor, ciclos=2):
    pts = []
    for i in range(81):
        t = i / 80
        pts.append([x0 + largura * t, y0 + amp * np.sin(2 * np.pi * ciclos * t), 0])
    w = VMobject(color=cor, stroke_width=5)
    w.set_points_smoothly([np.array(p) for p in pts])
    return w

def fluxo(pontos, cor, n=6, raio=0.07):
    return VGroup(*[Dot(pontos[0], color=cor, radius=raio) for _ in range(n)])

def mover_fluxo(dots, destino, run_time=1.6):
    return LaggedStart(*[d.animate.move_to(destino) for d in dots],
                       lag_ratio=0.12, run_time=run_time)



# --- Âncoras nomeadas (referência única de layout, 2026-12-14):
# todo posicionamento deriva daqui, sem coordenadas soltas. ---
AREA_X = 6.2
AREA_TOPO = 3.35
AREA_BASE = -3.35
CENTRO = ORIGIN
ESQ = LEFT * 4.6
DIR = RIGHT * 4.6
MEIO_ESQ = LEFT * 2.3
MEIO_DIR = RIGHT * 2.3
LINHA_TITULO = 3.0
LINHA_BASE = -2.6

class EscalaTransistor(Scene):
    def construct(self):
        abertura(self, "A escala: de um a trilhões", Text("Moore", font_size=32, color=GREY_B))
        # --- dobrar: 1 -> 2 -> 4 -> 8 interruptores ---
        lab = rotulo("Moore · ×2", DOURO, 34).move_to(CENTRO + UP * LINHA_TITULO)
        def interruptor(x, y, s=1.0):
            return VGroup(
                Rectangle(width=0.62 * s, height=0.85 * s, color=TEAL_H, stroke_width=3,
                          fill_color=TEAL_H, fill_opacity=0.4).move_to([x, y, 0]),
                Line([x, y + 0.42 * s, 0], [x, y + 0.75 * s, 0], color=DOURO, stroke_width=4),
                Line([x - 0.42 * s, y, 0], [x - 0.2 * s, y, 0], color=VERM, stroke_width=4),
                Line([x, y - 0.42 * s, 0], [x, y - 0.75 * s, 0], color=DOURO, stroke_width=4))
        # grupos centrados na mesma linha (y=0.2), de ESQ a DIR
        um = interruptor(-4.6, 0.2, 1.6)
        self.play(FadeIn(lab), FadeIn(um), run_time=0.9)
        dois = VGroup(interruptor(-2.3, 0.95, 1.1), interruptor(-2.3, -0.55, 1.1))
        seta1 = Arrow(ESQ + RIGHT * 0.75 + UP * 0.2, MEIO_ESQ + LEFT * 0.55 + UP * 0.2,
                      buff=0.05, color=DOURO, stroke_width=6)
        self.play(Create(seta1), cascata(dois, run_time=0.9), run_time=0.9)
        quatro = VGroup(*[interruptor(0.15 + (i % 2) * 1.2, 0.85 - (i // 2) * 1.3, 0.85) for i in range(4)])
        seta2 = Arrow(MEIO_ESQ + RIGHT * 0.55 + UP * 0.2, CENTRO + LEFT * 0.55 + UP * 0.2,
                      buff=0.05, color=DOURO, stroke_width=6)
        self.play(Create(seta2), cascata(quatro, run_time=1.0), run_time=1.0)
        oito = VGroup(*[interruptor(3.3 + (i % 4) * 0.8, 0.75 - (i // 4) * 1.1, 0.62) for i in range(8)])
        seta3 = Arrow(CENTRO + RIGHT * 2.05 + UP * 0.2, DIR + LEFT * 1.65 + UP * 0.2,
                      buff=0.05, color=DOURO, stroke_width=6)
        self.play(Create(seta3), cascata(oito, run_time=1.1), run_time=1.1)
        cont = rotulo("1 → 2 → 4 → 8", SEPIA, 30).move_to(CENTRO + DOWN * 1.9)
        self.play(FadeIn(cont), run_time=0.8)
        self.wait(0.5)
        # --- o chip: mesma área, transistores menores e muito mais ---
        self.play(FadeOut(VGroup(um, dois, quatro, oito, seta1, seta2, seta3, cont)), run_time=0.7)
        chip = Square(side_length=4.3, color=DOURO, stroke_width=4,
                      fill_color=DOURO, fill_opacity=0.07).move_to([-2.3, -0.35, 0])
        pinos = VGroup()
        for i in range(6):
            pinos.add(Line([-4.45, 1.45 - i * 0.72, 0], [-4.95, 1.45 - i * 0.72, 0], color=GREY_B, stroke_width=4))
            pinos.add(Line([-0.15, 1.45 - i * 0.72, 0], [0.35, 1.45 - i * 0.72, 0], color=GREY_B, stroke_width=4))
        lab = trocar_texto(self, lab, "4004 · 1971", fs=34, cor=DOURO)
        contador = rotulo("2.300", TEAL_H, 44).move_to([3.6, 0.9, 0])
        lab_cont = rotulo("transistores", GREY_B, 28).move_to([3.6, 0.15, 0])
        grade1 = VGroup(*[Dot([-4.0 + (i % 7) * 0.56, 1.25 - (i // 7) * 0.56, 0],
                              color=TEAL_H, radius=0.13) for i in range(42)])
        self.play(Create(chip), FadeIn(pinos), FadeIn(contador), FadeIn(lab_cont),
                  cascata(grade1, run_time=1.2), run_time=1.2)
        self.wait(0.4)
        # dobra de novo e de novo: pontos menores, contador explode
        grade2 = VGroup(*[Dot([-4.15 + (i % 12) * 0.34, 1.4 - (i // 12) * 0.34, 0],
                              color=TEAL_H, radius=0.075) for i in range(132)])
        self.play(FadeOut(grade1), cascata(grade2, run_time=1.3), run_time=1.3)
        contador = trocar_texto(self, contador, "1 milhão", fs=40, cor=TEAL_H)
        grade3 = VGroup(*[Dot([-4.22 + (i % 20) * 0.2, 1.48 - (i // 20) * 0.2, 0],
                              color=DOURO, radius=0.045) for i in range(380)])
        self.play(FadeOut(grade2), cascata(grade3, run_time=1.2), run_time=1.2)
        contador = trocar_texto(self, contador, "10 bilhões", fs=42, cor=DOURO)
        self.play(FadeOut(lab_cont), run_time=0.4)
        lab = trocar_texto(self, lab, "celular · hoje", fs=34, cor=DOURO)
        # o chip entra no bolso: contorno de celular ao redor
        celular = RoundedRectangle(corner_radius=0.45, width=3.1, height=5.6, color=SEPIA,
                                   stroke_width=4).move_to([3.6, -0.35, 0])
        chip_mini = Square(side_length=1.15, color=DOURO, stroke_width=3,
                           fill_color=DOURO, fill_opacity=0.35).move_to([3.6, -1.35, 0])
        self.play(Create(celular), FadeIn(chip_mini),
                  contador.animate.move_to([3.6, 1.15, 0]), run_time=1.2)
        self.wait(0.1)
        # --- a máquina de Turing é a mesma; o componente encolheu ---
        self.play(FadeOut(VGroup(chip, pinos, grade3, celular, chip_mini, contador)), run_time=0.8)
        lab = trocar_texto(self, lab, "Turing · 1936", fs=34, cor=DOURO)
        fita = VGroup()
        for i in range(9):
            cel = Square(side_length=1.05, color=SEPIA, stroke_width=3,
                         fill_color=SEPIA, fill_opacity=0.12).move_to([-4.4 + i * 1.1, 0.75, 0])
            fita.add(cel)
        simbolos = VGroup(*[rotulo(s, WHITE, 34).move_to([-4.4 + i * 1.1, 0.75, 0])
                            for i, s in enumerate(["1", "0", "1", "1", "0", "0", "1", "0", "1"])])
        cabeca = Triangle(color=DOURO, fill_color=DOURO, fill_opacity=0.85).scale(0.32)
        cabeca.rotate(PI).move_to([-4.4, 1.85, 0])
        self.play(cascata(fita, run_time=1.2), cascata(simbolos, run_time=1.2),
                  FadeIn(cabeca), run_time=1.2)
        self.play(cabeca.animate.move_to([-1.1, 1.85, 0]), run_time=1.2)
        self.play(cabeca.animate.move_to([2.2, 1.85, 0]), run_time=1.2)
        # componente encolhendo sob a fita, geração após geração
        tamanhos = [1.15, 0.75, 0.48, 0.3]
        pecas = VGroup(*[Square(side_length=t, color=TEAL_H, stroke_width=3,
                                fill_color=TEAL_H, fill_opacity=0.45).move_to([-3.3 + i * 2.2, -1.55, 0])
                         for i, t in enumerate(tamanhos)])
        setas_enc = VGroup(*[Arrow([-2.55 + i * 2.2, -1.55, 0], [-1.85 + i * 2.2, -1.55, 0],
                                   buff=0.05, color=DOURO, stroke_width=5) for i in range(3)])
        self.play(cascata(pecas, run_time=1.2), cascata(setas_enc, run_time=1.0), run_time=1.2)
        self.wait(0.4)
        # --- computação vira ambiente + gancho da ARPANET ---
        self.play(FadeOut(VGroup(fita, simbolos, cabeca, pecas, setas_enc)), run_time=0.8)
        lab = trocar_texto(self, lab, "ambiente", fs=36, cor=DOURO)
        nos = VGroup()
        pos = [(-4.8, 1.3), (-2.4, 2.0), (0.2, 1.25), (2.7, 2.0), (5.0, 1.2),
               (-3.6, -0.9), (-0.9, -1.6), (1.8, -0.85), (4.4, -1.5), (0.3, -0.1)]
        for x, y in pos:
            nos.add(VGroup(Square(side_length=0.5, color=TEAL_H, stroke_width=3,
                                  fill_color=TEAL_H, fill_opacity=0.4).move_to([x, y, 0]),
                           Dot([x, y, 0], color=DOURO, radius=0.09)))
        ligacoes = VGroup()
        for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (1, 9), (2, 9), (3, 7),
                     (4, 8), (5, 6), (6, 9), (9, 7), (7, 8), (5, 9)]:
            ligacoes.add(Line(pos[a] + (0,), pos[b] + (0,), color=SEPIA, stroke_width=3))
        self.play(cascata(nos, run_time=1.3), cascata(ligacoes, run_time=1.3), run_time=1.3)
        pulsos = fluxo([pos[0] + (0,)], DOURO, n=4, raio=0.1)
        self.play(LaggedStart(*[p.animate.move_to(pos[9] + (0,)) for p in pulsos],
                              lag_ratio=0.15, run_time=1.2), run_time=1.2)
        lab = trocar_texto(self, lab, "ARPANET", fs=38, cor=DOURO)
        pulsos2 = fluxo([pos[9] + (0,)], DOURO, n=4, raio=0.1)
        self.play(FadeOut(pulsos),
                  LaggedStart(*[p.animate.move_to(pos[4] + (0,)) for p in pulsos2],
                              lag_ratio=0.15, run_time=1.2), run_time=1.2)
        self.wait(0.8)

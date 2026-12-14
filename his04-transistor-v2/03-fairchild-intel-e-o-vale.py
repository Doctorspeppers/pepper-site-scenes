"""Fairchild, Intel e o Vale — frente História (Quem construiu isto), sépia/dourado.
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

# Centros nomeados do trecho Fairchild, derivados das âncoras:
# Shockley e Fairchild lado a lado na faixa superior, círculo das
# empresas centrado abaixo, tangente à base das caixas, sem cortá-las.
CENTRO_SHOCKLEY = MEIO_ESQ + UP * 1.55
CENTRO_FAIRCHILD = MEIO_DIR + UP * 1.55
CENTRO_CIRCULO = CENTRO + DOWN * 1.25
RAIO_CIRCULO = 1.95
RAIO_EMPRESAS = 1.42


def posicoes_oito(centro):
    """Os oito pesquisadores: grade 4x2 calculada a partir do centro
    da caixa (nome na metade superior, pontos na inferior)."""
    return [centro + RIGHT * (-1.05 + (i % 4) * 0.7)
            + DOWN * (0.28 if i < 4 else 0.68) for i in range(8)]


def posicao_no_circulo(angulo_graus, raio=RAIO_EMPRESAS):
    """Empresa no círculo: centro nomeado + raio*(cos, sin)."""
    a = np.deg2rad(angulo_graus)
    return CENTRO_CIRCULO + raio * np.array([np.cos(a), np.sin(a), 0.0])


class FairchildIntel(Scene):
    def construct(self):
        abertura(self, "Fairchild, Intel e o Vale", Text("1957", font_size=32, color=GREY_B))
        # --- Shockley em Mountain View, perto de Stanford ---
        stanford = Dot(ESQ + LEFT * 0.7 + UP * 2.35, color=SEPIA, radius=0.16)
        lab_st = rotulo("Stanford", SEPIA, 28).move_to(ESQ + LEFT * 0.7 + UP * 2.95)
        shockley = caixa("Shockley", cor=VERM, fs=34, w=3.4, h=1.7).move_to(CENTRO_SHOCKLEY)
        shockley[1].shift(UP * 0.45)
        lab_mv = rotulo("Mountain View", GREY_B, 26).move_to(CENTRO_SHOCKLEY + LEFT * 0.55 + DOWN * 1.3)
        perto = DashedLine(stanford.get_center() + RIGHT * 0.2 + DOWN * 0.08,
                           CENTRO_SHOCKLEY + LEFT * 1.78 + UP * 0.72,
                           color=SEPIA, stroke_width=3)
        self.play(FadeIn(stanford), FadeIn(lab_st), FadeIn(shockley),
                  FadeIn(lab_mv), Create(perto), run_time=1.5)
        # oito pesquisadores dentro da Shockley, em grade calculada
        oito = VGroup(*[Dot(p, color=WHITE, radius=0.13)
                        for p in posicoes_oito(CENTRO_SHOCKLEY)])
        self.play(cascata(oito, run_time=1.2), run_time=1.2)
        self.wait(0.8)
        # --- 1957: os oito saem e fundam a Fairchild ---
        fairchild = caixa("Fairchild", cor=DOURO, fs=34, w=3.4, h=1.7).move_to(CENTRO_FAIRCHILD)
        fairchild[1].shift(UP * 0.45)
        lab_1957 = rotulo("1957", DOURO, 32).move_to(CENTRO + UP * LINHA_TITULO)
        seta_saida = Arrow(CENTRO_SHOCKLEY + RIGHT * 1.85,
                           CENTRO_FAIRCHILD + LEFT * 1.85,
                           buff=0.05, color=DOURO, stroke_width=6)
        self.play(FadeIn(lab_1957), Create(seta_saida), FadeIn(fairchild), run_time=1.2)
        destinos = posicoes_oito(CENTRO_FAIRCHILD)
        self.play(LaggedStart(*[o.animate.move_to(d) for o, d in zip(oito, destinos)],
                              lag_ratio=0.08, run_time=1.8), run_time=1.8)
        lab_oito = rotulo("os oito", DOURO, 28).move_to(CENTRO_FAIRCHILD + UP * 1.3)
        self.play(FadeIn(lab_oito), destaque(fairchild, cor=DOURO), run_time=1.1)
        # --- da Fairchild nascem Intel e dezenas, num raio curto:
        # círculo de centro nomeado, empresas em ângulos uniformes ---
        intel = caixa("Intel · 1968", cor=TEAL_H, fs=28).move_to(DIR + RIGHT * 0.1 + DOWN * 0.7)
        seta_intel = Arrow(CENTRO_FAIRCHILD + RIGHT * 1.1 + DOWN * 0.95,
                           intel.get_center() + UP * 0.62,
                           buff=0.05, color=TEAL_H, stroke_width=6)
        raio = Circle(radius=RAIO_CIRCULO, color=SEPIA, stroke_width=3).move_to(CENTRO_CIRCULO)
        raio.set_stroke(opacity=0.55)
        hub = Dot(CENTRO_CIRCULO, color=DOURO, radius=0.14)
        # seta da Fairchild para dentro do círculo, pelo lado direito,
        # sem cruzar nenhuma empresa do anel
        seta_hub = Arrow(CENTRO_FAIRCHILD + RIGHT * 0.6 + DOWN * 0.93,
                         CENTRO_CIRCULO + RIGHT * 2.05 + UP * 0.1,
                         buff=0.05, color=DOURO, stroke_width=5)
        self.play(Create(raio), Create(seta_hub), FadeIn(hub),
                  Create(seta_intel), FadeIn(intel), run_time=1.4)
        angulos = [22.5 + 45 * i for i in range(8)]
        posicoes = [posicao_no_circulo(a) for a in angulos]
        filhas = VGroup()
        for i, p in enumerate(posicoes):
            cor = TEAL_H if i == 0 else DOURO
            filhas.add(RoundedRectangle(corner_radius=0.1, width=0.85, height=0.5,
                                        color=cor, stroke_width=3,
                                        fill_color=cor, fill_opacity=0.3).move_to(p))
        setas_filhas = VGroup(*[Arrow(CENTRO_CIRCULO, p, buff=0.42,
                                      color=SEPIA, stroke_width=3) for p in posicoes])
        self.play(cascata(setas_filhas, run_time=1.4), cascata(filhas, run_time=1.8), run_time=1.8)
        migrantes = fluxo([CENTRO_CIRCULO], WHITE, n=5)
        self.play(LaggedStart(*[m.animate.move_to(p) for m, p in zip(migrantes, posicoes[::2])],
                              lag_ratio=0.12, run_time=1.8), run_time=1.8)
        self.play(FadeOut(migrantes), run_time=0.5)
        self.wait(0.7)
        # --- vale de ameixas vira Vale do Silício (faixa esquerda) ---
        ameixas = VGroup(*[Dot(ESQ + RIGHT * (-1.1 + i * 0.55)
                               + DOWN * (2.55 - (0.28 if i % 2 else 0)),
                               color=ManimColor('#9B5DE5'), radius=0.17) for i in range(5)])
        lab_vale = rotulo("Vale do Silício", DOURO, 34).move_to(ESQ + DOWN * 1.55)
        self.play(cascata(ameixas, run_time=1.1), FadeIn(lab_vale), run_time=1.1)
        chips = VGroup(*[Square(side_length=0.34, color=TEAL_H, stroke_width=3,
                                fill_color=TEAL_H, fill_opacity=0.5).move_to(a.get_center())
                         for a in ameixas])
        self.play(LaggedStart(*[Transform(a, c) for a, c in zip(ameixas, chips)],
                              lag_ratio=0.15, run_time=1.6), run_time=1.6)
        # --- cultura: sair para fundar se repete, geração após geração ---
        pos_netas = [DIR + RIGHT * 0.95 + UP * 0.55,
                     DIR + RIGHT * 0.95 + DOWN * 2.55,
                     ESQ + LEFT * 0.95 + DOWN * 0.55,
                     MEIO_ESQ + LEFT * 0.55 + DOWN * 2.9]
        netas = VGroup()
        for p in pos_netas:
            netas.add(RoundedRectangle(corner_radius=0.1, width=0.75, height=0.45,
                                       color=TEAL_H, stroke_width=3,
                                       fill_color=TEAL_H, fill_opacity=0.3).move_to(p))
        origens_netas = [intel.get_center(), posicoes[7], posicoes[3], posicoes[5]]
        setas_netas = VGroup(*[Arrow(o, p, buff=0.5, color=TEAL_H, stroke_width=3)
                               for o, p in zip(origens_netas, pos_netas)])
        self.play(cascata(setas_netas, run_time=1.3), cascata(netas, run_time=1.5), run_time=1.5)
        ciclo = CurvedArrow(pos_netas[0] + UP * 0.45,
                            CENTRO_FAIRCHILD + RIGHT * 2.0 + UP * 0.75,
                            color=DOURO, stroke_width=5)
        self.play(Create(ciclo), run_time=1.2)
        self.play(destaque(intel, cor=DOURO), run_time=1.1)
        pulsos = fluxo([intel.get_center()], DOURO, n=4)
        self.play(LaggedStart(*[q.animate.move_to(pos_netas[0]) for q in pulsos],
                              lag_ratio=0.15, run_time=1.4), run_time=1.4)
        self.wait(1.6)

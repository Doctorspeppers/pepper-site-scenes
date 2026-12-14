"""Bardeen, Brattain e Shockley — frente História (Quem construiu isto), sépia/dourado.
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



import base64 as _b64
_FOTO_B64 = (
    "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"
)

def foto_mobject(altura=5.0):
    """Foto livre/domínio público embutida (o render remoto só recebe o
    sceneCode, sem arquivo local): decodifica e devolve ImageMobject."""
    caminho = "/tmp/foto-his04-transistor.jpg"
    with open(caminho, "wb") as f:
        f.write(_b64.b64decode(_FOTO_B64))
    img = ImageMobject(caminho)
    img.scale(altura / img.height)
    if img.width > 6.1:
        img.scale(6.1 / img.width)
    return img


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

class BardeenShockley(Scene):
    def construct(self):
        abertura(self, "Bardeen, Brattain e Shockley", Text("Bell Labs · 1947", font_size=32, color=GREY_B))
        img = foto_mobject(altura=3.25).move_to(ESQ + RIGHT * 0.55 + UP * 1.15)
        moldura = SurroundingRectangle(img, buff=0.12, color=DOURO, stroke_width=3)
        cred = Text("Bardeen, Shockley e Brattain, 1948 · AT&T, domínio público", font_size=25, color=GREY_B)
        if cred.width > 3.9:
            cred.scale_to_fit_width(3.9)
        cred.move_to(ESQ + RIGHT * 0.55 + DOWN * 0.85)
        lab_bell = rotulo("Bell Labs · 1947", DOURO, 30).move_to(ESQ + RIGHT * 0.55 + DOWN * 1.65)
        self.play(FadeIn(img), Create(moldura), FadeIn(cred), FadeIn(lab_bell), run_time=1.4)
        self.wait(1.2)
        # --- contato pontual: dois contatos de ouro sobre o germânio ---
        cristal = Rectangle(width=4.6, height=1.5, color=TEAL_H, stroke_width=4,
                            fill_color=TEAL_H, fill_opacity=0.28).move_to([2.5, -1.15, 0])
        lab_ge = rotulo("germânio", TEAL_H, 30).move_to([2.5, -2.35, 0])
        contato_e = VGroup(Line([0.9, 1.9, 0], [1.7, -0.4, 0], color=DOURO, stroke_width=7),
                           Dot([1.7, -0.4, 0], color=DOURO, radius=0.13))
        contato_c = VGroup(Line([4.1, 1.9, 0], [3.3, -0.4, 0], color=DOURO, stroke_width=7),
                           Dot([3.3, -0.4, 0], color=DOURO, radius=0.13))
        lab_ouro = rotulo("ouro", DOURO, 30).move_to(MEIO_DIR + UP * 2.15)
        self.play(FadeIn(cristal), FadeIn(lab_ge), run_time=1.0)
        self.play(contato_e.animate.shift(DOWN * 0.0), FadeIn(contato_e, shift=DOWN * 0.7),
                  FadeIn(contato_c, shift=DOWN * 0.7), FadeIn(lab_ouro), run_time=1.4)
        # sinal fraco entra, sinal forte sai: amplificação acontecendo
        fraca = onda(-1.9, 0.55, 1.7, 0.16, SEPIA)
        forte = onda(4.35, 0.55, 1.55, 0.16, DOURO)
        lab_fraco = rotulo("fraco", SEPIA, 28).move_to([-1.05, 1.25, 0])
        lab_forte = rotulo("forte", DOURO, 28).move_to([5.12, 1.8, 0])
        self.play(Create(fraca), FadeIn(lab_fraco), Create(forte), FadeIn(lab_forte), run_time=1.2)
        forte_grande = onda(4.35, 0.55, 1.55, 0.85, DOURO)
        pontos = fluxo([[1.7, -0.4, 0]], DOURO, n=6)
        self.play(LaggedStart(*[p.animate.move_to([3.3, -0.4, 0]) for p in pontos],
                              lag_ratio=0.12, run_time=1.5),
                  Transform(forte, forte_grande), run_time=1.5)
        # fraco desliga -> forte some; fraco volta -> forte volta
        self.play(FadeOut(fraca), FadeOut(lab_fraco),
                  forte.animate.set_stroke(opacity=0.15), FadeOut(pontos), run_time=1.0)
        fraca2 = onda(-1.9, 0.55, 1.7, 0.16, SEPIA)
        pontos2 = fluxo([[1.7, -0.4, 0]], DOURO, n=6)
        self.play(Create(fraca2), FadeIn(lab_fraco), run_time=0.9)
        self.play(LaggedStart(*[p.animate.move_to([3.3, -0.4, 0]) for p in pontos2],
                              lag_ratio=0.12, run_time=1.5),
                  forte.animate.set_stroke(opacity=1.0), run_time=1.5)
        lab_tr = rotulo("transistor", TEAL_H, 36).move_to(MEIO_DIR + UP * LINHA_TITULO)
        self.play(FadeIn(lab_tr, shift=UP * 0.15), destaque(cristal, cor=DOURO), run_time=1.2)
        self.wait(0.7)
        # --- Shockley: transistor de junção, camadas e a base comanda ---
        self.play(FadeOut(VGroup(cristal, lab_ge, contato_e, contato_c, lab_ouro,
                                 fraca2, forte, lab_fraco, lab_forte, pontos2)), run_time=0.8)
        lab_tr = trocar_texto(self, lab_tr, "junção · 1948", fs=34, cor=TEAL_H)
        camadas = VGroup()
        nomes = [("coletor", DOURO, 1.55), ("base", VERM, 0.55), ("emissor", TEAL_H, -0.75)]
        for nome, cor, y in nomes:
            h = 0.55 if nome == "base" else 1.15
            camadas.add(Rectangle(width=3.4, height=h, color=cor, stroke_width=4,
                                  fill_color=cor, fill_opacity=0.35).move_to([2.3, y, 0]))
        rotulos_cam = VGroup(*[rotulo(n, c, 28).move_to([4.95, y, 0]) for n, c, y in nomes])
        self.play(cascata(camadas, shift=DOWN * 0.2), cascata(rotulos_cam), run_time=1.8)
        # corrente pequena na base abre a passagem coletor -> emissor
        seta_base = Arrow([-1.35, 0.55, 0], [0.45, 0.55, 0], buff=0.3, color=VERM, stroke_width=6)
        lab_base = rotulo("sinal\npequeno", VERM, 25).move_to([-0.85, 1.45, 0])
        grandes = fluxo([[1.3, 1.55, 0]], DOURO, n=8, raio=0.1)
        self.play(Create(seta_base), FadeIn(lab_base), run_time=1.0)
        self.play(LaggedStart(*[p.animate.move_to([1.3 + (i % 3) * 0.9, -0.75, 0])
                                for i, p in enumerate(grandes)], lag_ratio=0.1, run_time=1.8),
                  run_time=1.8)
        # base desliga: a corrente grande para
        self.play(FadeOut(seta_base), FadeOut(lab_base), FadeOut(grandes), run_time=0.9)
        self.wait(0.8)
        # base volta: corrente grande volta, maior
        seta_base2 = Arrow([-1.35, 0.55, 0], [0.45, 0.55, 0], buff=0.3, color=VERM, stroke_width=6)
        grandes2 = fluxo([[1.3, 1.55, 0]], DOURO, n=10, raio=0.11)
        self.play(Create(seta_base2), FadeIn(lab_base), run_time=0.9)
        self.play(LaggedStart(*[p.animate.move_to([1.1 + (i % 4) * 0.8, -0.75, 0])
                                for i, p in enumerate(grandes2)], lag_ratio=0.09, run_time=1.8),
                  run_time=1.8)
        lab_nobel = rotulo("Nobel · 1956", DOURO, 34).move_to([2.3, -2.5, 0])
        tres = VGroup(*[Dot(ESQ + RIGHT * (-0.2 + i * 0.75) + DOWN * 2.5, color=DOURO, radius=0.14) for i in range(3)])
        self.play(FadeIn(lab_nobel), cascata(tres), run_time=1.2)
        self.wait(1.6)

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



# --- Adaptações para ThreeDScene (achado desta demo) ---
# trocar_texto() cria o texto novo dentro do play: numa ThreeDScene ele
# nasceria no plano 3D, inclinado com a câmera. A versão fixa registra o
# texto novo na camada fixa ANTES de animar. destaque() funciona com o
# mesmo truque: registrar a moldura (animations[0].mobject) como fixa.

def abertura_fixa(scene, titulo, subtitulo=None):
    """abertura() na camada fixa: título entra, segura e sai por completo
    antes do conteúdo 3D (padrão do GUIA para ThreeDScene)."""
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.add_fixed_in_frame_mobjects(grupo)
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)
    scene.remove_fixed_in_frame_mobjects(grupo)


def trocar_texto_fixo(scene, antigo, novo_texto, fs=30, cor=GREY_B):
    """trocar_texto() para a camada fixa da ThreeDScene: mesmo contrato
    (FadeOut+FadeIn, devolve a referência nova), sem inclinar o texto."""
    novo = Text(novo_texto, font_size=fs, color=cor)
    if novo.width > 12.4:
        novo.scale_to_fit_width(12.4)
    novo.move_to(antigo.get_center())
    scene.add_fixed_in_frame_mobjects(novo)
    scene.play(AnimationGroup(FadeOut(antigo, shift=UP * 0.15),
                              FadeIn(novo, shift=UP * 0.15),
                              lag_ratio=0.35),
               run_time=0.6)
    scene.remove_fixed_in_frame_mobjects(antigo)
    return novo


def destaque_fixo(scene, obj):
    """destaque() sobre elemento da camada fixa: registra a moldura como
    fixa antes de tocar a animação."""
    anim = destaque(obj)
    moldura = anim.animations[0].mobject
    scene.add_fixed_in_frame_mobjects(moldura)
    scene.play(anim)
    scene.remove_fixed_in_frame_mobjects(moldura)


class DemoHelpers3D(ThreeDScene):
    """Demo dos helpers P0 em 3D: valor_cor e cascata no espaço 3D;
    coluna, destaque, seta_entre e trocar_texto na camada fixa."""
    def construct(self):
        abertura_fixa(self, "Helpers P0 em 3D",
                      Text("o que funciona no espaço e o que vive na camada fixa",
                           font_size=32, color=GREY_B))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-35 * DEGREES,
                                    zoom=0.95)

        # Nuvem de pontos 3D: valor_cor pinta pelo valor (aqui, a posição x).
        rng = np.random.default_rng(7)
        pontos = VGroup()
        for centro in [np.array([-1.7, 0.0, 0.0]), np.array([1.7, 0.0, 0.0])]:
            for _ in range(35):
                p = centro + rng.normal(0, 0.55, 3)
                v = float(np.clip(p[0] / 2.6, -1.0, 1.0))
                pontos.add(Dot3D(p, radius=0.075, color=valor_cor(v)))
        eixos = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1],
                           z_range=[-2, 2, 1], x_length=6.4, y_length=6.4,
                           depth=4.2)
        eixos.set_stroke(opacity=0.35)
        leg = Text("valor_cor: cada ponto pintado pelo seu valor",
                   font_size=30, color=GREY_B).move_to(DOWN * 3.25)
        self.add_fixed_in_frame_mobjects(leg)
        self.play(Create(eixos), run_time=1.0)
        self.play(cascata(pontos, run_time=2.2), FadeIn(leg))
        self.wait(0.5)

        # Câmera orbita; a legenda fixa não inclina.
        leg = trocar_texto_fixo(
            self, leg, "cascata entra em onda; a câmera orbita e a legenda fica")
        self.begin_ambient_camera_rotation(rate=0.12)
        self.wait(3.0)
        self.stop_ambient_camera_rotation()

        # coluna() na camada fixa: legenda de blocos uniformes.
        legenda = coluna([chip("positivo", BLUE, fs=26),
                          chip("negativo", RED, fs=26),
                          chip("perto de zero", GREY_B, fs=26)], buff=0.25)
        legenda.move_to(LEFT * 5.1 + UP * 1.9)
        self.add_fixed_in_frame_mobjects(legenda)
        leg = trocar_texto_fixo(
            self, leg, "coluna: legenda de blocos uniformes na camada fixa")
        self.play(cascata(legenda, shift=LEFT * 0.2, run_time=1.2))
        destaque_fixo(self, legenda[0])

        # seta_entre() também só na camada fixa (é uma seta 2D).
        entrada = chip("entrada", TEAL, fs=26).move_to(RIGHT * 2.9 + UP * 3.0)
        saida = chip("saída", PURPLE, fs=26).move_to(RIGHT * 5.5 + UP * 3.0)
        seta = seta_entre(entrada, saida, rotulo="fluxo")
        self.add_fixed_in_frame_mobjects(entrada, saida, seta)
        leg = trocar_texto_fixo(
            self, leg, "seta_entre e destaque: camada fixa, não o espaço 3D")
        self.play(FadeIn(entrada), FadeIn(saida),
                  Create(seta[0]), FadeIn(seta[1], shift=UP * 0.15),
                  run_time=1.0)
        self.wait(0.6)

        leg = trocar_texto_fixo(
            self, leg, "valor_cor e cascata no espaço; o resto, na camada fixa")
        self.begin_ambient_camera_rotation(rate=0.12)
        self.wait(2.5)
        self.stop_ambient_camera_rotation()
        self.wait(0.8)

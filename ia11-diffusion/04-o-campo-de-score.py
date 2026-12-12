"""Cena da série Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md).
Cabeçalho copiado de scenes/_template.py (helpers P0): o render recebe
só o sceneCode, sem imports locais."""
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



def legenda(texto, cor=GREY_B, fs=30):
    """Faixa própria no rodapé, longe do desenho principal."""
    t = Text(texto, font_size=fs, color=cor)
    if t.width > 12.4:
        t.scale_to_fit_width(12.4)
    return t.to_edge(DOWN, buff=0.35)


def grade_ruido(frac, seed=21):
    """Grade 7x8: desenho (coração) dissolvendo em ruído cinza."""
    rng = np.random.default_rng(seed)
    desenho = ["01100110", "11111111", "11111111", "01111110",
               "00111100", "00011000", "00000000"]
    ruido = rng.uniform(0.08, 0.75, size=(7, 8))
    celulas = VGroup()
    for i, linha in enumerate(desenho):
        for j, c in enumerate(linha):
            base = RED if c == "1" else BLUE_E
            cinza = ruido[i, j]
            cor = interpolate_color(base, ManimColor.from_rgb((cinza,) * 3), frac)
            celulas.add(Square(side_length=0.46, color=cor, fill_color=cor,
                               fill_opacity=1.0, stroke_width=1).move_to(
                                   RIGHT * (j - 3.5) * 0.5 + UP * (1.9 - i * 0.5)))
    return celulas


class OCampoDeScore(Scene):
    def construct(self):
        abertura(self, "O campo de score",
                 Text("Song e Ermon, 2019", font_size=32, color=GREY_B))
        # Variedade dos dados: arco de pontos; setas apontam para ele.
        arco = VGroup(*[Dot(np.array([2.6 * np.cos(a), 0.55 + 1.35 * np.sin(a), 0]),
                            radius=0.075, color=GREEN)
                        for a in np.linspace(0.15 * PI, 0.85 * PI, 17)])
        rot_arco = Text("variedade dos dados", font_size=30, color=GREEN)
        rot_arco.next_to(arco, UP, buff=0.3)
        setas = VGroup()
        for x in np.linspace(-4.6, 4.6, 9):
            for y in (-1.7, -0.55, 0.6):
                alvo = np.array([np.clip(x, -2.4, 2.4), 0.55 + 1.35 * np.sqrt(
                    max(0.0, 1 - (np.clip(x, -2.4, 2.4) / 2.6) ** 2)), 0])
                origem = np.array([x, y, 0])
                d = alvo - origem
                d = d / np.linalg.norm(d) * 0.42
                setas.add(Arrow(origem, origem + d, buff=0, color=BLUE_B,
                                stroke_width=3.5,
                                max_tip_length_to_length_ratio=0.32))
        leg = legenda("score: gradiente do logaritmo da densidade")
        self.play(FadeIn(arco), FadeIn(rot_arco), FadeIn(leg), run_time=1.6)
        self.wait(1.8)
        self.play(cascata(setas, run_time=2.0), run_time=2.0)
        leg = trocar_texto(self, leg, "cada seta aponta para onde a probabilidade aumenta")
        self.wait(2.6)
        ponto = Dot(np.array([-4.4, -1.9, 0]), radius=0.13, color=YELLOW)
        self.play(FadeIn(ponto), run_time=0.8)
        caminho = [np.array([-3.2, -1.15, 0]), np.array([-2.2, -0.25, 0]),
                   np.array([-1.45, 0.75, 0]), np.array([-0.85, 1.55, 0])]
        for destino in caminho:
            self.play(ponto.animate.move_to(destino), run_time=1.15)
        leg = trocar_texto(self, leg, "gerar é seguir as setas, morro acima")
        self.wait(3.6)
        self.play(destaque(ponto, buff=0.3))
        self.wait(4.6)

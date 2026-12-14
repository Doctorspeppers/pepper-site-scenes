"""Tece padrões algébricos — frente História (Quem construiu isto), sépia/dourado.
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

# --- Sistema de âncoras (referências nomeadas, consistentes entre frentes;
# feedback do Pepper 2026-12-14: nada de coordenada solta inconsistente).
# Área útil do diagrama e colunas/linhas de referência: todo elemento se
# posiciona a partir daqui ou relativo a outro elemento. ---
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




DOURO = ManimColor('#E3B341')
SEPIA = ManimColor('#C89B6A')



class TecePadroes(Scene):
    def construct(self):
        abertura(self, "Tece padrões algébricos", Text("1843", font_size=32, color=GREY_B))
        # Fluxo por âncoras: cartões em ESQ, regras em MEIO_ESQ e a saída
        # ocupando a metade direita, tudo na mesma linha de fluxo (CENTRO).
        col_saida = MEIO_DIR + RIGHT * 1.5
        cartao = RoundedRectangle(corner_radius=0.14, width=2.3, height=4.4,
                                  color=TEAL, fill_color=TEAL, fill_opacity=0.12,
                                  stroke_width=3)
        cartao.move_to(ESQ + LEFT * 0.25 + CENTRO)
        furos = VGroup(*[Dot(cartao.get_center() + RIGHT * (0.75 * (i - 1))
                             + UP * (0.85 * (1.5 - j)),
                             radius=0.11, color=TEAL)
                         for i in range(3) for j in range(4)
                         if (i + j) % 2 == 0])
        rot_c = Text("cartões", font_size=34, color=TEAL)
        rot_c.move_to(ESQ + LEFT * 0.25 + UP * (LINHA_TITULO - 0.15))
        regras = caixa("regras", cor=DOURO, w=2.5, h=1.8, fs=36)
        regras.move_to(MEIO_ESQ + RIGHT * 0.75 + CENTRO)
        a1 = seta_entre(cartao, regras, cor=TEAL)
        a2 = Arrow(regras.get_right() + RIGHT * 0.25,
                   col_saida + LEFT * 1.95, buff=0, color=DOURO,
                   stroke_width=4, max_tip_length_to_length_ratio=0.18)
        self.play(FadeIn(cartao), cascata(furos), FadeIn(rot_c), run_time=1.3)
        self.play(Create(a1), FadeIn(regras), Create(a2), run_time=1.0)
        def modo(rotulo, cor, construtor):
            rot = chip(rotulo, cor=cor, fs=32)
            rot.move_to(col_saida + UP * (LINHA_TITULO - 0.15))
            saida = construtor()
            self.play(FadeIn(rot, shift=DOWN * 0.2), destaque(regras, cor=DOURO),
                      run_time=0.9)
            self.play(cascata(saida, shift=UP * 0.15), run_time=1.6)
            self.wait(1.1)
            self.play(FadeOut(rot), FadeOut(saida), run_time=0.6)
        def grade(valores, cor):
            g = VGroup(*[caixa(v, cor=cor, w=1.5, h=1.15, fs=34)
                         for v in valores])
            g.arrange_in_grid(rows=2, cols=2, buff=0.35)
            return g.move_to(col_saida + CENTRO)
        def numeros():
            return grade(("2", "4", "6", "8"), SEPIA)
        def musica():
            pauta = VGroup(*[Line(col_saida + LEFT * 1.85 + UP * (0.42 * (i - 2)),
                                  col_saida + RIGHT * 2.35 + UP * (0.42 * (i - 2)),
                                  color=GREY_B, stroke_width=2)
                             for i in range(5)])
            notas = VGroup(*[Dot(col_saida + RIGHT * (1.05 * i - 1.2)
                                 + UP * (0.42 * i - 0.63),
                                 radius=0.19, color=DOURO) for i in range(4)])
            return VGroup(pauta, notas)
        def imagens():
            cel = VGroup()
            for i in range(5):
                for j in range(5):
                    aceso = (abs(i - 2) + abs(j - 2)) <= 2
                    cel.add(Square(side_length=0.58,
                                   color=TEAL if aceso else GREY_D,
                                   fill_color=TEAL if aceso else GREY_D,
                                   fill_opacity=0.85 if aceso else 0.25,
                                   stroke_width=1).move_to(
                                       col_saida + RIGHT * (0.64 * (i - 2))
                                       + UP * (0.64 * (j - 2))))
            return cel
        def texto():
            return grade(("A", "B", "C", "D"), GREEN)
        modo("números", SEPIA, numeros)
        modo("música", DOURO, musica)
        modo("imagens", TEAL, imagens)
        modo("texto", GREEN, texto)
        # Tear de Jacquard ocupando a área útil: fios de ESQ-0.8 a DIR+0.8,
        # fileiras tecendo o padrão entre LINHA_TITULO e LINHA_BASE.
        self.play(FadeOut(VGroup(cartao, furos, rot_c, regras, a1, a2)), run_time=0.7)
        passo_x = 0.9
        fios = VGroup(*[Line(CENTRO + RIGHT * (passo_x * (i - 6)) + UP * 2.2,
                             CENTRO + RIGHT * (passo_x * (i - 6)) + DOWN * 2.2,
                             color=GREY_B, stroke_width=2) for i in range(13)])
        rot_t = Text("tear de Jacquard", font_size=36, color=SEPIA)
        rot_t.move_to(CENTRO + UP * (LINHA_TITULO - 0.05))
        self.play(FadeIn(rot_t), cascata(fios), run_time=1.4)
        for j in range(6):
            fileira_tear = VGroup()
            for i in range(12):
                flor = (abs(i - 5.5) + abs(j - 2.5)) <= 3.5
                fileira_tear.add(Rectangle(
                    width=0.84, height=0.68,
                    color=DOURO if flor else TEAL,
                    fill_color=DOURO if flor else TEAL,
                    fill_opacity=0.85 if flor else 0.35,
                    stroke_width=1).move_to(
                        CENTRO + RIGHT * (passo_x * (i - 5.5))
                        + UP * (1.85 - 0.74 * j)))
            self.play(cascata(fileira_tear, run_time=0.8), run_time=0.8)
        cit = chip("símbolos e regras", cor=DOURO, fs=32)
        cit.move_to(CENTRO + UP * (LINHA_BASE - 0.28))
        self.play(FadeIn(cit, shift=UP * 0.2), run_time=0.9)
        self.play(destaque(cit, cor=DOURO), run_time=0.9)
        self.wait(1.8)

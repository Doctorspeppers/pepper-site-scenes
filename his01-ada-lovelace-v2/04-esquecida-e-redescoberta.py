"""Esquecida e redescoberta — frente História (Quem construiu isto), sépia/dourado.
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



class EsquecidaAda(Scene):
    def construct(self):
        abertura(self, "Esquecida e redescoberta", Text("1843–1980", font_size=32, color=GREY_B))
        # Linha do tempo por âncoras: documento em ESQ, marcos distribuídos
        # até DIR, rótulos abaixo da linha em LINHA_BASE.
        linha_y = LINHA_BASE + 0.45
        x_doc = ESQ + RIGHT * 0.35
        x_morte = MEIO_ESQ - RIGHT * 0.7
        x_1953 = MEIO_DIR - RIGHT * 0.7
        x_1980 = DIR - RIGHT * 0.7
        x_hoje = DIR + RIGHT * 0.95
        linha = Line(ESQ + LEFT * 1.1 + UP * linha_y,
                     DIR + RIGHT * 1.35 + UP * linha_y,
                     color=SEPIA, stroke_width=4)
        self.play(Create(linha), run_time=1.0)
        # Livro das Notas: aberto em 1843, fecha e dorme, reabre em 1953.
        capa = RoundedRectangle(corner_radius=0.1, width=2.7, height=3.5,
                                color=DOURO, fill_color=DOURO, fill_opacity=0.14,
                                stroke_width=3)
        capa.move_to(x_doc + UP * 0.85)
        linhas_txt = VGroup(*[Line(capa.get_center() + LEFT * 0.95 + UP * (1.05 - 0.52 * i),
                                   capa.get_center() + RIGHT * 0.95 + UP * (1.05 - 0.52 * i),
                                   color=GREY_B, stroke_width=3) for i in range(5)])
        rot_notas = Text("as Notas", font_size=32, color=DOURO)
        rot_notas.next_to(capa, DOWN, buff=0.3)
        ano = Text("1843", font_size=40, color=DOURO)
        ano.move_to(x_doc + UP * (LINHA_TITULO + 0.1))
        marcador = Dot(x_doc + UP * linha_y, color=DOURO, radius=0.15)
        self.play(FadeIn(capa), cascata(linhas_txt), FadeIn(rot_notas),
                  FadeIn(ano), FadeIn(marcador), run_time=1.2)
        self.wait(0.4)
        # 1852: morte; o livro fecha e apaga.
        ponto52 = Dot(x_morte + UP * linha_y, color=GREY_B, radius=0.12)
        rot52 = Text("morte", font_size=32, color=GREY_B)
        rot52.move_to(x_morte + UP * (LINHA_BASE - 0.15))
        ano52 = Text("1852", font_size=40, color=GREY_B).move_to(ano.get_center())
        self.play(marcador.animate.move_to(x_morte + UP * linha_y), FadeIn(ponto52),
                  FadeIn(rot52), run_time=0.9)
        self.play(FadeOut(ano), FadeIn(ano52),
                  capa.animate.set_fill(opacity=0.03).set_stroke(color=GREY_D),
                  linhas_txt.animate.set_opacity(0.15),
                  rot_notas.animate.set_color(GREY_D), run_time=0.9)
        ano = ano52
        # Um século de silêncio: contador de anos acelera, nada acontece.
        contador = Text("1860", font_size=54, color=GREY_B)
        contador.move_to(MEIO_DIR - RIGHT * 1.6 + UP * 1.7)
        self.play(FadeIn(contador), FadeOut(ano), run_time=0.4)
        for valor, x in [("1880", MEIO_ESQ), ("1900", CENTRO),
                         ("1925", MEIO_DIR - RIGHT * 1.0), ("1953", x_1953)]:
            novo = Text(valor, font_size=54, color=GREY_B).move_to(contador.get_center())
            self.play(marcador.animate.move_to(x + UP * linha_y),
                      FadeOut(contador), FadeIn(novo), run_time=0.95)
            contador = novo
        # 1953: republicadas; o livro reacende e a arquitetura aparece.
        ponto53 = Dot(x_1953 + UP * linha_y, color=DOURO, radius=0.12)
        rot53 = Text("1953", font_size=32, color=DOURO)
        rot53.move_to(x_1953 + UP * (LINHA_BASE - 0.15))
        arq = fileira([chip("armazém", cor=SEPIA, fs=30),
                       chip("moinho", cor=DOURO, fs=30),
                       chip("cartões", cor=TEAL, fs=30)], buff=0.3)
        arq.move_to(MEIO_DIR - RIGHT * 1.0 + UP * 0.1)
        self.play(FadeIn(ponto53), FadeIn(rot53),
                  capa.animate.set_fill(opacity=0.22).set_stroke(color=DOURO),
                  linhas_txt.animate.set_opacity(1),
                  rot_notas.animate.set_color(DOURO), run_time=1.3)
        self.play(cascata(arq, shift=UP * 0.2), run_time=1.3)
        self.play(destaque(arq, cor=DOURO), run_time=0.9)
        self.wait(0.8)
        # 1980: linguagem Ada; hoje; ponte para a próxima pergunta.
        ponto80 = Dot(x_1980 + UP * linha_y, color=DOURO, radius=0.12)
        rot80 = Text("1980", font_size=32, color=DOURO)
        rot80.move_to(x_1980 + UP * (LINHA_BASE - 0.15))
        ling = chip("linguagem Ada", cor=GREEN, fs=32)
        ling.move_to(x_1980 + UP * 1.55)
        self.play(marcador.animate.move_to(x_1980 + UP * linha_y), FadeIn(ponto80),
                  FadeIn(rot80), FadeOut(contador), run_time=1.2)
        self.play(FadeIn(ling, shift=UP * 0.2), run_time=0.9)
        self.play(destaque(ling, cor=DOURO), run_time=0.9)
        hoje = Text("hoje", font_size=32, color=DOURO)
        hoje.move_to(x_hoje + UP * (LINHA_BASE - 0.15))
        pergunta = chip("?", cor=DOURO, fs=40)
        pergunta.move_to(x_hoje - RIGHT * 0.2 + UP * (linha_y + 1.2))
        self.play(marcador.animate.move_to(x_hoje + UP * linha_y), FadeIn(hoje),
                  run_time=1.0)
        self.play(FadeIn(pergunta, scale=0.6), run_time=0.8)
        self.play(destaque(pergunta, cor=DOURO), run_time=0.9)
        self.wait(2.0)

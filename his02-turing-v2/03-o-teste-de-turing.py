"""O teste de Turing — frente História (Quem construiu isto), sépia/dourado.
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



# --- Âncoras de layout (referências nomeadas; posicionamento relativo
# a elas e entre elementos, sem coordenada solta inconsistente) ---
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



class TesteTuring(Scene):
    def construct(self):
        abertura(self, "O teste de Turing", Text("1950", font_size=32, color=GREY_B))
        inter = chr(63)
        # A pergunta vaga entra grande, centrada, e é riscada.
        vaga = caixa(f"pensar{inter}", cor=GREY_B, w=4.4, h=1.35, fs=40)
        vaga.move_to(CENTRO + UP * 0.55)
        self.play(FadeIn(vaga, shift=UP * 0.2), run_time=0.9)
        risco1 = Line(vaga.get_corner(UL), vaga.get_corner(DR), color=RED,
                      stroke_width=5)
        risco2 = Line(vaga.get_corner(UR), vaga.get_corner(DL), color=RED,
                      stroke_width=5)
        self.play(Create(risco1), Create(risco2), run_time=0.8)
        self.play(FadeOut(vaga), FadeOut(risco1), FadeOut(risco2), run_time=0.7)
        # O jogo ocupando a largura útil: juiz ancorado em ESQ, painéis
        # de 5,6 de largura com a borda direita em x=6,15 (dentro da
        # área), alturas derivadas de LINHA_TITULO/LINHA_BASE.
        juiz_circulo = Circle(radius=1.05, color=SEPIA, fill_color=SEPIA,
                              fill_opacity=0.2, stroke_width=3)
        juiz_circulo.move_to(ESQ + UP * 0.55)
        juiz_rot = chip("juiz", cor=SEPIA, fs=28)
        juiz_rot.next_to(juiz_circulo, DOWN, buff=0.3)
        juiz = VGroup(juiz_circulo, juiz_rot)
        centros_painel = [UP * 1.55, DOWN * 1.45]
        paineis = VGroup()
        cortinas = VGroup()
        rotulos = VGroup()
        for centro_y, nome, cor in ((centros_painel[0], "humano", TEAL),
                                    (centros_painel[1], "máquina", DOURO)):
            painel = RoundedRectangle(corner_radius=0.18, width=5.6, height=2.55,
                                      color=cor, fill_color=cor, fill_opacity=0.1,
                                      stroke_width=3)
            painel.move_to(RIGHT * 3.35 + centro_y)
            rot = Text(nome, font_size=36, color=cor).move_to(painel.get_center())
            cortina = RoundedRectangle(corner_radius=0.18, width=5.6, height=2.55,
                                       color=GREY_B, fill_color=GREY_D,
                                       fill_opacity=1.0, stroke_width=3)
            cortina.move_to(painel.get_center())
            interro = Text(inter, font_size=60, color=DOURO)
            interro.move_to(cortina.get_center())
            paineis.add(painel); rotulos.add(rot)
            cortinas.add(VGroup(cortina, interro))
        self.play(FadeIn(juiz), cascata(paineis, shift=LEFT * 0.2),
                  FadeIn(rotulos), cascata(cortinas, shift=LEFT * 0.2), run_time=1.5)

        # Bolha de conversa: nasce a 0,15 do juiz e pousa a 0,15 do
        # painel (antes invadia a borda do painel).
        boca_x = juiz_circulo.get_right()[0] + 0.95
        porta_x = paineis[0].get_left()[0] - 0.95

        def bolha(origem, destino, cor):
            b = RoundedRectangle(corner_radius=0.3, width=1.6, height=0.68,
                                 color=cor, fill_color=cor, fill_opacity=0.25,
                                 stroke_width=3)
            pontos = VGroup(*[Dot(radius=0.08, color=WHITE)
                              .move_to([dx, 0, 0]) for dx in (-0.4, 0, 0.4)])
            grupo = VGroup(b, pontos).move_to(origem)
            self.play(FadeIn(grupo, scale=0.7), run_time=0.3)
            self.play(grupo.animate.move_to(destino), run_time=0.7)
            self.play(FadeOut(grupo, scale=0.7), run_time=0.25)

        for cy in (1.55, -1.45):
            bolha([boca_x, cy, 0], [porta_x, cy, 0], SEPIA)
            bolha([porta_x, cy, 0], [boca_x, cy, 0], TEAL if cy > 0 else DOURO)
        # O juiz aponta para o painel de cima; rótulo acima da seta,
        # fora da linha e do painel.
        palpite = Arrow(juiz_circulo.get_right() + RIGHT * 0.25,
                        [paineis[0].get_left()[0] - 0.25, 1.55, 0],
                        buff=0.25, color=DOURO)
        rot_palpite = chip(f"humano{inter}", cor=DOURO, fs=28)
        rot_palpite.move_to(MEIO_ESQ + UP * 2.5)
        self.play(Create(palpite), FadeIn(rot_palpite), run_time=0.9)
        self.wait(0.6)
        # As cortinas abrem com deslocamento curto e fade, sem sair do
        # quadro nem deixar resíduo nas bordas.
        self.play(cortinas[0].animate.shift(UP * 0.35).set_opacity(0),
                  cortinas[1].animate.shift(DOWN * 0.35).set_opacity(0),
                  FadeOut(palpite), FadeOut(rot_palpite), run_time=1.2)
        self.remove(cortinas)
        # Critério ancorado sob o juiz; a seta mira o ponto médio entre
        # os dois painéis, na borda deles.
        criterio = chip("critério", cor=DOURO, fs=30)
        criterio.move_to([MEIO_ESQ[0] - 0.3, LINHA_BASE + 0.05, 0])
        meio_paineis = [(paineis[0].get_center()[1] + paineis[1].get_center()[1]) / 2]
        seta_crit = Arrow(criterio.get_corner(UR),
                          [paineis[0].get_left()[0] - 0.3, meio_paineis[0], 0],
                          buff=0.25, color=DOURO)
        self.play(FadeIn(criterio), Create(seta_crit), run_time=0.9)
        self.play(destaque(paineis, cor=DOURO, buff=0.05), run_time=1.1)
        # Hoje: cortinas voltam e os painéis trocam de lugar ATRÁS delas
        # (o juiz não vê a troca; sem painéis atravessando um ao outro).
        cortinas2 = VGroup()
        for painel in paineis:
            cortina = RoundedRectangle(corner_radius=0.18, width=5.6, height=2.55,
                                       color=GREY_B, fill_color=GREY_D,
                                       fill_opacity=1.0, stroke_width=3)
            cortina.move_to(painel.get_center())
            interro = Text(inter, font_size=60, color=DOURO)
            interro.move_to(cortina.get_center())
            cortinas2.add(VGroup(cortina, interro))
        self.play(FadeOut(criterio), FadeOut(seta_crit),
                  FadeIn(cortinas2), run_time=0.9)
        topo, base = paineis[0].get_center().copy(), paineis[1].get_center().copy()
        paineis[0].move_to(base); rotulos[0].move_to(base)
        paineis[1].move_to(topo); rotulos[1].move_to(topo)
        self.play(destaque(cortinas2, cor=DOURO, buff=0.05), run_time=1.3)
        for cy in (1.55, -1.45, 1.55):
            bolha([boca_x, cy, 0], [porta_x, cy, 0], SEPIA)
            bolha([porta_x, cy, 0], [boca_x, cy, 0], DOURO if cy > 0 else TEAL)
        caixa_fechada = caixa(f"entendimento {inter}", cor=GREY_B, w=3.8,
                              h=0.95, fs=30)
        caixa_fechada.move_to([MEIO_ESQ[0] - 0.3, LINHA_BASE + 0.05, 0])
        self.play(FadeIn(caixa_fechada, shift=UP * 0.15), run_time=0.9)
        self.play(destaque(caixa_fechada, cor=GREY_B, buff=0.12), run_time=1.1)
        for cy in (-1.45, 1.55):
            bolha([boca_x, cy, 0], [porta_x, cy, 0], SEPIA)
            bolha([porta_x, cy, 0], [boca_x, cy, 0], TEAL if cy > 0 else DOURO)
        self.wait(2.4)

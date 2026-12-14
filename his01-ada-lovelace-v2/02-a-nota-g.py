"""A Nota G: o primeiro programa — frente História (Quem construiu isto), sépia/dourado.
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



class NotaG(Scene):
    def construct(self):
        abertura(self, "A Nota G: o primeiro programa", Text("Bernoulli · 1843", font_size=32, color=GREY_B))
        # Grade por âncoras: instruções em ESQ, variáveis em MEIO_ESQ,
        # operação em MEIO_DIR, saída em DIR; guardados em LINHA_BASE.
        col_instr = ESQ + RIGHT * 0.35
        col_var = MEIO_ESQ + RIGHT * 0.95
        col_oper = MEIO_DIR - RIGHT * 0.7
        linha_fluxo = UP * 1.0
        nomes = ["ler", "calcular", "guardar", "repetir"]
        cores = [SEPIA, DOURO, TEAL, GREEN]
        instr = coluna([caixa(n, cor=c, w=2.8, h=0.95, fs=34)
                        for n, c in zip(nomes, cores)], buff=0.35)
        instr.move_to(col_instr + DOWN * 0.35)
        ponteiro = Triangle(color=DOURO, fill_color=DOURO, fill_opacity=1)
        ponteiro.scale(0.16).rotate(-PI / 2)
        ponteiro.next_to(instr[0], LEFT, buff=0.25)
        nota = chip("Nota G", cor=DOURO, fs=30)
        nota.move_to(col_instr + UP * (LINHA_TITULO - 0.08))
        laco = CurvedArrow(instr[3].get_right() + RIGHT * 0.18,
                           instr[0].get_right() + RIGHT * 0.18, angle=0.18,
                           color=GREEN, stroke_width=4)
        rot_e = Text("variáveis", font_size=32, color=GREY_B)
        rot_e.move_to(col_var + UP * LINHA_TITULO)
        rot_s = Text("saída", font_size=32, color=GREY_B)
        rot_s.move_to(DIR + UP * LINHA_TITULO)
        oper = caixa("×  +", cor=DOURO, w=2.3, h=1.5, fs=44)
        oper.move_to(col_oper + linha_fluxo)
        rot_g = Text("guardado", font_size=32, color=TEAL)
        rot_g.move_to(col_oper + UP * (LINHA_BASE + 0.95))
        self.play(FadeIn(nota), cascata(instr, shift=RIGHT * 0.2),
                  FadeIn(ponteiro), run_time=1.6)
        self.play(FadeIn(rot_e), FadeIn(rot_s), FadeIn(oper), FadeIn(rot_g),
                  run_time=0.9)
        guardados = VGroup()
        def passo(i):
            self.play(ponteiro.animate.next_to(instr[i], LEFT, buff=0.25),
                      instr[i][0].animate.set_fill(opacity=0.45), run_time=0.4)
        def apagar(i):
            self.play(instr[i][0].animate.set_fill(opacity=0.16), run_time=0.2)
        # Ciclos: entrada (com reuso do guardado) -> operação -> saída ->
        # guarda B -> laço volta ao ler com o estado já mudado. Os tokens
        # pousam em vagas acima/abaixo da operação, sem cobrir o "× +".
        vaga_cima = oper.get_center() + UP * 1.5
        vaga_baixo = oper.get_center() + DOWN * 1.5
        ciclos = [("1", "−1/2", "1/6", "B₂ = 1/6"),
                  ("1/6", "−1/2", "−1/30", "B₄ = −1/30"),
                  ("−1/30", "−1/2", "1/42", "B₆ = 1/42")]
        for k, (v1, v2, saida, rotulo_b) in enumerate(ciclos):
            passo(0)
            e1 = caixa(v1, cor=SEPIA, w=2.0, h=0.95, fs=32)
            e1.move_to(col_var + linha_fluxo + UP * 0.7)
            e2 = caixa(v2, cor=SEPIA, w=2.0, h=0.95, fs=32)
            e2.move_to(col_var + linha_fluxo + DOWN * 0.7)
            a_e = VGroup(seta_entre(e1, oper, cor=SEPIA),
                         seta_entre(e2, oper, cor=SEPIA))
            self.play(FadeIn(e1, shift=RIGHT * 0.3), FadeIn(e2, shift=RIGHT * 0.3),
                      run_time=0.6)
            self.wait(0.2)
            apagar(0); passo(1)
            self.play(Create(a_e), run_time=0.5)
            def token(v):
                c = Circle(radius=0.38, color=SEPIA, fill_color=SEPIA,
                           fill_opacity=0.35, stroke_width=3)
                t = Text(v, font_size=26, color=WHITE)
                if t.width > 0.64:
                    t.scale_to_fit_width(0.64)
                t.move_to(c.get_center())
                return VGroup(c, t)
            t1 = token(v1).move_to(e1.get_center())
            t2 = token(v2).move_to(e2.get_center())
            self.add(t1, t2)
            self.play(t1.animate.move_to(vaga_cima),
                      t2.animate.move_to(vaga_baixo),
                      FadeOut(a_e), run_time=0.7)
            self.play(destaque(oper, cor=DOURO), run_time=0.7)
            sai = caixa(saida, cor=TEAL, w=2.3, h=1.0, fs=34)
            sai.move_to(DIR + linha_fluxo)
            a_s = seta_entre(oper, sai, cor=TEAL)
            self.play(FadeOut(t1), FadeOut(t2), Create(a_s),
                      FadeIn(sai, scale=0.6), run_time=0.6)
            apagar(1); passo(2)
            destino = chip(rotulo_b, cor=TEAL, fs=30)
            destino.move_to(col_var + RIGHT * (3.0 * k) + UP * LINHA_BASE)
            self.play(sai.animate.move_to(destino.get_center()), run_time=0.8)
            self.play(FadeOut(sai), FadeOut(a_s),
                      FadeOut(e1), FadeOut(e2), run_time=0.25)
            self.play(FadeIn(destino), run_time=0.25)
            guardados.add(destino)
            apagar(2); passo(3)
            if k < len(ciclos) - 1:
                self.play(Create(laco), run_time=0.6)
                self.play(FadeOut(laco), run_time=0.3)
            apagar(3)
            self.wait(0.2)
        # Reuso visível: o último guardado volta como entrada do próximo
        # ciclo por um trilho em L acima da fileira de guardados, subindo
        # pela coluna das variáveis sem cruzar caixas nem rótulos.
        self.play(destaque(guardados, cor=DOURO), run_time=1.0)
        trilho_y = LINHA_BASE + 0.55
        volta = VGroup(
            VMobject().set_points_as_corners([
                guardados[-1].get_top(),
                np.array([guardados[-1].get_center()[0], trilho_y, 0]),
                np.array([col_var[0], trilho_y, 0]),
                col_var + linha_fluxo,
            ]).set_stroke(color=GREEN, width=4),
            Triangle(color=GREEN, fill_color=GREEN, fill_opacity=1)
            .scale(0.14)
            .next_to(col_var + linha_fluxo + UP * 0.18, DOWN, buff=0.02),
        )
        self.play(Create(volta), run_time=1.0)
        prox = caixa("1/42", cor=GREEN, w=2.0, h=0.95, fs=32)
        prox.move_to(col_var + linha_fluxo + UP * 0.7)
        self.play(FadeIn(prox, shift=DOWN * 0.2), FadeOut(volta), run_time=0.8)
        passo(0)
        self.wait(1.0)
        apagar(0)
        self.wait(0.8)

"""Babbage e a máquina analítica — frente História (Quem construiu isto), sépia/dourado.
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




import base64 as _b64
_FOTO_B64 = (
    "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"
    "pVi4zZ2//9k="
)

def foto_mobject(altura=5.0):
    """Foto livre/domínio público embutida (o render remoto só recebe o
    sceneCode, sem arquivo local): decodifica e devolve ImageMobject."""
    caminho = "/tmp/foto-his01-ada-lovelace.jpg"
    with open(caminho, "wb") as f:
        f.write(_b64.b64decode(_FOTO_B64))
    img = ImageMobject(caminho)
    img.scale(altura / img.height)
    return img


DOURO = ManimColor('#E3B341')
SEPIA = ManimColor('#C89B6A')



class BabbageMaquina(Scene):
    def construct(self):
        abertura(self, "Babbage e a máquina analítica", Text("1843", font_size=32, color=GREY_B))
        # Notas 3x o texto: foto em ESQ, barras grandes à direita com
        # rótulo alinhado à borda esquerda das barras.
        img = foto_mobject(altura=5.0).move_to(ESQ + RIGHT * 0.3 + UP * 0.55)
        moldura = SurroundingRectangle(img, buff=0.12, color=DOURO, stroke_width=3)
        cred = VGroup(
            Text("Ada Lovelace, c. 1840", font_size=26, color=GREY_B),
            Text("domínio público", font_size=26, color=GREY_B),
        ).arrange(DOWN, buff=0.12)
        cred.next_to(moldura, DOWN, buff=0.28)
        barra_esq = MEIO_ESQ + RIGHT * 0.15
        rot_t = Text("texto", font_size=34, color=GREY_B)
        rot_t.move_to(barra_esq + RIGHT * (rot_t.width / 2) + UP * 1.85)
        barra_t = Rectangle(width=2.5, height=1.05, color=SEPIA,
                            fill_color=SEPIA, fill_opacity=0.55)
        barra_t.move_to(barra_esq + RIGHT * 1.25 + UP * 0.95)
        rot_n = Text("notas ×3", font_size=34, color=DOURO)
        rot_n.move_to(barra_esq + RIGHT * (rot_n.width / 2) + UP * 0.05)
        barra_n = Rectangle(width=2.5, height=1.05, color=DOURO,
                            fill_color=DOURO, fill_opacity=0.55)
        barra_n.move_to(barra_esq + RIGHT * 1.25 + DOWN * 0.95)
        self.play(FadeIn(img), Create(moldura), FadeIn(cred), run_time=1.2)
        self.play(FadeIn(rot_t), GrowFromEdge(barra_t, LEFT), run_time=0.9)
        self.play(FadeIn(rot_n), GrowFromEdge(barra_n, LEFT), run_time=0.9)
        self.play(barra_n.animate.stretch_to_fit_width(7.5)
                  .move_to(barra_esq + RIGHT * 3.75 + DOWN * 0.95),
                  run_time=1.4)
        self.wait(1.0)
        self.play(FadeOut(img), FadeOut(VGroup(moldura, cred, rot_t, barra_t, rot_n, barra_n)),
                  run_time=0.8)
        # Arquitetura em três colunas âncora: armazém (ESQ) guarda os
        # valores em coluna, moinho (CENTRO) opera, cartões (DIR) comandam.
        linha_rotulo = UP * (LINHA_TITULO - 0.25)
        arm = caixa("armazém", cor=SEPIA, w=3.0, h=0.95, fs=34)
        arm.move_to(ESQ + linha_rotulo)
        celulas = VGroup(*[caixa(v, cor=SEPIA, w=1.6, h=0.95, fs=34)
                           for v in ("3", "4", "?")])
        celulas.arrange(DOWN, buff=0.25).move_to(ESQ + UP * 0.35)
        moinho_fundo = RoundedRectangle(
            corner_radius=0.16, width=3.4, height=3.4, color=DOURO,
            fill_color=DOURO, fill_opacity=0.14, stroke_width=3)
        moinho_fundo.move_to(CENTRO + UP * 0.55)
        moinho_rot = Text("moinho", font_size=36, color=DOURO)
        moinho_rot.move_to(moinho_fundo.get_center() + UP * 1.18)
        moinho = VGroup(moinho_fundo, moinho_rot)
        op = Text("+", font_size=54, color=DOURO)
        op.move_to(moinho_fundo.get_center() + UP * 0.3)
        cartoes = caixa("cartões", cor=TEAL, w=3.0, h=0.95, fs=34)
        cartoes.move_to(DIR + linha_rotulo)
        def cartao(simbolo):
            c = RoundedRectangle(corner_radius=0.12, width=2.6, height=1.9,
                                 color=TEAL, fill_color=TEAL, fill_opacity=0.18,
                                 stroke_width=3)
            c.move_to(DIR + UP * 0.85)
            furos = VGroup(*[Dot(c.get_center() + RIGHT * dx + UP * dy,
                                 radius=0.08, color=TEAL)
                             for dx in (-0.9, -0.3, 0.3, 0.9)
                             for dy in (0.58, -0.58)])
            t = Text(simbolo, font_size=48, color=WHITE)
            t.move_to(c.get_center())
            return VGroup(c, furos, t)
        atual = cartao("+")
        a1 = seta_entre(celulas[1], moinho_fundo, cor=SEPIA)
        a2 = seta_entre(atual, moinho_fundo, cor=TEAL)
        # Trilho de retorno em L: do resultado, abaixo do moinho, até a
        # célula de destino, sem cruzar caixas nem o rótulo do moinho.
        trilho_y = LINHA_BASE + 0.55
        volta = VGroup(
            VMobject().set_points_as_corners([
                CENTRO + LEFT * 0.5 + UP * trilho_y,
                np.array([MEIO_ESQ[0] - 0.85, trilho_y, 0]),
                np.array([MEIO_ESQ[0] - 0.85, celulas[2].get_center()[1], 0]),
                celulas[2].get_right() + RIGHT * 0.28,
            ]).set_stroke(color=DOURO, width=4),
            Triangle(color=DOURO, fill_color=DOURO, fill_opacity=1)
            .scale(0.14).rotate(PI / 2)
            .next_to(celulas[2].get_right() + RIGHT * 0.14, RIGHT, buff=0.02),
        )
        self.play(cascata(VGroup(arm, celulas, moinho, cartoes), shift=UP * 0.2),
                  run_time=1.6)
        self.play(FadeIn(atual, shift=DOWN * 0.3), FadeIn(op), run_time=0.9)
        self.play(Create(a1), Create(a2), run_time=0.9)
        # Executa: 3 e 4 saem do armazém e pousam em vagas dentro do
        # moinho, ao lado do operador, sem cobrir "moinho" nem o símbolo;
        # o resultado nasce abaixo do moinho e volta pelo trilho.
        vaga_esq = moinho_fundo.get_center() + LEFT * 1.05 + DOWN * 0.9
        vaga_dir = moinho_fundo.get_center() + RIGHT * 1.05 + DOWN * 0.9
        def executar(simbolo, resultado):
            def token(v, cor):
                c = Circle(radius=0.4, color=cor, fill_color=cor, fill_opacity=0.35,
                           stroke_width=3)
                t = Text(v, font_size=30, color=WHITE)
                t.move_to(c.get_center())
                return VGroup(c, t)
            t1 = token("3", SEPIA).move_to(celulas[0].get_center())
            t2 = token("4", SEPIA).move_to(celulas[1].get_center())
            self.add(t1, t2)
            self.play(t1.animate.move_to(vaga_esq),
                      t2.animate.move_to(vaga_dir),
                      FadeOut(a1), run_time=1.1)
            self.play(destaque(moinho_fundo, cor=DOURO), run_time=0.9)
            res = token(resultado, DOURO)
            res.move_to(CENTRO + UP * trilho_y)
            self.play(FadeOut(t1), FadeOut(t2), FadeIn(res, scale=0.6), run_time=0.8)
            self.play(Create(volta), run_time=0.7)
            caminho = VMobject().set_points_as_corners([
                res.get_center(),
                np.array([MEIO_ESQ[0] - 0.85, trilho_y, 0]),
                np.array([MEIO_ESQ[0] - 0.85, celulas[2].get_center()[1], 0]),
                celulas[2].get_center(),
            ])
            self.play(MoveAlongPath(res, caminho), run_time=1.0)
            nova = caixa(resultado, cor=DOURO, w=1.6, h=0.95, fs=34)
            nova.move_to(celulas[2].get_center())
            self.play(FadeOut(res), FadeOut(celulas[2]), FadeIn(nova),
                      FadeOut(volta), FadeIn(a1), run_time=0.7)
            celulas.submobjects[2] = nova
            self.wait(0.6)
        executar("+", "7")
        # Trocar o cartão troca o comportamento: mesmos 3 e 4, agora 12.
        novo_cartao = cartao("×")
        novo_op = Text("×", font_size=54, color=DOURO).move_to(op.get_center())
        self.play(FadeOut(atual, shift=RIGHT * 0.6),
                  FadeIn(novo_cartao, shift=LEFT * 0.4), run_time=1.0)
        self.play(FadeOut(op), FadeIn(novo_op), run_time=0.6)
        op = novo_op; atual = novo_cartao
        executar("×", "12")
        # Outro cartão, outro comportamento; o programa é a sequência.
        terceiro = cartao("−")
        op3 = Text("−", font_size=54, color=DOURO).move_to(op.get_center())
        self.play(FadeOut(atual, shift=RIGHT * 0.6),
                  FadeIn(terceiro, shift=LEFT * 0.4), run_time=1.0)
        self.play(FadeOut(op), FadeIn(op3), run_time=0.6)
        op = op3; atual = terceiro
        executar("−", "−1")
        soft = chip("software", cor=DOURO, fs=32)
        soft.move_to(DIR + UP * LINHA_BASE)
        a3 = seta_entre(atual, soft, cor=DOURO)
        self.play(Create(a3), FadeIn(soft, shift=UP * 0.2), run_time=1.0)
        self.play(destaque(soft, cor=DOURO), run_time=0.9)
        self.wait(2.2)

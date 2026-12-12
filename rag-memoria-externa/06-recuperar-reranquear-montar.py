"""Cena refeita na revisao de 2026-12-12 (lote C) com os helpers P0 de
scenes/_template.py: diagramas grandes na area segura, fontes legiveis no
celular, setas com comprimento visivel e rotulos fora das setas."""
from manim import *
import numpy as np

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    """Titulo entra, segura e SAI por completo antes do conteudo."""
    t = Text(titulo, font_size=48)
    if t.width > 12.5:
        t.scale_to_fit_width(12.5)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)


def caixa(texto, cor=BLUE, w=3.4, h=1.3, fs=34, pos=ORIGIN):
    """Caixa com margem interna: cresce com o texto, texto sempre centrado."""
    linhas = [Text(l, font_size=fs, color=WHITE) for l in texto.split("\n")]
    t = VGroup(*linhas).arrange(DOWN, buff=0.12) if len(linhas) > 1 else linhas[0]
    largura = max(w, t.width + 0.7)
    altura = max(h, t.height + 0.36)
    r = RoundedRectangle(corner_radius=0.14, width=largura, height=altura,
                         color=cor, fill_color=cor, fill_opacity=0.16,
                         stroke_width=4)
    t.move_to(r.get_center())
    g = VGroup(r, t)
    g.move_to(pos)
    return g


def chip(texto, cor=BLUE, fs=34, pos=ORIGIN):
    t = Text(texto, font_size=fs, color=WHITE)
    r = RoundedRectangle(corner_radius=0.12, width=max(1.4, t.width + 0.7),
                         height=max(0.85, t.height + 0.36), color=cor,
                         fill_color=cor, fill_opacity=0.18, stroke_width=3)
    t.move_to(r.get_center())
    g = VGroup(r, t)
    g.move_to(pos)
    return g


def valor_cor(v, vmax=1.0):
    """Numero -> cor: positivo azul, negativo vermelho, zero quase branco."""
    t = min(abs(v) / vmax, 1.0) if vmax else 0.0
    base = BLUE if v >= 0 else RED
    return interpolate_color(WHITE, base, 0.25 + 0.75 * t)


def _ponto_na_borda(obj, direcao):
    c = obj.get_center()
    dx, dy = direcao[0], direcao[1]
    ts = []
    if abs(dx) > 1e-6:
        ts.append((obj.width / 2) / abs(dx))
    if abs(dy) > 1e-6:
        ts.append((obj.height / 2) / abs(dy))
    return c + direcao * (min(ts) if ts else 0)


def seta_entre(a, b, rotulo=None, cor=GREY_B, fs=30):
    """Seta da borda de a a borda de b, rotulo fora da linha (acima)."""
    ca, cb = a.get_center(), b.get_center()
    d = cb - ca
    norma = np.linalg.norm(d[:2])
    direcao = d / norma if norma > 1e-6 else RIGHT
    inicio = _ponto_na_borda(a, direcao) + direcao * 0.08
    fim = _ponto_na_borda(b, -direcao) - direcao * 0.08
    seta = Arrow(inicio, fim, buff=0, color=cor, stroke_width=6,
                 max_tip_length_to_length_ratio=0.18)
    grupo = VGroup(seta)
    if rotulo is not None:
        t = Text(rotulo, font_size=fs, color=cor)
        perp = np.array([-direcao[1], direcao[0], 0.0])
        if perp[1] < 0:
            perp = -perp
        meio = (inicio + fim) / 2
        t.move_to(meio + perp * (t.height / 2 + 0.16))
        grupo.add(t)
    return grupo


def _esticar_fundo(item, largura=None, altura=None):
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


def coluna(itens, buff=0.28):
    """Blocos empilhados, todos da mesma largura, com respiro."""
    itens = list(itens)
    largura = max(i.width for i in itens)
    for i in itens:
        if i.width < largura - 1e-6:
            _esticar_fundo(i, largura=largura)
    return VGroup(*itens).arrange(DOWN, buff=buff)


def fileira(itens, buff=0.28):
    """Blocos lado a lado, todos da mesma altura, com respiro."""
    itens = list(itens)
    altura = max(i.height for i in itens)
    for i in itens:
        if i.height < altura - 1e-6:
            _esticar_fundo(i, altura=altura)
    return VGroup(*itens).arrange(RIGHT, buff=buff)


def destaque(obj, cor=YELLOW, buff=0.16):
    """Moldura que entra, pulsa uma vez e sai; nunca cobre o diagrama."""
    moldura = SurroundingRectangle(obj, buff=buff, color=cor,
                                   stroke_width=5, corner_radius=0.12)
    return Succession(
        Create(moldura, run_time=0.35),
        moldura.animate.set_stroke(width=8),
        moldura.animate.set_stroke(width=5),
        FadeOut(moldura, run_time=0.35),
    )


def cascata(grupo, anim=FadeIn, lag=None, run_time=1.4, **kw):
    itens = list(grupo.submobjects) if isinstance(grupo, VGroup) else list(grupo)
    if lag is None:
        lag = min(0.15, 1.0 / max(len(itens), 1))
    return LaggedStart(*[anim(i, **kw) for i in itens],
                       lag_ratio=lag, run_time=run_time)


def trocar_texto(scene, antigo, novo_texto, fs=36, cor=None, run_time=0.6):
    """FadeOut+FadeIn na mesma posicao; devolve a referencia nova."""
    novo = Text(novo_texto, font_size=fs, color=cor or WHITE)
    if novo.width > 12.4:
        novo.scale_to_fit_width(12.4)
    if antigo is None:
        scene.play(FadeIn(novo, shift=UP * 0.15), run_time=run_time)
        return novo
    novo.move_to(antigo.get_center())
    scene.play(AnimationGroup(FadeOut(antigo, shift=UP * 0.15),
                              FadeIn(novo, shift=UP * 0.15), lag_ratio=0.35),
               run_time=run_time)
    return novo


def anotacao(texto, cor=GREY_B, fs=29, pos=ORIGIN):
    """Explicacao curta do papel de um elemento, legivel no celular."""
    linhas = [Text(l, font_size=fs, color=cor) for l in texto.split("\n")]
    t = VGroup(*linhas).arrange(DOWN, buff=0.1) if len(linhas) > 1 else linhas[0]
    t.move_to(pos)
    return t


def rotulo(texto, cor=WHITE, fs=34, pos=ORIGIN):
    t = Text(texto, font_size=fs, color=cor)
    if t.width > 12.6:
        t.scale_to_fit_width(12.6)
    t.move_to(pos)
    return t


def legenda(texto, cor=YELLOW):
    """Faixa propria no rodape, fonte grande."""
    t = Text(texto, font_size=37, color=cor)
    if t.width > 12.6:
        t.scale_to_fit_width(12.6)
    t.to_edge(DOWN, buff=0.3)
    return t


def ponto(pos, cor=BLUE, r=0.11):
    return Dot(np.array(pos, dtype=float), color=cor, radius=r)

class RecuperarReranquearMontar(Scene):
    def construct(self):
        abertura(self, "Recuperar, reranquear, montar",
                 Text("filtro generoso, juiz preciso", font_size=34, color=GREY_B))
        leg = legenda("primeiro, recuperar com folga: 50 candidatos")
        rng = np.random.default_rng(9)
        candidatos = VGroup(*[ponto([-6.15 + rng.random() * 2.5,
                                     -2.0 + rng.random() * 4.3, 0],
                                    valor_cor(rng.random()), 0.085)
                              for _ in range(50)])
        rot50 = rotulo("50 candidatos", cor=GREY_B, fs=38, pos=[-4.9, 2.95, 0])
        nota_cand = anotacao("busca vetorial\ntraz com folga", fs=30,
                             pos=[-4.9, -2.55, 0])
        self.play(FadeIn(rot50), FadeIn(nota_cand),
                  cascata(candidatos, run_time=1.9), FadeIn(leg), run_time=1.9)
        self.wait(1.8)
        funil = VGroup(Line([-3.45, 2.3, 0], [-2.5, 1.05, 0], color=TEAL,
                            stroke_width=7),
                       Line([-3.45, -2.3, 0], [-2.5, -1.05, 0], color=TEAL,
                            stroke_width=7))
        reranker = caixa("reranker\npergunta + trecho", cor=TEAL, w=4.3, h=1.7,
                         fs=36, pos=[0.2, 1.65, 0])
        nota_rer = anotacao("lê de verdade,\nnão só distância", fs=29,
                            pos=[0.2, 2.95, 0])
        self.play(Create(funil), FadeIn(reranker), FadeIn(nota_rer),
                  Create(seta_entre(Dot([-2.5, 0.2, 0]), reranker, cor=TEAL)),
                  run_time=1.7)
        leg = trocar_texto(self, leg, "o reranker reordena com leitura precisa",
                           cor=TEAL)
        self.wait(2.2)
        top5 = coluna([caixa(f"trecho {i + 1} [fonte]", cor=GREEN, w=3.9,
                             h=0.8, fs=32) for i in range(5)], buff=0.26)
        top5.move_to([4.65, -0.2, 0])
        nota_top = anotacao("só os melhores,\ncom a fonte", fs=29, pos=[4.65, 2.95, 0])
        self.play(Create(seta_entre(reranker, top5, cor=GREEN)),
                  cascata(top5, shift=RIGHT * 0.3), FadeIn(nota_top), run_time=1.9)
        leg = trocar_texto(self, leg, "5 trechos com fonte entram no prompt",
                           cor=GREEN)
        self.wait(2.2)
        prompt = caixa("prompt enxuto + pergunta", cor=YELLOW, w=5.2, h=1.25,
                       fs=36, pos=[0.2, -1.95, 0])
        nota_prompt = anotacao("é isso que o modelo lê", fs=29, pos=[0.2, -2.95, 0])
        self.play(Create(seta_entre(top5, prompt, cor=YELLOW)),
                  FadeIn(prompt), FadeIn(nota_prompt), run_time=1.4)
        self.wait(2.6)

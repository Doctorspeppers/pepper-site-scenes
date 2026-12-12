"""Cena da série Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md)."""
from manim import *
import numpy as np

# Guardrail: 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo."""
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)


def legenda(scene, antiga, texto, cor=WHITE):
    """Legenda na faixa inferior; substitui a anterior, nunca empilha."""
    nova = Text(texto, font_size=32, color=cor).to_edge(DOWN, buff=0.35)
    if antiga is None:
        scene.play(FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    else:
        scene.play(FadeOut(antiga, shift=DOWN * 0.2), FadeIn(nova, shift=UP * 0.2), run_time=0.7)
    return nova


def no(p, rotulo="", cor=BLUE, r=0.34):
    c = Circle(radius=r, color=cor, fill_color=cor, fill_opacity=0.28, stroke_width=5)
    c.move_to(p)
    g = VGroup(c)
    if rotulo:
        g.add(Text(rotulo, font_size=30, color=WHITE).move_to(p))
    return g


def aresta(a, b, cor=GREY_B, largura=4):
    return Line(np.array(a, dtype=float), np.array(b, dtype=float), color=cor, stroke_width=largura)


def seta(a, b, cor=YELLOW, largura=6, buff=0.4):
    return Arrow(np.array(a, dtype=float), np.array(b, dtype=float), color=cor,
                 stroke_width=largura, buff=buff, max_tip_length_to_length_ratio=0.18)


def caixa(p, w, h, rotulo, cor=BLUE, fonte=30):
    # margem interna mínima: 0.35 por lado na horizontal, 0.18 na vertical
    texto = Text(rotulo, font_size=fonte, color=WHITE)
    r = RoundedRectangle(width=max(w, texto.width + 0.7),
                         height=max(h, texto.height + 0.36), corner_radius=0.12, color=cor,
                         fill_color=cor, fill_opacity=0.16, stroke_width=4).move_to(p)
    return VGroup(r, texto.move_to(p))


def rotulo(texto, p, cor=WHITE, fonte=32):
    return Text(texto, font_size=fonte, color=cor).move_to(p)


class PlugarVisaoNumLLM(Scene):
    def construct(self):
        abertura(self, "Plugar a visão num LLM", Text("de alinhar para conversar", font_size=32, color=GREY_B))
        w_patch = max(1.15, max(Text(f"p{k+1}", font_size=30).width for k in range(5)) + 0.7)
        patches = VGroup(*[caixa([-5.3 + k * 1.45, 2.15, 0], w_patch, 0.95, f"p{k+1}", BLUE) for k in range(5)])
        w_bloco = max(4.4, Text("projetor", font_size=32).width + 0.7,
                      Text("LLM", font_size=36).width + 0.7)
        proj = caixa([-2.5, 0.95, 0], w_bloco, 1.0, "projetor", TEAL, 32)
        nota = rotulo("encoder de visão\n(congelado)", [2.9, 2.15, 0], GREY_B, 25)
        self.play(LaggedStart(*[FadeIn(p) for p in patches], lag_ratio=0.15), FadeIn(nota), run_time=2.2)
        leg = legenda(self, None, "patches da imagem, como no ViT")
        self.wait(1.8)
        leg = legenda(self, leg, "um projetor traduz visão para a língua do LLM", TEAL)
        self.play(FadeIn(proj), run_time=1.6)
        self.wait(2.0)
        rot_tokens = [f"img{k+1}" for k in range(3)] + ["o que", "é", "isto?"]
        w_tok = max(Text(t, font_size=30).width for t in rot_tokens) + 0.7
        passo_tok = w_tok + 0.28
        xs_tok = [-0.4 + (k - 2.5) * passo_tok for k in range(6)]
        tokens_img = VGroup(*[caixa([xs_tok[k], -0.35, 0], w_tok, 0.9, rot_tokens[k], TEAL, 30) for k in range(3)])
        tokens_txt = VGroup(*[caixa([xs_tok[3 + k], -0.35, 0], w_tok, 0.9, rot_tokens[3 + k], ORANGE, 30)
                              for k in range(3)])
        leg = legenda(self, leg, "tokens de imagem entram na mesma sequência do texto")
        self.play(LaggedStart(*[FadeIn(t) for t in tokens_img], lag_ratio=0.18),
                  LaggedStart(*[FadeIn(t) for t in tokens_txt], lag_ratio=0.18), run_time=2.8)
        self.wait(2.2)
        llm = caixa([3.9, -1.85, 0], w_bloco, 1.0, "LLM", PURPLE, 36)
        seta_l = seta([0.8, -0.95, 0], [2.6, -1.7, 0], PURPLE, buff=0.05)
        self.play(GrowArrow(seta_l), FadeIn(llm), run_time=1.8)
        resposta = rotulo("“um gato laranja”", [-2.6, -1.85, 0], GREEN, 36)
        leg = legenda(self, leg, "e o modelo responde sobre a imagem", GREEN)
        nota2 = rotulo("só o projetor treina (LLaVA)", [0.4, -2.8, 0], GREY_B, 25)
        self.play(FadeIn(resposta, shift=RIGHT*0.3), FadeIn(nota2), run_time=1.8)
        self.wait(3.4)

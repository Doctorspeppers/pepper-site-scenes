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


class ImagemComoFraseViT(Scene):
    def construct(self):
        abertura(self, "A imagem como frase", Text("ViT: patches viram tokens", font_size=32, color=GREY_B))
        # imagem estilizada: céu, sol, montanha
        quadro = Rectangle(width=4.4, height=4.4, color=GREY_B, fill_color="#16324f", fill_opacity=0.9).move_to([-3.2, 0.7, 0])
        sol = Circle(radius=0.55, color=YELLOW, fill_color=YELLOW, fill_opacity=0.9).move_to([-4.3, 1.9, 0])
        mont = Polygon([-5.2, -1.4, 0], [-3.4, 0.6, 0], [-1.2, -1.4, 0], color=GREEN, fill_color=GREEN, fill_opacity=0.55)
        self.play(FadeIn(quadro), FadeIn(sol), FadeIn(mont), run_time=2.0)
        leg = legenda(self, None, "uma imagem de 224×224 pixels")
        self.wait(1.8)
        # grade de patches (4x4 na tela; 14x14 no ViT real)
        grade = VGroup()
        for i in range(1, 4):
            x = -5.4 + i * 1.1
            grade.add(Line([x, -1.5, 0], [x, 2.9, 0], color=WHITE, stroke_width=3))
            y = -1.5 + i * 1.1
            grade.add(Line([-5.4, y, 0], [-1.0, y, 0], color=WHITE, stroke_width=3))
        leg = legenda(self, leg, "cortada em patches: 14×14 = 196 pedaços", YELLOW)
        self.play(LaggedStart(*[Create(g) for g in grade], lag_ratio=0.1), run_time=2.4)
        self.wait(2.2)
        # patches viram vetores enfileirados
        vetores = VGroup()
        w_vet = max(1.35, max(Text(f"p{k+1}", font_size=30).width for k in range(8)) + 0.7)
        for k in range(8):
            vetores.add(caixa([-0.35 + (k % 4) * 1.62, 2.1 - (k // 4) * 1.25, 0], w_vet, 0.95, f"p{k+1}", BLUE))
        retic = rotulo("…", [5.6, 0.85, 0], GREY_B, 40)
        leg = legenda(self, leg, "cada patch é achatado num vetor: um token")
        nota = rotulo("a posição do patch também entra no vetor", [-3.3, -2.3, 0], GREY_B, 25)
        self.play(LaggedStart(*[FadeIn(v) for v in vetores], lag_ratio=0.15), FadeIn(retic), FadeIn(nota), run_time=2.8)
        self.wait(2.0)
        transf = caixa([3.1, -1.55, 0], 4.6, 1.05, "Transformer", TEAL, 34)
        seta2 = seta([3.1, 0.15, 0], [3.1, -0.95, 0], TEAL, buff=0.05)
        leg = legenda(self, leg, "a sequência de patches entra no Transformer", TEAL)
        nota2 = rotulo("saída: 1 vetor para a imagem toda", [3.1, -2.6, 0], GREY_B, 25)
        self.play(GrowArrow(seta2), FadeIn(transf), FadeIn(nota2), run_time=2.0)
        self.wait(3.2)

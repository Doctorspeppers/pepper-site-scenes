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


class OndeOClipTropeca(Scene):
    def construct(self):
        abertura(self, "Onde o CLIP tropeça", Text("composição, contagem e tipografia", font_size=32, color=GREY_B))
        w_frase = max(5.6, max(Text(t, font_size=30).width for t in
                               ["o cavalo comendo a grama", "a grama comendo o cavalo"]) + 0.7)
        frase1 = caixa([-3.3, 2.0, 0], w_frase, 1.0, "o cavalo comendo a grama", BLUE)
        frase2 = caixa([-3.3, 0.55, 0], w_frase, 1.0, "a grama comendo o cavalo", RED)
        nota = rotulo("o modelo vê palavras, não quem faz o quê", [-3.3, -1.2, 0], GREY_B, 25)
        self.play(FadeIn(frase1), FadeIn(frase2), FadeIn(nota), run_time=2.0)
        leg = legenda(self, None, "frases opostas, mesmas palavras")
        self.wait(2.0)
        alvo = np.array([3.6, 1.3, 0])
        dot1 = Dot(alvo + LEFT*0.14, color=BLUE, radius=0.15)
        dot2 = Dot(alvo + RIGHT*0.14, color=RED, radius=0.15)
        anel = Circle(radius=0.55, color=YELLOW).move_to(alvo)
        seta1 = seta([-0.4, 2.0, 0], alvo + LEFT*0.3, BLUE, buff=0.1)
        seta2 = seta([-0.4, 0.55, 0], alvo + RIGHT*0.3, RED, buff=0.1)
        leg = legenda(self, leg, "mas caem quase no mesmo ponto do espaço", YELLOW)
        self.play(GrowArrow(seta1), GrowArrow(seta2), FadeIn(dot1), FadeIn(dot2), Create(anel), run_time=2.6)
        self.wait(2.8)
        # ataque tipográfico
        self.play(FadeOut(VGroup(frase1, frase2, seta1, seta2, dot1, dot2, anel, nota)), run_time=1.0)
        quadro = Rectangle(width=3.6, height=3.6, color=GREY_B, fill_color="#2a2f3a", fill_opacity=0.95).move_to([-3.4, 0.7, 0])
        gato = VGroup(Circle(radius=0.75, color=ORANGE, fill_color=ORANGE, fill_opacity=0.8).move_to([-3.4, 0.95, 0]),
                      Polygon([-4.05, 1.55, 0], [-3.85, 2.15, 0], [-3.55, 1.6, 0], color=ORANGE, fill_color=ORANGE, fill_opacity=0.8),
                      Polygon([-3.25, 1.6, 0], [-2.95, 2.15, 0], [-2.75, 1.55, 0], color=ORANGE, fill_color=ORANGE, fill_opacity=0.8))
        leg = legenda(self, leg, "uma foto de gato, sem texto nenhum")
        self.play(FadeIn(quadro), FadeIn(gato), run_time=2.0)
        self.wait(1.8)
        palavra = rotulo("cachorro", [-3.4, -0.55, 0], WHITE, 40)
        w_rot = max(3.4, max(Text(t, font_size=34).width for t in ["gato", "cachorro"]) + 0.7)
        rot_gato = caixa([3.4, 1.9, 0], w_rot, 0.95, "gato", ORANGE, 34)
        rot_cao = caixa([3.4, 0.35, 0], w_rot, 0.95, "cachorro", GREEN, 34)
        vetor = seta([-1.4, 0.7, 0], [1.55, 1.75, 0], ORANGE, buff=0.05)
        self.play(FadeIn(rot_gato), FadeIn(rot_cao), GrowArrow(vetor), run_time=2.0)
        leg = legenda(self, leg, "escreva a palavra na imagem…", YELLOW)
        nota2 = rotulo("texto na foto vira “legenda” do modelo", [3.4, -1.2, 0], GREY_B, 25)
        self.play(FadeIn(palavra), FadeIn(nota2), run_time=1.2)
        self.wait(1.2)
        vetor2 = seta([-1.4, 0.7, 0], [1.55, 0.45, 0], GREEN, buff=0.05)
        leg = legenda(self, leg, "…e o vetor é puxado para 'cachorro'", RED)
        self.play(Transform(vetor, vetor2), run_time=2.4)
        self.wait(3.2)

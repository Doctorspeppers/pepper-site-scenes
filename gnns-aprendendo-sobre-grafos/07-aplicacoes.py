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


class AplicacoesGNN(Scene):
    def construct(self):
        abertura(self, "Aplicações", Text("o mesmo desenho, três mundos", font_size=32, color=GREY_B))
        pos = [np.array([2.9*np.cos(a), 0.7 + 1.95*np.sin(a), 0]) for a in np.linspace(0.2, 2*np.pi+0.2, 8)[:-1]]
        pos.append(np.array([0, 0.7, 0]))
        lig = [(i, (i+1) % 7) for i in range(7)] + [(7, 0), (7, 2), (7, 4), (1, 4)]
        linhas = VGroup(*[aresta(pos[i], pos[j]) for i, j in lig])
        nos = VGroup(*[no(p, "", BLUE, r=0.4) for p in pos])
        self.play(FadeIn(linhas), LaggedStart(*[FadeIn(n) for n in nos], lag_ratio=0.12), run_time=2.4)
        etapas = [
            (["C", "O", "H", "N", "C", "H", "O", "C"], GREEN, "molécula: átomos e ligações → propriedades",
             "prever solubilidade, toxicidade…"),
            (["conta", "conta", "cart.", "conta", "dev", "conta", "loja", "hub"], RED, "fraude: contas e transações → anéis suspeitos",
             "detectar anel de contas ligadas"),
            (["p1", "p2", "p3", "p4", "p5", "p6", "p7", "p8"], ORANGE, "partículas: forças entre vizinhos → simulação",
             "prever o próximo estado físico"),
        ]
        rotulos = None
        nota = None
        leg = None
        for textos, cor, frase, explicacao in etapas:
            fonte = 30 if max(len(t) for t in textos) <= 2 else 18
            novos = VGroup(*[rotulo(t, p, WHITE, fonte) for t, p in zip(textos, pos)])
            anims = [n[0].animate.set_fill(cor, opacity=0.4).set_stroke(cor) for n in nos]
            nova_nota = rotulo(explicacao, [0, 3.3, 0], GREY_B, 25)
            if rotulos is None:
                anims.append(FadeIn(novos))
                anims.append(FadeIn(nova_nota))
                nota = nova_nota
            else:
                anims += [FadeOut(rotulos), FadeIn(novos), FadeOut(nota), FadeIn(nova_nota)]
                nota = nova_nota
            leg = legenda(self, leg, frase, cor)
            self.play(*anims, run_time=2.4)
            rotulos = novos
            self.wait(2.6)
        leg = legenda(self, leg, "nós, arestas e mensagens: uma arquitetura só", YELLOW)
        self.play(*[Indicate(n, color=YELLOW) for n in nos], run_time=2.4)
        self.wait(3.2)

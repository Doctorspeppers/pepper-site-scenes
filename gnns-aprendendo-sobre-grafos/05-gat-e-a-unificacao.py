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


class GatEUnificacao(Scene):
    def construct(self):
        abertura(self, "GAT e a unificação", Text("atenção sobre vizinhos — e o Transformer", font_size=32, color=GREY_B))
        centro = np.array([-3.0, 0.6, 0])
        viz = [centro + np.array([2.0*np.cos(a), 2.0*np.sin(a), 0]) for a in [0.3, 1.6, 2.9, 4.2, 5.5]]
        linhas = VGroup(*[aresta(v, centro) for v in viz])
        nos_viz = VGroup(*[no(v, "", BLUE, r=0.3) for v in viz])
        no_c = no(centro, "v", YELLOW, r=0.4)
        self.play(FadeIn(linhas), FadeIn(nos_viz), FadeIn(no_c), run_time=2.0)
        leg = legenda(self, None, "GAT: cada vizinho recebe um peso aprendido")
        pesos = [0.55, 0.08, 0.25, 0.04, 0.08]
        setas = VGroup(*[seta(v, centro, GREEN, largura=int(3 + 22*p)) for v, p in zip(viz, pesos)])
        chips = VGroup()
        for v, p in zip(viz, pesos):
            meio = (v + centro) / 2
            d = (meio - centro); d = d / np.linalg.norm(d)
            perp = np.array([-d[1], d[0], 0])
            chips.add(rotulo(f"{int(p*100)}%", meio + perp*0.5, GREEN, 30))
        nota_peso = rotulo("pesos somam 100%: quem importa mais", [-3.0, -2.55, 0], GREY_B, 25)
        self.play(LaggedStart(*[GrowArrow(s) for s in setas], lag_ratio=0.2),
                  LaggedStart(*[FadeIn(c) for c in chips], lag_ratio=0.2), FadeIn(nota_peso), run_time=2.8)
        self.wait(2.6)
        # zoom out: grafo completo à direita = Transformer
        pos = [np.array([3.6 + 1.7*np.cos(a), 0.6 + 1.7*np.sin(a), 0]) for a in np.linspace(0, 2*np.pi, 7)[:-1]]
        completo = VGroup(*[aresta(pos[i], pos[j], TEAL, 3) for i in range(6) for j in range(i+1, 6)])
        nos2 = VGroup(*[no(p, "", TEAL, r=0.28) for p in pos])
        rot = rotulo("grafo completo", [3.6, -1.75, 0], TEAL, 34)
        leg = legenda(self, leg, "Transformer = GNN em que todos falam com todos", TEAL)
        nota_comp = rotulo("sem máscara: atenção total", [3.6, -2.5, 0], GREY_B, 25)
        self.play(FadeIn(completo), FadeIn(nos2), FadeIn(rot), FadeIn(nota_comp), run_time=2.8)
        self.wait(2.4)
        leg = legenda(self, leg, "custo: O(n²) no completo, O(arestas) no grafo esparso", YELLOW)
        self.play(Indicate(completo, color=YELLOW), Indicate(linhas, color=YELLOW), run_time=2.6)
        self.wait(3.2)

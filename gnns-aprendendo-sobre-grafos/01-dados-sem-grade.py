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


class DadosSemGrade(Scene):
    def construct(self):
        abertura(self, "Dados sem grade", Text("moléculas, pessoas e malhas são grafos", font_size=32, color=GREY_B))
        grupos = []
        # molécula: anel hexagonal à esquerda
        centros = [(-4.3, 0.9), (0.0, 0.9), (4.3, 0.9)]
        nomes = ["molécula", "rede social", "malha"]
        cores = [GREEN, BLUE, ORANGE]
        posicoes = []
        anel = [(centros[0][0] + 1.15*np.cos(a), centros[0][1] + 1.15*np.sin(a)) for a in np.linspace(0, 2*np.pi, 7)[:-1]]
        posicoes.append(anel)
        posicoes.append([(centros[1][0]+x, centros[1][1]+y) for x, y in [(-1.1,0.7),(0,1.15),(1.1,0.6),(-0.7,-0.7),(0.8,-0.8),(0,-0.1)]])
        posicoes.append([(centros[2][0]+x, centros[2][1]+y) for x, y in [(-1.1,0.9),(0,0.9),(1.1,0.9),(-1.1,-0.5),(0,-0.5),(1.1,-0.5)]])
        ligacoes = [[(i, (i+1) % 6) for i in range(6)],
                    [(0,5),(1,5),(2,5),(3,5),(4,5),(0,1),(2,4)],
                    [(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5),(0,4),(1,5)]]
        rotulos_num = []
        for gi in range(3):
            linhas = VGroup(*[aresta([*posicoes[gi][i],0], [*posicoes[gi][j],0]) for i, j in ligacoes[gi]])
            nos = VGroup(*[no([*p,0], str(k+1), cores[gi], r=0.3) for k, p in enumerate(posicoes[gi])])
            rot = rotulo(nomes[gi], [centros[gi][0], -1.15, 0], cores[gi], 34)
            grupos.append(VGroup(linhas, nos, rot))
            rotulos_num.append(nos)
            self.play(FadeIn(linhas), LaggedStart(*[FadeIn(n) for n in nos], lag_ratio=0.15), FadeIn(rot), run_time=2.2)
            self.wait(0.6)
        leg = legenda(self, None, "nós e arestas, sem linhas nem colunas fixas")
        notas = VGroup(rotulo("átomos e ligações", [-4.3, -1.85, 0], GREY_B, 25),
                       rotulo("pessoas e amizades", [0, -1.85, 0], GREY_B, 25),
                       rotulo("pontos e vizinhanças", [4.3, -1.85, 0], GREY_B, 25))
        self.play(FadeIn(notas), run_time=1.0)
        self.wait(1.6)
        # renumerar: os números trocam, o desenho não
        perm = [4, 1, 6, 2, 5, 3]
        anims = []
        for gi in range(3):
            for k, n in enumerate(rotulos_num[gi]):
                novo = no(n[0].get_center(), str(perm[k]), cores[gi], r=0.3)
                anims += [FadeOut(n), FadeIn(novo)]
        leg = legenda(self, leg, "renumerar os nós não muda o grafo", YELLOW)
        self.play(*anims, run_time=2.4)
        self.wait(2.4)
        leg = legenda(self, leg, "invariância a permutação: a estrutura é o dado", GREEN)
        self.play(*[Indicate(g[0], color=cores[i], scale_factor=1.04) for i, g in enumerate(grupos)],
                  *[Indicate(g[2], color=cores[i], scale_factor=1.04) for i, g in enumerate(grupos)], run_time=2.6)
        self.wait(4.2)

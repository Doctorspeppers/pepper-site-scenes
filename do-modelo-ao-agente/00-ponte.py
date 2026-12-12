from manim import *
import numpy as np

# Guardrail (ver scenes/GUIA-DE-CENAS.md): 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60

def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo."""
    t = Text(titulo, font_size=44)
    if t.width > 12.5:
        t.scale(12.5 / t.width)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)

def caixa(txt, w=2.8, h=1.05, cor=BLUE, pos=ORIGIN, fs=30):
    _linhas = [Text(_l, font_size=fs, color=WHITE) for _l in txt.split("\n")]
    t = VGroup(*_linhas).arrange(DOWN, buff=0.12) if len(_linhas) > 1 else _linhas[0]
    # Margem interna mínima (feedback do Pepper, 2026-12-11): 0.35 por lado;
    # a caixa cresce com o texto em vez de encolher a fonte.
    largura = max(w, t.width + 0.7)
    altura = max(h, t.height + 0.36)
    r = RoundedRectangle(corner_radius=0.12, width=largura, height=altura,
                         color=cor, fill_color=cor, fill_opacity=0.16,
                         stroke_width=3)
    t.move_to(r.get_center())
    g = VGroup(r, t)
    g.move_to(pos)
    return g

def rotulo(txt, cor=GREY_B, pos=ORIGIN, fs=32):
    t = Text(txt, font_size=fs, color=cor)
    if t.width > 12.6:
        t.scale(12.6 / t.width)
    t.move_to(pos)
    return t

def legenda(txt, cor=YELLOW):
    t = Text(txt, font_size=32, color=cor)
    if t.width > 12.6:
        t.scale(12.6 / t.width)
    t.to_edge(DOWN, buff=0.35)
    return t

def seta(p1, p2, cor=YELLOW):
    return Arrow(np.array(p1, dtype=float), np.array(p2, dtype=float), buff=0.05,
                 color=cor, stroke_width=5, max_tip_length_to_length_ratio=0.16)

def ponto(pos, cor=BLUE, r=0.09):
    return Dot(np.array(pos, dtype=float), color=cor, radius=r)

def barra(x, h, cor=BLUE, base=-1.6, w=0.55):
    r = Rectangle(width=w, height=h, color=cor, fill_color=cor, fill_opacity=0.75, stroke_width=2)
    r.move_to([x, base + h / 2, 0])
    return r




class PonteDasFronteiras(Scene):
    def construct(self):
        abertura(self, "Ponte: das arquiteturas ao agente", Text("recapitulando a Parte 1", font_size=32, color=GREY_B))
        anterior = caixa("Parte 1: arquiteturas\nde aprendizado", w=4.6, h=1.7, cor=BLUE, pos=[-3.4,1.15,0], fs=32)
        aanot = rotulo("do neurônio ao Transformer,\ndos world models às fronteiras", pos=[-3.4,-0.35,0], fs=25)
        self.play(FadeIn(anterior, shift=UP*0.2), FadeIn(aanot), run_time=1.6); self.wait(2.0)
        pergunta = caixa("e quando o modelo age?", w=4.6, h=1.7, cor=YELLOW, pos=[3.4,1.15,0], fs=34)
        panot = rotulo("a saída passa a mudar\no ambiente — e voltar como entrada", pos=[3.4,-0.35,0], fs=25)
        self.play(Create(seta([-0.95,1.15,0],[0.68,1.15,0],YELLOW)), FadeIn(pergunta, shift=UP*0.2), FadeIn(panot), run_time=1.8); self.wait(2.4)
        leg = legenda("como nasce um agente de um modelo de linguagem?", GREEN)
        self.play(FadeIn(leg), run_time=1.0); self.wait(2.6)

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


class FechandoOLoop(Scene):
    def construct(self):
        abertura(self, 'Fechando o loop', Text('observação, ação, ambiente', font_size=32, color=GREY_B))
        leg = legenda("primeiro, só o modelo — como na parte anterior")
        agente = caixa("agente\n(LLM + contexto)", w=3.5, h=1.5, cor=BLUE, pos=[-3.6,0.5,0])
        amb = caixa("ambiente\n(arquivos, APIs)", w=3.5, h=1.5, cor=GREY, pos=[3.6,0.5,0])
        aag = Text("decide a próxima ação\na partir do contexto", font_size=25, color=GREY_B).move_to([-3.6,-0.95,0])
        aamb = Text("o que pode mudar:\narquivos, APIs, pessoas", font_size=25, color=GREY_B).move_to([3.6,1.95,0])
        self.play(FadeIn(agente), FadeIn(amb), FadeIn(aag), FadeIn(aamb), FadeIn(leg), run_time=1.4); self.wait(2.2)
        acao = seta([-2.0,1.15,0],[2.0,1.15,0], GREEN)
        lab_acao = rotulo("ação", cor=GREEN, pos=[0,1.62,0])
        arquivo = caixa("relatorio.md\ncriado", w=2.9, h=1.1, cor=GREEN, pos=[3.6,-1.35,0])
        self.play(Create(acao), FadeIn(lab_acao), Succession(FadeOut(leg), FadeIn(leg := legenda("a ação sai do texto e altera o ambiente", GREEN))), run_time=1.6)
        self.wait(1.6)
        self.play(FadeIn(arquivo, shift=DOWN*0.3), Indicate(amb, color=GREEN), run_time=1.4); self.wait(2.0)
        obs = seta([2.0,-0.15,0],[-2.0,-0.15,0], YELLOW)
        lab_obs = rotulo("observação", cor=YELLOW, pos=[0,-0.62,0])
        self.play(Create(obs), FadeIn(lab_obs), Succession(FadeOut(leg), FadeIn(leg := legenda("a observação volta: o que aconteceu de fato", YELLOW))), run_time=1.6)
        self.wait(2.4)
        ciclo = rotulo("observar  →  decidir  →  agir  →  observar …", cor=TEAL, pos=[0,2.55,0], fs=34)
        self.play(FadeIn(ciclo, shift=DOWN*0.3), run_time=1.2); self.wait(2.2)
        for cor in [GREEN, YELLOW]:
            self.play(Indicate(acao if cor==GREEN else obs, color=cor), run_time=1.1)
        self.play(Succession(FadeOut(leg), FadeIn(leg := legenda("o loop fechado é o que transforma modelo em agente", GREEN))), run_time=1.2)
        self.wait(2.8)

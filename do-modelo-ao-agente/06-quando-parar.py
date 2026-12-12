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


class QuandoParar(Scene):
    def construct(self):
        abertura(self, 'Quando parar', Text('critérios de parada e limites', font_size=32, color=GREY_B))
        leg = legenda("um loop sem critério de parada não termina")
        agente=caixa("agente",w=2.7,h=1.1,cor=BLUE,pos=[-3.4,0.6,0])
        amb=caixa("ambiente",w=2.7,h=1.1,cor=TEAL,pos=[2.2,0.6,0])
        ida=seta([-2.0,1.15,0],[0.8,1.15,0],GREEN); volta=seta([0.8,0.05,0],[-2.0,0.05,0],YELLOW)
        aida = Text("ação", font_size=25, color=GREY_B).move_to([-0.6,1.5,0])
        avolta = Text("observação", font_size=25, color=GREY_B).move_to([-0.6,-0.35,0])
        self.play(FadeIn(agente),FadeIn(amb),Create(ida),Create(volta),FadeIn(aida),FadeIn(avolta),FadeIn(leg),run_time=1.6); self.wait(2.0)
        contador=rotulo("passo 1",cor=GREY_B,pos=[-0.6,2.35,0],fs=34)
        self.play(FadeIn(contador),run_time=0.8)
        for n,rt in [(2,0.9),(4,0.7),(8,0.55),(16,0.45),(32,0.4)]:
            novo=rotulo(f"passo {n}",cor=RED if n>=16 else GREY_B,pos=[-0.6,2.35,0],fs=34)
            self.play(Indicate(ida,color=GREEN),Indicate(volta,color=YELLOW),Succession(FadeOut(contador), FadeIn(contador := novo)),run_time=rt)
            self.wait(0.55)
        teto=caixa("teto: 20 passos\nou orçamento",w=3.3,h=1.1,cor=RED,pos=[4.9,2.35,0])
        portao=Line([4.15,-0.6,0],[4.15,1.8,0],color=RED,stroke_width=7)
        anot = Text("corta o loop", font_size=25, color=GREY_B).move_to([5.55,0.6,0])
        self.play(FadeIn(teto),Create(portao),FadeIn(anot),Succession(FadeOut(leg), FadeIn(leg := legenda("tetos de passos e orçamento cortam o loop",RED))),run_time=1.5); self.wait(2.4)
        selo=caixa("verificação externa\n✓ testes passam",w=3.9,h=1.15,cor=GREEN,pos=[-0.6,-1.55,0])
        aselo = Text("ex.: testes, revisão\nhumana, validador", font_size=25, color=GREY_B).move_to([3.7,-1.55,0])
        self.play(FadeIn(selo,shift=UP*0.3),FadeIn(aselo),Succession(FadeOut(leg), FadeIn(leg := legenda("parar bem é um critério verificável, não um palpite",GREEN))),run_time=1.5); self.wait(2.6)
        self.play(Indicate(selo,color=GREEN),run_time=1.2); self.wait(2.4)

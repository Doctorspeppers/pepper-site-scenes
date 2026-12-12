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


class ParalelismoESeusRiscos(Scene):
    def construct(self):
        abertura(self, 'Paralelismo e seus riscos', Text('independentes juntas, dependências não', font_size=32, color=GREY_B))
        leg = legenda("cinco leituras independentes: um leque só")
        modelo=caixa("modelo",w=2.4,h=1.2,cor=BLUE,pos=[-4.7,0.4,0])
        amod = Text("emite as chamadas\nde uma vez", font_size=25, color=GREY_B).move_to([-4.7,-0.85,0])
        self.play(FadeIn(modelo),FadeIn(amod),FadeIn(leg),run_time=1.2); self.wait(1.8)
        alvos=[]; setas=[]
        for i in range(5):
            y=2.3-i*1.02
            a=caixa(f"ler arq_{i+1}.md",w=2.9,h=0.72,cor=TEAL,pos=[2.3,y,0]); alvos.append(a)
            setas.append(seta([-3.45,0.55,0],[0.8,y,0],TEAL))
        anot = Text("sem dependência entre si: podem rodar juntas", font_size=25, color=GREY_B).move_to([1.6,3.15,0])
        self.play(LaggedStart(*[Create(s) for s in setas],lag_ratio=0.15),
                  LaggedStart(*[FadeIn(a) for a in alvos],lag_ratio=0.15),FadeIn(anot),run_time=1.9); self.wait(2.0)
        ok=rotulo("5 resultados voltam juntos  ✓",cor=GREEN,pos=[2.3,-2.6,0])
        self.play(*[Indicate(a,color=GREEN) for a in alvos],FadeIn(ok),run_time=1.5); self.wait(2.2)
        self.play(FadeOut(VGroup(*alvos)),FadeOut(VGroup(*setas)),FadeOut(ok),FadeOut(anot),
                  Succession(FadeOut(leg), FadeIn(leg := legenda("mas escritas no mesmo arquivo colidem",RED))),run_time=1.3); self.wait(1.6)
        esc1=caixa("escrever relatorio.md",w=4.2,h=0.85,cor=YELLOW,pos=[2.3,1.35,0])
        esc2=caixa("escrever relatorio.md",w=4.2,h=0.85,cor=RED,pos=[2.3,-0.15,0])
        anot2 = Text("mesmo destino:\ncorrida!", font_size=25, color=GREY_B).move_to([5.35,0.6,0])
        colisao=rotulo("✗ quem escreveu por último?",cor=RED,pos=[2.3,-1.35,0])
        self.play(FadeIn(esc1),FadeIn(esc2),FadeIn(anot2),Create(seta([-3.45,0.7,0],[0.15,1.35,0],YELLOW)),
                  Create(seta([-3.45,0.1,0],[0.15,-0.15,0],RED)),run_time=1.5); self.wait(1.8)
        self.play(FadeIn(colisao),Indicate(esc1,color=RED),Indicate(esc2,color=RED),run_time=1.4); self.wait(2.6)

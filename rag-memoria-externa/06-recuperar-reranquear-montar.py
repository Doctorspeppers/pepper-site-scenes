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
    # Margem interna mínima: 0.35 por lado (largura) e 0.18 por lado (altura).
    # Blocos irmãos do mesmo diagrama recebem o mesmo w/h nas chamadas.
    # texto centrado linha a linha dentro da caixa (feedback Pepper)
    t = VGroup(*[Text(l, font_size=fs, color=WHITE) for l in txt.split("\n")]).arrange(DOWN, buff=0.09)
    largura = max(w, t.width + 0.7)
    altura = max(h, t.height + 0.36)
    r = RoundedRectangle(corner_radius=0.12, width=largura, height=altura, color=cor,
                         fill_color=cor, fill_opacity=0.16, stroke_width=3)
    g = VGroup(r, t)
    g.move_to(pos)
    return g

def rotulo(txt, cor=GREY_B, pos=ORIGIN, fs=32):
    t = VGroup(*[Text(l, font_size=fs, color=cor) for l in txt.split("\n")]).arrange(DOWN, buff=0.09)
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
    return Arrow(np.array(p1, dtype=float), np.array(p2, dtype=float), buff=0.1,
                 color=cor, stroke_width=5, max_tip_length_to_length_ratio=0.16)

def ponto(pos, cor=BLUE, r=0.09):
    return Dot(np.array(pos, dtype=float), color=cor, radius=r)

def barra(x, h, cor=BLUE, base=-1.6, w=0.55):
    r = Rectangle(width=w, height=h, color=cor, fill_color=cor, fill_opacity=0.75, stroke_width=2)
    r.move_to([x, base + h / 2, 0])
    return r


class RecuperarReranquearMontar(Scene):
    def construct(self):
        abertura(self, 'Recuperar, reranquear, montar', Text('filtro generoso, juiz preciso', font_size=32, color=GREY_B))
        leg = legenda("primeiro, recuperar com folga: 50 candidatos")
        rng=np.random.default_rng(9)
        candidatos=VGroup(*[ponto([-5.6+rng.random()*2.6,-1.9+rng.random()*4.2,0],GREY_B,0.07) for _ in range(50)])
        rot50=rotulo("50 candidatos",cor=GREY_B,pos=[-4.3,2.75,0])
        nota_cand=rotulo("busca vetorial\ntraz com folga",pos=[-4.3,-2.65,0],fs=25)
        self.play(FadeIn(rot50),FadeIn(nota_cand),LaggedStart(*[FadeIn(p) for p in candidatos],lag_ratio=0.02),FadeIn(leg),run_time=1.9); self.wait(2.0)
        funil=VGroup(Line([-2.7,2.2,0],[-0.5,0.55,0],color=TEAL,stroke_width=5),
                     Line([-2.7,-2.2,0],[-0.5,-0.55,0],color=TEAL,stroke_width=5),
                     Line([-0.5,0.55,0],[-0.5,-0.55,0],color=TEAL,stroke_width=5))
        reranker=caixa("reranker\npergunta + trecho",w=3.9,h=1.15,cor=TEAL,pos=[0.2,1.55,0])
        nota_rer=rotulo("lê de verdade,\nnão só distância",pos=[0.2,2.8,0],fs=25)
        self.play(Create(funil),FadeIn(reranker),FadeIn(nota_rer),Create(seta([-0.45,0.1,0],[0.0,0.9,0],TEAL)),
                  FadeOut(leg),run_time=1.6); leg=legenda("o reranker reordena com leitura precisa",TEAL); self.play(FadeIn(leg),run_time=0.6); self.wait(2.4)
        top5=VGroup(*[caixa(f"trecho {i+1} [fonte]",w=3.5,h=0.62,cor=GREEN,pos=[4.9,1.45-i*0.95,0],fs=26) for i in range(5)])  # respiro >=0.25
        nota_top=rotulo("só os melhores,\ncom a fonte",pos=[4.9,2.6,0],fs=25)
        self.play(LaggedStart(*[FadeIn(c,shift=RIGHT*0.3) for c in top5],lag_ratio=0.2),FadeIn(nota_top),
                  FadeOut(leg),run_time=1.8); leg=legenda("5 trechos com fonte entram no prompt",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.4)
        prompt=caixa("prompt enxuto\n+ pergunta",w=3.9,h=1.15,cor=YELLOW,pos=[0.2,-1.75,0])
        nota_prompt=rotulo("é isso que o\nmodelo lê",pos=[0.2,-2.85,0],fs=25)
        self.play(FadeIn(prompt),FadeIn(nota_prompt),Create(seta([3.05,-2.05,0],[2.25,-1.85,0],YELLOW)),run_time=1.3); self.wait(2.6)

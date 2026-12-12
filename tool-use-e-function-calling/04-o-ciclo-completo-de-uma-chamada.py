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


class OCicloCompletoDeUmaChamada(Scene):
    def construct(self):
        abertura(self, 'O ciclo completo de uma chamada', Text('chamada, validação, execução, retorno', font_size=32, color=GREY_B))
        leg = legenda("uma chamada atravessa quatro estações")
        estacoes=[("modelo\npropõe",BLUE,-4.9),("validação\ndo schema",YELLOW,-1.65),
                  ("execução\nno runtime",TEAL,1.65),("resultado\nno contexto",GREEN,4.9)]
        caixas=[]
        for txt,cor,x in estacoes:
            c=caixa(txt,w=2.8,h=1.25,cor=cor,pos=[x,1.15,0]); caixas.append(c)
        setas=VGroup(*[seta([estacoes[i][2]+1.4,1.15,0],[estacoes[i+1][2]-1.4,1.15,0],GREY_B) for i in range(3)])
        papeis=["emite a chamada","confere tipos","roda de verdade","vira observação"]
        anots=VGroup(*[Text(p, font_size=25, color=GREY_B).move_to([estacoes[i][2],2.25,0]) for i,p in enumerate(papeis)])
        self.play(LaggedStart(*[FadeIn(c) for c in caixas],lag_ratio=0.25),Create(setas),FadeIn(anots),FadeIn(leg),run_time=1.8); self.wait(2.0)
        cartao=caixa('ler_arquivo("dados.csv")',w=4.4,h=0.85,cor=YELLOW,pos=[-4.55,-0.75,0],fs=27)
        self.play(FadeIn(cartao,shift=UP*0.3),run_time=1.1); self.wait(1.6)
        for x,msg in [(-1.65,"tipos conferem? path existe no schema?"),(1.65,"o runtime executa de verdade")]:
            self.play(cartao.animate.move_to([x,-0.75,0]),Succession(FadeOut(leg), FadeIn(leg := legenda(msg,YELLOW if x<0 else TEAL))),run_time=1.5); self.wait(1.9)
        resultado=caixa("42 linhas\nanexadas\nao contexto",w=3.0,h=1.35,cor=GREEN,pos=[4.9,-0.85,0])
        pilha=VGroup(*[caixa(t,w=2.5,h=0.55,cor=c,pos=[-4.9,-1.55,0]) for t,c in [("contexto",GREY)]])
        self.play(FadeOut(cartao),FadeIn(pilha),FadeIn(resultado,shift=UP*0.3),
                  Succession(FadeOut(leg), FadeIn(leg := legenda("o resultado vira observação na próxima volta",GREEN))),run_time=1.5); self.wait(2.4)
        volta=CurvedArrow([4.9,-1.85,0],[-4.9,-1.85,0],angle=-0.35,color=GREEN,stroke_width=5)
        self.play(Create(volta),Indicate(caixas[0],color=BLUE),run_time=1.6); self.wait(2.6)

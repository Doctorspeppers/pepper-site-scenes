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


class ChunkingFatiarParaEncontrar(Scene):
    def construct(self):
        abertura(self, 'Chunking: fatiar para encontrar', Text('precisão versus contexto', font_size=32, color=GREY_B))
        leg = legenda("um documento longo não entra inteiro na busca")
        doc=caixa("documento\n200 páginas",w=2.9,h=2.6,cor=BLUE,pos=[-4.7,0.45,0])
        nota_doc=rotulo("fonte original\ninteira",pos=[-4.7,-1.6,0],fs=25)
        self.play(FadeIn(doc),FadeIn(nota_doc),FadeIn(leg),run_time=1.3); self.wait(2.0)
        chunks=[]
        for i in range(4):
            c=caixa(f"chunk {i+1}",w=2.7,h=0.8,cor=TEAL,pos=[-0.7,2.05-i*1.15,0]); chunks.append(c)  # respiro 0.35 entre chunks
        setas=VGroup(*[seta([-3.2,0.9,0],[-2.0,2.05-i*1.15,0],TEAL) for i in range(4)])
        nota_chunk=rotulo("cada fatia é\nbuscável sozinha",pos=[3.7,0.55,0],fs=25)
        self.play(LaggedStart(*[FadeIn(c,shift=RIGHT*0.3) for c in chunks],lag_ratio=0.2),Create(setas),FadeIn(nota_chunk),run_time=1.8); self.wait(2.0)
        overlap=rotulo("bordas com sobreposição",cor=YELLOW,pos=[3.4,2.05,0],fs=28)
        faixa=Rectangle(width=2.7,height=0.3,color=YELLOW,fill_color=YELLOW,fill_opacity=0.45,stroke_width=0).move_to([-0.7,1.47,0])
        self.play(FadeIn(faixa),FadeIn(overlap),FadeOut(leg),run_time=1.5); leg=legenda("a sobreposição protege ideias na fronteira do corte",YELLOW); self.play(FadeIn(leg),run_time=0.6); self.wait(2.4)
        ruim=caixa("\u201co contrato vence em…\u201d\n| \u201c…março.\u201d",w=4.6,h=1.15,cor=RED,pos=[3.35,-1.85,0])
        rot_ruim=rotulo("corte ruim separa a frase do sujeito",cor=RED,pos=[3.35,-2.8,0],fs=28)
        self.play(FadeIn(ruim),FadeIn(rot_ruim),run_time=1.4); self.wait(2.4)
        self.play(FadeOut(leg),run_time=1.2); leg=legenda("chunk pequeno acha; chunk grande contextualiza",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.6)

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


class ATarefaQueNaoCabe(Scene):
    def construct(self):
        abertura(self, 'A tarefa que não cabe', Text('um contexto só não basta', font_size=32, color=GREY_B))
        leg = legenda("a tarefa inteira tenta entrar numa janela só")
        tarefa=caixa("migrar o sistema inteiro\n(40 arquivos, testes, docs)",w=5.6,h=1.7,cor=RED,pos=[-3.3,0.9,0])
        janela=RoundedRectangle(corner_radius=0.12,width=3.4,height=2.6,color=BLUE,fill_color=BLUE,fill_opacity=0.07,stroke_width=3).move_to([3.9,0.9,0])
        rot_j=rotulo("contexto",cor=BLUE,pos=[3.9,2.6,0])
        nota_tarefa=rotulo("tarefa grande demais\np/ um contexto só",pos=[-3.3,2.45,0],fs=25)
        self.play(FadeIn(tarefa),FadeIn(nota_tarefa),Create(janela),FadeIn(rot_j),FadeIn(leg),run_time=1.5); self.wait(2.0)
        self.play(tarefa.animate.move_to([-0.9,0.9,0]),run_time=1.4); self.wait(1.2)
        self.play(tarefa.animate.move_to([-3.3,0.9,0]),Indicate(janela,color=RED),
                  FadeOut(leg),run_time=1.4); leg=legenda("transborda: não cabe num fio de raciocínio só",RED); self.play(FadeIn(leg),run_time=0.6); self.wait(2.2)
        blocos=VGroup(*[caixa(t,w=2.6,h=1.0,cor=GREEN,pos=[-4.9+i*2.95,-1.55,0])
                        for i,t in enumerate(["mapear","migrar A","migrar B","testar"])])
        nota_blocos=rotulo("cada bloco vira\numa delegação",pos=[-0.5,-2.7,0],fs=25)
        self.play(FadeOut(tarefa),FadeOut(nota_tarefa),LaggedStart(*[FadeIn(b,shift=DOWN*0.3) for b in blocos],lag_ratio=0.25),FadeIn(nota_blocos),
                  FadeOut(leg),run_time=1.8); leg=legenda("partida em blocos, cada parte cabe — e delega",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.6)
        self.play(Indicate(blocos[1],color=GREEN),run_time=1.1); self.wait(2.2)

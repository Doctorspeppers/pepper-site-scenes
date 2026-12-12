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


class OExemploDoRelatorio(Scene):
    def construct(self):
        abertura(self, 'O exemplo do relatório', Text('verificação ancorada em observação', font_size=32, color=GREY_B))
        leg = legenda("tarefa: resumir os arquivos da pasta dados/")
        raiz=caixa("dados/",w=2.4,h=0.85,cor=TEAL,pos=[-4.6,1.9,0])
        pastas=VGroup(caixa("2024/",w=2.4,h=0.85,cor=GREY,pos=[-4.6,0.35,0]),
                      caixa("2025/",w=2.4,h=0.85,cor=GREY,pos=[-1.4,0.35,0]),
                      caixa("rascunhos/",w=2.4,h=0.85,cor=GREY,pos=[2.1,0.35,0]))
        lig=VGroup(seta([-4.6,1.42,0],[-4.6,0.82,0],GREY_B),seta([-4.0,1.6,0],[-1.9,0.82,0],GREY_B),
                   seta([-3.7,1.75,0],[1.4,0.82,0],GREY_B))
        self.play(FadeIn(raiz),FadeIn(pastas),Create(lig),FadeIn(leg),run_time=1.6); self.wait(2.2)
        passo1=rotulo("1. listar dados/  →  3 pastas",cor=GREEN,pos=[-3.45,-1.15,0])
        self.play(Indicate(pastas,color=GREEN),FadeIn(passo1),run_time=1.4); self.wait(2.0)
        vazia=rotulo("2024/ está vazia!",cor=RED,pos=[-4.6,-1.95,0])
        self.play(Indicate(pastas[0],color=RED),FadeIn(vazia),
                  Succession(FadeOut(leg), FadeIn(leg := legenda("a observação contraria o plano — e corrige a rota",RED))),run_time=1.5); self.wait(2.2)
        passo2=rotulo("2. ler 2025/  →  12 arquivos",cor=GREEN,pos=[2.25,-1.15,0])
        trilha=seta([-3.55,0.35,0],[-2.45,0.35,0],YELLOW)
        anot = Text("rascunhos: fora do escopo", font_size=25, color=GREY_B).move_to([2.1,-0.45,0])
        self.play(Create(trilha),Indicate(pastas[1],color=YELLOW),FadeIn(passo2),FadeIn(anot),run_time=1.5); self.wait(2.0)
        rel=caixa("relatorio.md\n12 fontes citadas",w=3.6,h=1.1,cor=GREEN,pos=[4.55,1.9,0])
        arel = Text("reler confirma o que\nfoi gravado", font_size=25, color=GREY_B).move_to([4.95,0.8,0])
        passo3=rotulo("3. escrever e reler o relatório",cor=GREEN,pos=[0.4,-2.15,0])
        self.play(FadeIn(rel,shift=DOWN*0.3),FadeIn(passo3),FadeIn(arel),
                  Succession(FadeOut(leg), FadeIn(leg := legenda("feito = observado no sistema de arquivos",GREEN))),run_time=1.5); self.wait(2.6)
        self.play(Indicate(rel,color=GREEN),run_time=1.2); self.wait(2.2)

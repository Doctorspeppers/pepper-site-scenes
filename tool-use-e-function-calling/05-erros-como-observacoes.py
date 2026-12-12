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


class ErrosComoObservacoes(Scene):
    def construct(self):
        abertura(self, 'Erros como observações', Text('falha informativa permite autocorreção', font_size=32, color=GREY_B))
        leg = legenda("a primeira tentativa erra o caminho")
        modelo=caixa("modelo",w=2.7,h=1.1,cor=BLUE,pos=[-4.3,0.9,0])
        runtime=caixa("runtime",w=2.7,h=1.1,cor=TEAL,pos=[3.9,0.9,0])
        amod = Text("propõe a chamada", font_size=25, color=GREY_B).move_to([-4.3,-0.05,0])
        arun = Text("executa e devolve\nerro ou resultado", font_size=25, color=GREY_B).move_to([4.6,-0.35,0])
        self.play(FadeIn(modelo),FadeIn(runtime),FadeIn(amod),FadeIn(arun),FadeIn(leg),run_time=1.3); self.wait(1.8)
        # Três cartões da sequência com o mesmo tamanho (maior texto + margem).
        chamada=caixa('ler_arquivo("dado.csv")',w=5.2,h=1.1,cor=YELLOW,pos=[-0.2,1.95,0])
        self.play(FadeIn(chamada),Create(seta([-3.05,1.15,0],[2.55,1.15,0],YELLOW)),run_time=1.4); self.wait(1.8)
        erro=caixa("erro: não existe.\nVocê quis dizer dados.csv?",w=5.2,h=1.1,cor=RED,pos=[-0.2,-0.65,0])
        volta=seta([2.55,0.35,0],[-3.05,0.35,0],RED)
        self.play(Create(volta),FadeIn(erro,shift=DOWN*0.3),
                  Succession(FadeOut(leg), FadeIn(leg := legenda("o erro volta como observação — não é beco sem saída",RED))),run_time=1.5); self.wait(2.4)
        correcao=caixa('ler_arquivo("dados.csv")  ✓',w=5.2,h=1.1,cor=GREEN,pos=[-0.2,-2.2,0])
        tent=rotulo("tentativas: 2 / 5",cor=GREY_B,pos=[4.6,-2.05,0])
        self.play(FadeIn(correcao,shift=UP*0.3),FadeIn(tent),
                  Succession(FadeOut(leg), FadeIn(leg := legenda("com a sugestão, o modelo corrige na volta seguinte",GREEN))),run_time=1.5); self.wait(2.4)
        self.play(Indicate(tent,color=YELLOW),Succession(FadeOut(leg), FadeIn(leg := legenda("e um teto de tentativas evita o loop infinito",YELLOW))),run_time=1.3); self.wait(2.6)

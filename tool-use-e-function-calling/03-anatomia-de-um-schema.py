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


class AnatomiaDeUmSchema(Scene):
    def construct(self):
        abertura(self, 'Anatomia de um schema', Text('nome, descrição e parâmetros tipados', font_size=32, color=GREY_B))
        leg = legenda("o schema é o contrato da ferramenta")
        titulo=rotulo("ferramenta: ler_arquivo",cor=TEAL,pos=[0,2.7,0],fs=36)
        self.play(FadeIn(titulo),FadeIn(leg),run_time=1.2); self.wait(1.8)
        campos=[("nome","ler_arquivo",BLUE,"identifica a ferramenta"),
                ("descrição","\u201clê um arquivo de texto\u201d",YELLOW,None),
                ("parâmetros","path: string (obrigatório)",GREEN,"o que entra, com tipos"),
                ("retorno","conteúdo ou erro",TEAL,"o que volta pro modelo")]
        caixas=[]
        for i,(k,v,cor,papel) in enumerate(campos):
            c=caixa(k+": "+v,w=5.4,h=0.8,cor=cor,pos=[-1.55,1.75-i*1.05,0],fs=28)
            caixas.append(c)
            anims=[FadeIn(c,shift=RIGHT*0.35)]
            if papel:
                anims.append(FadeIn(Text(papel, font_size=25, color=GREY_B).move_to([4.35,1.75-i*1.05,0])))
            self.play(*anims,run_time=1.05); self.wait(1.35)
        nota=caixa("a descrição é um\nprompt disfarçado",w=3.3,h=1.15,cor=YELLOW,pos=[4.7,0.65,0])
        self.play(FadeIn(nota),Indicate(caixas[1],color=YELLOW),
                  Succession(FadeOut(leg), FadeIn(leg := legenda("é lendo a descrição que o modelo decide usar",YELLOW))),run_time=1.5); self.wait(2.4)
        self.play(Indicate(caixas[2],color=GREEN),Succession(FadeOut(leg), FadeIn(leg := legenda("tipos e obrigatórios viram validação automática",GREEN))),run_time=1.4); self.wait(2.6)

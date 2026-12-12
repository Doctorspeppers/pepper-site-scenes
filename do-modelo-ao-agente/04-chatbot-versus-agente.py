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


class ChatbotVersusAgente(Scene):
    def construct(self):
        abertura(self, 'Chatbot versus agente', Text('dizer que fez ≠ fazer e observar', font_size=32, color=GREY_B))
        leg = legenda("à esquerda, só conversa; à direita, efeito no mundo")
        div = Line([0,2.9,0],[0,-2.7,0], color=GREY, stroke_width=3)
        tit_e = rotulo("chatbot", cor=GREY_B, pos=[-3.4,2.75,0], fs=34)
        tit_d = rotulo("agente", cor=GREEN, pos=[3.4,2.75,0], fs=34)
        self.play(Create(div), FadeIn(tit_e), FadeIn(tit_d), FadeIn(leg), run_time=1.4); self.wait(2.0)
        user_e=caixa("usuário",w=2.4,h=1.05,cor=TEAL,pos=[-4.9,1.35,0])
        mod_e=caixa("modelo",w=2.4,h=1.05,cor=BLUE,pos=[-1.95,1.35,0])
        fala=caixa("\u201cpronto,\nregistrei!\u201d",w=2.8,h=1.05,cor=GREY,pos=[-3.4,-0.55,0])
        self.play(FadeIn(user_e),FadeIn(mod_e),Create(seta([-3.75,1.35,0],[-3.15,1.35,0],TEAL)),run_time=1.4); self.wait(1.6)
        anot = Text("nenhum sistema externo\nfoi consultado", font_size=25, color=GREY_B).move_to([-3.4,-1.7,0])
        self.play(FadeIn(fala,shift=DOWN*0.3),FadeIn(anot),Succession(FadeOut(leg), FadeIn(leg := legenda("a frase afirma — mas nada foi verificado",RED))),run_time=1.4); self.wait(2.2)
        ag=caixa("agente",w=2.4,h=1.05,cor=BLUE,pos=[1.95,1.35,0])
        bd=caixa("banco de\ndados",w=2.4,h=1.05,cor=GREEN,pos=[5.0,1.35,0])
        anot2 = Text("escreve de verdade", font_size=25, color=GREY_B).move_to([3.45,2.3,0])
        self.play(FadeIn(ag),FadeIn(bd),FadeIn(anot2),Create(seta([3.2,1.6,0],[3.75,1.6,0],GREEN)),run_time=1.4); self.wait(1.6)
        linha=caixa("registro #42\ngravado",w=2.8,h=1.05,cor=GREEN,pos=[5.0,-0.55,0])
        volta=seta([3.75,0.95,0],[3.2,0.95,0],YELLOW)
        conf=rotulo("confirmação observada",cor=YELLOW,pos=[3.4,-1.65,0])
        self.play(FadeIn(linha),Create(volta),FadeIn(conf),
                  Succession(FadeOut(leg), FadeIn(leg := legenda("aqui há efeito externo — e retorno verificável",GREEN))),run_time=1.6); self.wait(2.4)
        self.play(Indicate(fala,color=RED),Indicate(linha,color=GREEN),run_time=1.6); self.wait(2.6)

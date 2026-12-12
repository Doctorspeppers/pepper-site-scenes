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


class EsquecerDeProposito(Scene):
    def construct(self):
        abertura(self, 'Esquecer de propósito', Text('expiração, relevância e apagamento real', font_size=32, color=GREY_B))
        leg = legenda("memória boa também sabe esquecer")
        cartoes=[]
        dados=[("token temporário","expira hoje",RED,2.05),("endereço antigo","relevância baixa",GREY_B,0.7),
               ("preferência atual","manter",GREEN,-0.65),("dado sensível","apagar a pedido",ORANGE,-2.0)]  # respiro >=0.25
        for txt,nota,cor,y in dados:
            c=caixa(txt+"\n("+nota+")",w=4.4,h=1.0,cor=cor,pos=[-2.9,y,0],fs=26); cartoes.append(c)
        nota_esq=rotulo("esquecer também\né manutenção",pos=[3.85,2.45,0],fs=25)
        self.play(LaggedStart(*[FadeIn(c,shift=RIGHT*0.3) for c in cartoes],lag_ratio=0.2),FadeIn(nota_esq),FadeIn(leg),run_time=1.8); self.wait(2.2)
        self.play(FadeOut(cartoes[0]),FadeOut(leg),run_time=1.4); leg=legenda("prazos vencem e o cartão desvanece",RED); self.play(FadeIn(leg),run_time=0.6); self.wait(2.0)
        self.play(cartoes[1].animate.set_opacity(0.35),run_time=1.2); self.wait(1.8)
        comando=caixa("comando:\napagar dado sensível",w=4.3,h=1.15,cor=ORANGE,pos=[3.85,0.9,0])
        indice=caixa("cópia no índice\nvetorial",w=4.3,h=1.15,cor=GREY,pos=[3.85,-0.85,0])
        nota_indice=rotulo("apagar só o cartão\nnão basta",pos=[3.85,-2.2,0],fs=25)
        self.play(FadeIn(comando),FadeIn(indice),FadeIn(nota_indice),run_time=1.3); self.wait(2.0)
        self.play(FadeOut(cartoes[3]),FadeOut(indice),Indicate(cartoes[2],color=GREEN),
                  FadeOut(leg),run_time=1.5); leg=legenda("apagar de verdade inclui as cópias no índice",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.8)

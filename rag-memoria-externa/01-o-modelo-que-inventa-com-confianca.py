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


class OModeloQueInventaComConfianca(Scene):
    def construct(self):
        abertura(self, 'O modelo que inventa com confiança', Text('fluência sem verificação', font_size=32, color=GREY_B))
        leg = legenda("pergunta sobre um documento interno da empresa")
        pergunta=caixa("\u201cqual o prazo do\ncontrato X-42?\u201d",w=4.4,h=1.25,cor=TEAL,pos=[-4.35,1.2,0])
        modelo=caixa("LLM",w=2.3,h=1.25,cor=BLUE,pos=[0.35,1.2,0],fs=36)
        nota_llm=rotulo("responde do que\ndecorou no treino",pos=[0.35,2.6,0],fs=25)
        self.play(FadeIn(pergunta),FadeIn(modelo),FadeIn(nota_llm),Create(seta([-2.1,1.2,0],[-0.85,1.2,0],TEAL)),FadeIn(leg),run_time=1.5); self.wait(2.0)
        resposta=caixa("\u201co prazo é de 37 dias\núteis, cláusula 8.\u201d",w=4.6,h=1.25,cor=GREY,pos=[2.1,-0.85,0])
        self.play(FadeIn(resposta,shift=DOWN*0.3),Create(seta([0.35,0.5,0],[1.1,-0.2,0],GREY_B)),
                  FadeOut(leg),run_time=1.5); leg=legenda("resposta fluente, específica… e inventada",RED); self.play(FadeIn(leg),run_time=0.6); self.wait(2.4)
        selo=caixa("sem fonte",w=2.4,h=1.25,cor=RED,pos=[5.15,1.2,0])
        nota_selo=rotulo("nenhuma citação\nverificável",pos=[5.15,2.6,0],fs=25)
        # FadeIn+Indicate no mesmo objeto faz o selo sumir; Indicate vem no play seguinte
        self.play(FadeIn(selo),FadeIn(nota_selo),run_time=1.2); self.wait(1.4)
        self.play(Indicate(selo,color=RED),run_time=1.0); self.wait(1.6)
        doc=caixa("contrato X-42\n(nunca foi lido)",w=3.5,h=1.25,cor=GREY,pos=[-4.35,-1.25,0])
        nota_doc=rotulo("a fonte certa\nficou de fora",pos=[-4.35,-2.5,0],fs=25)
        xis=VGroup(Line([-2.2,-0.55,0],[-1.65,-1.1,0],color=RED,stroke_width=6),
                   Line([-2.2,-1.1,0],[-1.65,-0.55,0],color=RED,stroke_width=6))
        self.play(FadeIn(doc),FadeIn(nota_doc),Create(xis),FadeOut(leg),run_time=1.5); leg=legenda("nenhuma seta veio do documento: é alucinação",RED); self.play(FadeIn(leg),run_time=0.6); self.wait(2.6)
        self.play(FadeOut(leg),run_time=1.2); leg=legenda("RAG existe para ancorar a resposta em fontes",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.6)

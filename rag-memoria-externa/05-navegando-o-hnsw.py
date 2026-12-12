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


class NavegandoOHNsw(Scene):
    def construct(self):
        abertura(self, 'Navegando o HNSW', Text('busca aproximada em grafo hierárquico', font_size=32, color=GREY_B))
        leg = legenda("comparar com todos os vetores seria lento demais")
        rng=np.random.default_rng(3)
        camadas=[]
        for nivel,(y,n,cor) in enumerate([(2.15,5,GREY_B),(0.75,9,TEAL),(-0.85,14,BLUE)]):
            xs=np.linspace(-5.2,5.2,n)+rng.normal(0,0.18,n)
            pts=[ponto([x,y+rng.normal(0,0.09),0],cor,0.085) for x in xs]
            linhas=VGroup(*[Line(pts[i].get_center(),pts[i+1].get_center(),color=cor,stroke_width=2).set_opacity(0.55) for i in range(n-1)])
            rot=rotulo(f"camada {nivel}",cor=cor,pos=[-5.15,y+0.42,0],fs=30)
            camadas.append((pts,linhas,rot))
        for pts,linhas,rot in camadas:
            self.play(Create(linhas),FadeIn(VGroup(*pts)),FadeIn(rot),run_time=1.25); self.wait(1.25)
        nota_topo=rotulo("topo: poucos nós,\nsaltos longos",pos=[3.4,3.0,0],fs=25)
        nota_base=rotulo("base: todos os vetores,\nbusca fina",pos=[-3.6,-2.0,0],fs=25)
        self.play(FadeIn(nota_topo),FadeIn(nota_base),FadeOut(leg),run_time=1.1); leg=legenda("no topo, ligações longas cruzam o espaço",GREY_B); self.play(FadeIn(leg),run_time=0.6); self.wait(1.8)
        alvo=ponto([3.4,-0.85,0],YELLOW,0.15); rot_alvo=rotulo("vizinho final",cor=YELLOW,pos=[3.4,-1.65,0])
        caminho=VGroup(seta([-4.6,2.15,0],[-0.4,2.15,0],YELLOW),seta([-0.4,2.0,0],[1.8,0.9,0],YELLOW),
                       seta([1.8,0.6,0],[3.25,-0.7,0],YELLOW))
        self.play(LaggedStart(*[Create(s) for s in caminho],lag_ratio=0.35),FadeIn(alvo),FadeIn(rot_alvo),
                  FadeOut(leg),run_time=2.2); leg=legenda("a busca desce refinando até o vizinho certo",YELLOW); self.play(FadeIn(leg),run_time=0.6); self.wait(2.4)
        self.play(Indicate(alvo,color=YELLOW),FadeOut(leg),run_time=1.4); leg=legenda("aproximado, mas ordens de magnitude mais rápido",GREEN); self.play(FadeIn(leg),run_time=0.6); self.wait(2.6)

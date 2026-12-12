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


class OContextoComoEstado(Scene):
    def construct(self):
        abertura(self, 'O contexto como estado', Text('sₜ é o histórico acumulado', font_size=32, color=GREY_B))
        leg = legenda("cada volta do loop deixa um cartão no contexto")
        modelo = caixa("LLM", w=2.2, h=1.3, cor=BLUE, pos=[3.9,0.9,0], fs=36)
        formula = MathTex(r"s_t = (\text{histórico até } t)", color=BLUE).move_to([3.9,2.35,0])
        self.play(FadeIn(modelo), FadeIn(formula), FadeIn(leg), run_time=1.4); self.wait(2.0)
        itens=[("instrução","faça o relatório",TEAL),("ação","ler pasta/",GREEN),
               ("observação","3 arquivos",YELLOW),("ação","escrever resumo",GREEN),
               ("observação","ok, 42 linhas",YELLOW)]
        pilha=VGroup()
        contador=rotulo("tokens: 0", cor=GREY_B, pos=[-3.4,-3.0,0])
        self.play(FadeIn(contador), run_time=0.8)
        total=0
        for i,(tipo,txt,cor) in enumerate(itens):
            total += 180 + 140*i
            # Cartões uniformes e espaçados para a altura real (texto + margem).
            cartao=caixa(tipo+": "+txt, w=4.4, h=0.72, cor=cor, pos=[-3.4,2.3-i*0.98,0], fs=25)
            pilha.add(cartao)
            novo=rotulo(f"tokens: {total}", cor=GREY_B, pos=[-3.4,-3.0,0])
            self.play(FadeIn(cartao, shift=RIGHT*0.4), Succession(FadeOut(contador), FadeIn(contador := novo)), run_time=1.1)
            self.wait(1.15)
        rele = seta([-1.45,0.3,0],[2.75,0.7,0], TEAL)
        amod = Text("relê tudo e escolhe\na próxima ação", font_size=25, color=GREY_B).move_to([3.9,-0.35,0])
        atok = Text("custo cresce a cada volta", font_size=25, color=GREY_B).move_to([0.4,-3.0,0])
        self.play(Create(rele), FadeIn(amod), FadeIn(atok), Succession(FadeOut(leg), FadeIn(leg := legenda("a cada volta, o modelo relê a pilha inteira", TEAL))), run_time=1.4)
        self.wait(2.4)
        self.play(Indicate(pilha, color=YELLOW), run_time=1.4)
        self.play(Succession(FadeOut(leg), FadeIn(leg := legenda("não há estado escondido: o estado é o texto acumulado", GREEN))), run_time=1.2)
        self.wait(2.8)

"""Template de cena da série. Copie o cabeçalho para cada arquivo de cena
(o render recebe só o sceneCode, sem imports locais).
Checklist completo em scenes/GUIA-DE-CENAS.md."""
from manim import *
import numpy as np

# Guardrail: 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo.
    Em ThreeDScene, fixe o grupo no frame e remova após o FadeOut
    (ver 04-a-paisagem-do-custo.py)."""
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)

def caixa(texto, cor=BLUE, w=2.8, h=0.85, fs=30):
    """Caixa com margem interna mínima de 0.35 por lado: a caixa cresce
    com o texto, o texto nunca encosta nem vaza (feedback 2026-12-11)."""
    t = Text(texto, font_size=fs)
    w = max(w, t.width + 0.7)
    h = max(h, t.height + 0.36)
    r = RoundedRectangle(corner_radius=0.14, width=w, height=h, color=cor,
                         fill_color=cor, fill_opacity=0.16, stroke_width=3)
    t.move_to(r.get_center())
    return VGroup(r, t)


def chip(texto, cor=BLUE, fs=30):
    t = Text(texto, font_size=fs)
    r = RoundedRectangle(corner_radius=0.12, width=max(1.0, t.width + 0.7),
                         height=max(0.66, t.height + 0.36), color=cor,
                         fill_color=cor, fill_opacity=0.18, stroke_width=3)
    t.move_to(r.get_center())
    return VGroup(r, t)


def anotacao(texto):
    """Explicação curta do papel de um elemento (não só o nome):
    font 25, GREY_B, posicionar ao lado com next_to, fora de setas."""
    return Text(texto, font_size=25, color=GREY_B)


class Exemplo(Scene):
    def construct(self):
        abertura(self, "Título da parte", Text("subtítulo opcional", font_size=32, color=GREY_B))
        # Conteúdo principal só entra aqui, com a tela limpa.
        # Rótulos: next_to com direção explícita e buff>=0.15, para fora
        # da figura; setas entre pontos com buff>=0.25.
        ponto = Dot(ORIGIN, color=YELLOW, radius=0.09)
        rotulo = Text("rótulo", font_size=32, color=YELLOW).next_to(ponto, LEFT, buff=0.18)
        self.play(FadeIn(ponto), FadeIn(rotulo))
        self.wait(1)

# Helpers nativos Manim CE preferidos em cenas novas/pontes:
# SurroundingRectangle(obj, buff=0.35)  -> caixa com margem ao redor
# grupo.arrange(DOWN, buff=0.25)        -> respiro mínimo entre blocos
# a.match_width(b)                      -> blocos do mesmo tamanho
# obj.scale_to_fit_width(12.4)          -> teto de largura (legenda/nota)
# always_redraw(lambda: Text(...).next_to(ponto, UP))  -> rótulo móvel
# TransformMatchingTex(eq1, eq2)        -> equação para equação

# Terminal reutilizável: ver scenes/_terminal.py (terminal(self, comando, saida))

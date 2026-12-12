"""Cena da série Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md).
Cabeçalho copiado de scenes/_template.py: o render recebe só o sceneCode."""
from manim import *
import numpy as np

# Guardrail: 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo."""
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)


def _ajusta(texto, largura_max):
    if texto.width > largura_max:
        texto.scale(largura_max / texto.width)
    return texto


def caixa(texto, cor=BLUE, largura=3.2, altura=1.0, fs=32, preenchimento=0.12):
    """Caixa arredondada com texto centrado (nunca sobre setas: rótulo interno).

    Margem interna mínima de 0,35 por lado: se o texto pedir, a caixa cresce
    (largura >= texto.width + 0,7; altura >= texto.height + 0,36) em vez de
    o texto encolher e encostar na borda. Blocos pares de um diagrama devem
    receber a mesma largura/altura (a do maior texto + margem)."""
    if "\n" in texto:
        # Linhas centradas uma a uma (Text multilinha alinha à esquerda).
        t = VGroup(*[Text(linha, font_size=fs, color=WHITE)
                     for linha in texto.split("\n")])
        t.arrange(DOWN, buff=0.14)
    else:
        t = Text(texto, font_size=fs, color=WHITE)
    largura = max(largura, t.width + 0.7)
    altura = max(altura, t.height + 0.36)
    rect = RoundedRectangle(corner_radius=0.15, width=largura, height=altura,
                            color=cor, fill_color=cor, fill_opacity=preenchimento,
                            stroke_width=4)
    return VGroup(rect, t.move_to(rect.get_center()))


def legenda(texto, cor=GREY_B, fs=32):
    """Faixa própria no rodapé, longe do desenho principal."""
    return _ajusta(Text(texto, font_size=fs, color=cor), 12.4).to_edge(DOWN, buff=0.35)


def rotulo(texto, cor=WHITE, fs=32):
    return Text(texto, font_size=fs, color=cor)



class PpoComFreioKl(Scene):
    def construct(self):
        abertura(self, "PPO com freio KL",
                 Text("subir a colina sem cair no reward hacking", font_size=32, color=GREY_B))
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 5, 1], x_length=9.6, y_length=4.6,
                    axis_config={"color": GREY_B}).move_to(UP * 0.75)
        rot_x = rotulo("distância do modelo SFT →", cor=GREY_B, fs=30)
        rot_x.next_to(axes.x_axis, DOWN, buff=0.25).shift(RIGHT * 1.9)
        rot_y = rotulo("recompensa", cor=GREY_B, fs=30)
        rot_y.next_to(axes.y_axis, UP, buff=0.2).shift(RIGHT * 0.8)
        colina = axes.plot(lambda x: 0.6 + 3.9 * np.exp(-((x - 6.4) ** 2) / 7.0),
                           x_range=[0.2, 9.8], color=BLUE, stroke_width=6)
        nota = legenda("o PPO empurra o modelo para respostas de nota maior")
        self.play(Create(axes), FadeIn(rot_x), FadeIn(rot_y), FadeIn(nota), run_time=2.0)
        self.play(Create(colina), run_time=2.2)
        self.wait(0.8)
        ancora = caixa("modelo SFT", cor=GREY_B, largura=2.4, altura=0.9, fs=30)
        ancora.move_to(LEFT * 4.6 + DOWN * 1.85)

        def elastico(ponto):
            inicio = ancora.get_right() + RIGHT * 0.1
            fim = np.array(ponto)
            pts = []
            for k in range(13):
                t = k / 12
                p = inicio * (1 - t) + fim * t
                if 0 < k < 12:
                    p = p + UP * (0.14 if k % 2 else -0.14)
                pts.append(p)
            return VMobject().set_points_as_corners(pts).set_stroke(YELLOW, width=5)

        inicio = axes.c2p(1.6, 0.6 + 3.9 * np.exp(-((1.6 - 6.4) ** 2) / 7.0))
        modelo = Dot(inicio, color=GREEN, radius=0.16)
        t_modelo = rotulo("modelo", cor=GREEN, fs=32).next_to(modelo, UP, buff=0.3)
        el = elastico(inicio)
        t_el = rotulo("elástico KL", cor=YELLOW, fs=32)
        t_el.move_to(LEFT * 1.1 + DOWN * 1.05)
        anota_ancora = rotulo("referência congelada", cor=GREY_B, fs=25)
        anota_ancora.next_to(ancora, DOWN, buff=0.3)
        anota_beta = rotulo("β controla a força do freio",
                            cor=GREY_B, fs=25).move_to(LEFT * 2.1 + UP * 2.55)
        self.play(FadeIn(ancora), Create(el), FadeIn(modelo), FadeIn(t_modelo),
                  FadeIn(t_el), FadeIn(anota_ancora), FadeIn(anota_beta),
                  run_time=2.0)
        self.wait(1.2)
        meio = axes.c2p(4.3, 0.6 + 3.9 * np.exp(-((4.3 - 6.4) ** 2) / 7.0))
        nota2 = legenda("a penalidade KL segura o modelo perto do SFT", fs=34)
        self.play(modelo.animate.move_to(meio),
                  t_modelo.animate.next_to(Dot(meio), UP, buff=0.3),
                  Transform(el, elastico(meio)), FadeOut(nota), FadeIn(nota2), run_time=3.0)
        self.wait(1.6)
        # Sem o elástico: reward hacking.
        topo = axes.c2p(8.9, 0.6 + 3.9 * np.exp(-((8.9 - 6.4) ** 2) / 7.0))
        nota3 = legenda("sem o freio: bajulação e repetição que enganam a nota",
                        cor=RED, fs=34)
        self.play(FadeOut(el), FadeOut(t_el), FadeOut(nota2), FadeIn(nota3), run_time=1.2)
        self.play(modelo.animate.move_to(topo).set_color(RED),
                  t_modelo.animate.next_to(Dot(topo), UP, buff=0.3).set_color(RED),
                  run_time=2.2)
        t_hack = rotulo("reward hacking", cor=RED, fs=34)
        t_hack.next_to(modelo, DOWN + LEFT, buff=0.35)
        self.play(FadeIn(t_hack), run_time=1.2)
        self.wait(1.8)
        eq = MathTex(r"\max_\theta\; \mathbb{E}[r(x,y)] - \beta\,"
                     r" D_{\mathrm{KL}}(\pi_\theta \,\|\, \pi_{\mathrm{SFT}})",
                     color=YELLOW).scale(0.95).to_edge(DOWN, buff=0.35)
        self.play(FadeOut(nota3), FadeIn(eq), FadeOut(anota_ancora), run_time=1.4)
        self.wait(2.6)

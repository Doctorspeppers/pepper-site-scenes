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



class ModeloDeRecompensa(Scene):
    def construct(self):
        abertura(self, "Modelo de recompensa",
                 Text("aprender com preferências humanas", font_size=32, color=GREY_B))
        prompt = caixa("Explique fotossíntese em uma frase.", cor=YELLOW,
                       largura=7.2, altura=0.95, fs=32).move_to(UP * 2.6)
        nota = legenda("para o mesmo prompt, o modelo gera várias respostas")
        self.play(FadeIn(prompt, shift=DOWN * 0.25), FadeIn(nota), run_time=1.6)
        self.wait(1.0)
        respostas = [
            ("A: “Plantas convertem luz, água e CO₂ em energia.”", GREEN),
            ("B: “É um processo das plantas, muito importante.”", BLUE),
            ("C: “Fotossíntese é quando a planta dorme.”", RED),
        ]
        larg_cartao = max(Text(t, font_size=30).width
                          for t, _ in respostas) + 0.7
        cartoes = VGroup()
        for i, (txt, cor) in enumerate(respostas):
            cartoes.add(caixa(txt, cor=cor, largura=larg_cartao, altura=0.9,
                              fs=30).move_to(UP * (1.25 - i * 1.25)))
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.3) for c in cartoes],
                              lag_ratio=0.35), run_time=2.6)
        self.wait(1.2)
        selos = VGroup()
        for i, (pos, cor) in enumerate([(1, GREEN), (2, BLUE), (3, RED)]):
            selo = VGroup(Circle(radius=0.4, color=cor, fill_color=cor,
                                 fill_opacity=0.9, stroke_width=2),
                          rotulo(str(pos), cor=BLACK, fs=32))
            selo[1].move_to(selo[0].get_center())
            selo.next_to(cartoes[i], RIGHT, buff=0.35)
            selos.add(selo)
        nota2 = legenda("humanos ordenam: comparar é mais fácil que escrever o ideal",
                        fs=34)
        self.play(LaggedStart(*[FadeIn(s, scale=0.5) for s in selos], lag_ratio=0.4),
                  FadeOut(nota), FadeIn(nota2), run_time=2.4)
        self.wait(1.8)
        self.play(FadeOut(VGroup(prompt, cartoes, selos)), run_time=0.9)
        # Sigmoide de Bradley-Terry.
        axes = Axes(x_range=[-4, 4, 2], y_range=[0, 1, 0.5], x_length=8.6, y_length=4.4,
                    axis_config={"color": GREY_B}).move_to(UP * 0.55)
        curva = axes.plot(lambda x: 1 / (1 + np.exp(-x)), x_range=[-4, 4],
                          color=YELLOW, stroke_width=6)
        rot_x = MathTex(r"r(y_w) - r(y_l)", color=GREY_B).scale(0.9)
        rot_x.next_to(axes.x_axis, DOWN, buff=0.25).shift(RIGHT * 2.4)
        rot_y = MathTex(r"P(y_w \succ y_l)", color=GREY_B).scale(0.9)
        rot_y.next_to(axes.y_axis, UP, buff=0.2).shift(RIGHT * 1.1)
        nota3 = legenda("o modelo de recompensa aprende a prever a preferência", fs=34)
        self.play(Create(axes), FadeIn(rot_x), FadeIn(rot_y),
                  FadeOut(nota2), FadeIn(nota3), run_time=2.0)
        anota_curva = rotulo("diferença de notas → probabilidade",
                             cor=GREY_B, fs=25).move_to(LEFT * 2.2 + UP * 2.15)
        self.play(Create(curva), FadeIn(anota_curva), run_time=2.4)
        ponto = Dot(axes.c2p(1.6, 1 / (1 + np.exp(-1.6))), color=GREEN, radius=0.12)
        t_ponto = rotulo("≈ 83% de chance", cor=GREEN, fs=32)
        t_ponto.next_to(ponto, RIGHT, buff=0.3)
        self.play(FadeIn(ponto, scale=0.5), FadeIn(t_ponto), run_time=1.4)
        self.wait(1.8)
        fecho = legenda("cada resposta ganha uma nota escalar: r(x, y)",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota3), FadeIn(fecho), run_time=1.2)
        self.wait(3.0)

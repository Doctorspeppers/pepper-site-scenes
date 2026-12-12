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



class AVariedadeDosDados(Scene):
    def construct(self):
        abertura(self, "A variedade dos dados",
                 Text("imagens reais vivem numa superfície fina", font_size=32, color=GREY_B))
        rng = np.random.default_rng(7)
        moldura = Rectangle(width=10.6, height=5.6, color=GREY_D, stroke_width=3)
        moldura.move_to(UP * 0.45)
        t_espaco = rotulo("espaço de pixels: 4096 dimensões", cor=GREY_B, fs=30)
        t_espaco.next_to(moldura, UP, buff=0.25)
        ruido = VGroup(*[Dot(RIGHT * rng.uniform(-5.0, 5.0) + UP * (0.45 + rng.uniform(-2.5, 2.5)),
                             color=GREY_B, radius=0.055) for _ in range(140)])
        nota = legenda("quase todo ponto do espaço é ruído sem sentido")
        self.play(Create(moldura), FadeIn(t_espaco), FadeIn(nota), run_time=1.8)
        self.play(LaggedStart(*[FadeIn(d) for d in ruido], lag_ratio=0.01), run_time=2.4)
        self.wait(1.4)

        def curva(x):
            return 0.45 + 1.35 * np.sin(0.62 * x) + 0.28 * x

        xs = np.linspace(-4.7, 4.7, 60)
        superficie = VMobject().set_points_smoothly(
            [RIGHT * x + UP * curva(x) for x in xs]).set_stroke(YELLOW, width=7)
        reais = VGroup(*[Dot(RIGHT * x + UP * curva(x), color=GREEN, radius=0.09)
                         for x in np.linspace(-4.5, 4.5, 26)])
        nota2 = legenda("as imagens reais moram numa variedade de dimensão muito menor",
                        fs=34)
        anota_sup = rotulo("superfície dos dados reais",
                           cor=GREY_B, fs=25).move_to(LEFT * 3.2 + UP * 0.35)
        self.play(ruido.animate.set_opacity(0.18), FadeOut(nota), FadeIn(nota2), run_time=1.6)
        self.play(Create(superficie), FadeIn(anota_sup), run_time=2.6)
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in reais], lag_ratio=0.06),
                  run_time=2.2)
        self.wait(1.4)
        latente = caixa("espaço latente z\n(pose, luz, estilo…)", cor=TEAL,
                        largura=4.2, altura=1.5, fs=30).move_to(LEFT * 3.9 + DOWN * 2.15)
        alvo = Dot(RIGHT * 1.8 + UP * curva(1.8), color=TEAL, radius=0.15)
        seta = Arrow(latente.get_top() + RIGHT * 1.2, alvo.get_center(),
                     color=TEAL, buff=0.3, stroke_width=6)
        nota3 = legenda("coordenadas latentes são o mapa dessa superfície", fs=34)
        anota_dec = rotulo("z → imagem via decoder",
                           cor=GREY_B, fs=25).move_to(RIGHT * 2.8 + DOWN * 2.15)
        self.play(FadeIn(latente, shift=UP * 0.25), FadeOut(nota2), FadeIn(nota3), run_time=1.6)
        self.play(GrowArrow(seta), FadeIn(alvo, scale=0.5), FadeIn(anota_dec),
                  run_time=1.8)
        self.wait(1.6)
        fecho = legenda("gerar = escolher um ponto latente e decodificá-lo",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota3), FadeIn(fecho), Indicate(alvo, color=TEAL, scale_factor=1.5),
                  run_time=1.6)
        self.wait(4.0)

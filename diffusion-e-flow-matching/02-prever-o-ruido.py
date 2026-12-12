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



class PreverORuido(Scene):
    def construct(self):
        abertura(self, "Prever o ruído",
                 Text("o truque do DDPM: regressão supervisionada comum",
                      font_size=32, color=GREY_B))
        rng = np.random.default_rng(31)

        def grade_ruido(semente, cor_base=None):
            r = np.random.default_rng(semente)
            celulas = VGroup()
            for i in range(6):
                for j in range(6):
                    v = r.uniform(0.1, 0.8)
                    cor = ManimColor.from_rgb((v, v, v))
                    if cor_base is not None and (i + j) % 3 == 0:
                        cor = interpolate_color(cor, cor_base, 0.45)
                    celulas.add(Square(side_length=0.42, color=cor, fill_color=cor,
                                       fill_opacity=1.0, stroke_width=1).move_to(
                                           RIGHT * (j - 2.5) * 0.45
                                           + UP * (1.15 - i * 0.45)))
            return celulas

        xt = grade_ruido(31, cor_base=RED).move_to(LEFT * 4.6 + UP * 0.75)
        t_xt = rotulo("imagem ruidosa xₜ", cor=GREY_B, fs=30).next_to(xt, DOWN, buff=0.35)
        rede = caixa("rede neural\n(U-Net)  +  instante t", cor=BLUE,
                     largura=3.7, altura=1.9, fs=32).move_to(UP * 0.75)
        eps_hat = grade_ruido(31).move_to(RIGHT * 4.6 + UP * 0.75)
        t_eps = rotulo("ruído estimado ε̂", cor=YELLOW, fs=30).next_to(eps_hat, DOWN, buff=0.35)
        setas = VGroup(Arrow(xt.get_right(), rede.get_left(), color=GREY_B, buff=0.08,
                             stroke_width=6),
                       Arrow(rede.get_right(), eps_hat.get_left(), color=YELLOW,
                             buff=0.08, stroke_width=6))
        anota_xt = rotulo("entrada da rede", cor=GREY_B, fs=25)
        anota_xt.next_to(t_xt, DOWN, buff=0.25)
        anota_rede = rotulo("prevê o ruído, não a imagem", cor=GREY_B, fs=25)
        anota_rede.next_to(rede, DOWN, buff=0.3)
        anota_eps = rotulo("comparado ao ruído real", cor=GREY_B, fs=25)
        anota_eps.next_to(t_eps, DOWN, buff=0.25)
        nota = legenda("sorteie imagem, nível de ruído e ruído; misture")
        self.play(FadeIn(xt), FadeIn(t_xt), FadeIn(anota_xt), FadeIn(nota),
                  run_time=1.8)
        self.wait(1.0)
        self.play(GrowArrow(setas[0]), FadeIn(rede), FadeIn(anota_rede),
                  run_time=1.8)
        self.wait(0.9)
        nota2 = legenda("peça à rede para dizer qual ruído foi usado", fs=34)
        self.play(GrowArrow(setas[1]), FadeIn(eps_hat), FadeIn(t_eps),
                  FadeIn(anota_eps), FadeOut(nota), FadeIn(nota2), run_time=2.0)
        self.wait(2.6)
        eq = MathTex(r"\mathcal{L} = \mathbb{E}\left[\|\epsilon"
                     r" - \epsilon_\theta(x_t, t)\|^2\right]",
                     color=YELLOW).scale(1.1).to_edge(DOWN, buff=0.35)
        self.play(FadeOut(nota2), FadeIn(eq), run_time=1.4)
        self.wait(3.4)
        fecho = legenda("erro quadrático simples: estável, sem jogo adversarial",
                        cor=GREEN, fs=34)
        self.play(FadeOut(eq), FadeIn(fecho), Indicate(rede, color=BLUE, scale_factor=1.05),
                  run_time=1.6)
        self.wait(4.6)

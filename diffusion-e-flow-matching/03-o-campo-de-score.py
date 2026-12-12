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



class OCampoDeScore(Scene):
    def construct(self):
        abertura(self, "O campo de score",
                 Text("setas apontando para a variedade dos dados",
                      font_size=32, color=GREY_B))

        def curva(x):
            return 0.55 * np.sin(0.75 * x) - 0.35

        xs = np.linspace(-5.2, 5.2, 70)
        variedade = VMobject().set_points_smoothly(
            [RIGHT * x + UP * curva(x) for x in xs]).set_stroke(GREEN, width=7)
        t_var = rotulo("variedade dos dados", cor=GREEN, fs=32)
        t_var.move_to(RIGHT * 3.6 + DOWN * 1.75)
        nota = legenda("o score aponta para onde a probabilidade aumenta")
        self.play(Create(variedade), FadeIn(t_var), FadeIn(nota), run_time=2.4)
        self.wait(1.0)

        def campo(escala):
            setas = VGroup()
            for gx in np.linspace(-4.8, 4.8, 9):
                for gy in [-2.5, -1.55, 0.75, 1.7, 2.6]:
                    destino = np.array([gx, curva(gx), 0])
                    origem = np.array([gx, gy, 0])
                    direcao = destino - origem
                    norma = np.linalg.norm(direcao)
                    if norma < 0.35:
                        continue
                    fim = origem + direcao / norma * min(0.62 * escala, norma * 0.72)
                    setas.add(Arrow(origem, fim, color=YELLOW, buff=0.05,
                                    stroke_width=4, max_tip_length_to_length_ratio=0.32))
            return setas

        setas = campo(1.25)
        anota_campo = rotulo("seta maior = gradiente maior",
                             cor=GREY_B, fs=25).move_to(LEFT * 4.0 + DOWN * 2.95)
        self.play(LaggedStart(*[GrowArrow(a) for a in setas], lag_ratio=0.03),
                  FadeIn(anota_campo), FadeOut(t_var), run_time=3.0)
        self.wait(1.4)
        # Partícula seguindo as setas até a variedade.
        trajetoria = VMobject().set_points_smoothly([
            LEFT * 4.4 + UP * 2.7, LEFT * 3.9 + UP * 1.6,
            LEFT * 3.55 + UP * 0.75, LEFT * 3.3 + UP * curva(-3.3)])
        particula = Dot(LEFT * 4.4 + UP * 2.7, color=TEAL, radius=0.15)
        t_part = rotulo("amostra", cor=TEAL, fs=30).move_to(LEFT * 5.8 + UP * 2.0)
        nota2 = legenda("gerar é seguir as setas, do ruído até os dados", fs=34)
        self.play(FadeIn(particula, scale=0.5), FadeIn(t_part),
                  FadeOut(nota), FadeIn(nota2), run_time=1.6)
        self.play(MoveAlongPath(particula, trajetoria),
                  FadeOut(t_part),
                  run_time=3.2, rate_func=smooth)
        self.wait(1.4)
        nota3 = legenda("com menos ruído, o campo fica mais preciso perto da variedade",
                        fs=34)
        self.play(Transform(setas, campo(0.8)), FadeOut(nota2), FadeIn(nota3), run_time=2.4)
        self.wait(1.6)
        eq = MathTex(r"\nabla_{x_t} \log q(x_t) \approx"
                     r" -\dfrac{\epsilon_\theta(x_t, t)}{\sqrt{1 - \bar{\alpha}_t}}",
                     color=YELLOW).scale(0.95).to_edge(DOWN, buff=0.3)
        anota_eq = rotulo("prever ruído ≈ conhecer o score",
                          cor=GREY_B, fs=25).move_to(DOWN * 2.3)
        self.play(FadeOut(nota3), FadeIn(eq), FadeIn(anota_eq),
                  FadeOut(anota_campo), setas.animate.set_opacity(0.3),
                  run_time=1.4)
        self.wait(3.8)

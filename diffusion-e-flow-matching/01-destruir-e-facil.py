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



class DestruirEFacil(Scene):
    def construct(self):
        abertura(self, "Destruir é fácil",
                 Text("o processo direto: imagem virando ruído", font_size=32, color=GREY_B))
        rng = np.random.default_rng(21)
        # Desenho simples 7x7 (coração) que se dissolve em ruído.
        desenho = [
            "01100110",
            "11111111",
            "11111111",
            "01111110",
            "00111100",
            "00011000",
            "00000000",
        ]
        ruido = rng.uniform(0.08, 0.75, size=(7, 8))
        cores_base = []
        for i, linha in enumerate(desenho):
            for j, c in enumerate(linha):
                cores_base.append(RED if c == "1" else BLUE_E)

        def grade(frac_ruido):
            celulas = VGroup()
            k = 0
            for i in range(7):
                for j in range(8):
                    cinza = ruido[i, j]
                    cor_ruido = ManimColor.from_rgb((cinza, cinza, cinza))
                    cor = interpolate_color(cores_base[k], cor_ruido, frac_ruido)
                    celulas.add(Square(side_length=0.52, color=cor, fill_color=cor,
                                       fill_opacity=1.0, stroke_width=1).move_to(
                                           RIGHT * (j - 3.5) * 0.55
                                           + UP * (1.55 - i * 0.55)))
                    k += 1
            return celulas

        atual = grade(0.0)
        rotulo_t = rotulo("x₀ — dado limpo", cor=GREEN, fs=34)
        rotulo_t.next_to(atual, DOWN, buff=0.4)
        nota = legenda("adicionamos ruído gaussiano em passos pequenos")
        self.play(FadeIn(atual), FadeIn(rotulo_t), FadeIn(nota), run_time=2.0)
        self.wait(2.4)
        etapas = [(0.3, "xₜ — sinal e ruído misturados", YELLOW),
                  (0.65, "mais ruído, menos estrutura", YELLOW),
                  (1.0, "ruído puro, sem memória do original", RED)]
        for frac, texto, cor in etapas:
            novo_rotulo = rotulo(texto, cor=cor, fs=34)
            novo_rotulo.next_to(atual, DOWN, buff=0.4)
            self.play(Transform(atual, grade(frac)),
                      FadeOut(rotulo_t), FadeIn(novo_rotulo), run_time=2.6)
            rotulo_t = novo_rotulo
            self.wait(3.4)
        eq = MathTex(r"x_t = \sqrt{\bar{\alpha}_t}\,x_0"
                     r" + \sqrt{1 - \bar{\alpha}_t}\,\epsilon",
                     color=YELLOW).scale(1.1).to_edge(DOWN, buff=0.35)
        anota_eq = rotulo("ᾱ = sinal restante · ε = ruído",
                          cor=GREY_B, fs=25).move_to(DOWN * 2.75)
        self.play(FadeOut(nota), FadeIn(eq), FadeIn(anota_eq),
                  FadeOut(rotulo_t), run_time=1.4)
        self.wait(2.2)
        exemplo = legenda("exemplo: ᾱ = 0,64  →  xₜ = 0,8·x₀ + 0,6·ε   (0,8² + 0,6² = 1)",
                          cor=GREEN, fs=34)
        self.play(FadeOut(eq), FadeIn(exemplo), FadeOut(anota_eq), run_time=1.4)
        self.wait(5.2)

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



class ClassifierFreeGuidance(Scene):
    def construct(self):
        abertura(self, "Classifier-free guidance",
                 Text("extrapolar na direção do prompt", font_size=32, color=GREY_B))
        origem = LEFT * 3.4 + DOWN * 0.9
        ponto = Dot(origem, color=WHITE, radius=0.12)
        t_origem = rotulo("xₜ", cor=WHITE, fs=32).next_to(ponto, DOWN, buff=0.3)
        anota_origem = rotulo("ponto atual da amostragem", cor=GREY_B, fs=25)
        anota_origem.next_to(t_origem, DOWN, buff=0.25)
        nota = legenda("a rede prevê o ruído de dois jeitos")
        self.play(FadeIn(ponto), FadeIn(t_origem), FadeIn(anota_origem),
                  FadeIn(nota), run_time=1.6)
        self.wait(0.8)
        sem = Arrow(origem, origem + RIGHT * 2.6 + UP * 1.15, color=GREY_B,
                    buff=0.28, stroke_width=7)
        t_sem = rotulo("sem prompt  ε(xₜ, ∅)", cor=GREY_B, fs=30)
        t_sem.next_to(sem.get_end(), DOWN, buff=0.35).shift(RIGHT * 1.1 + DOWN * 0.55)
        self.play(GrowArrow(sem), FadeIn(t_sem), run_time=2.0)
        self.wait(1.2)
        com = Arrow(origem, origem + RIGHT * 3.5 + UP * 2.15, color=BLUE,
                    buff=0.28, stroke_width=7)
        t_com = rotulo("com prompt  ε(xₜ, c)", cor=BLUE, fs=30)
        t_com.next_to(com.get_end(), UP, buff=0.3)
        nota2 = legenda("a diferença entre as duas é a direção “do pedido”", fs=34)
        self.play(GrowArrow(com), FadeIn(t_com), FadeOut(nota), FadeIn(nota2), run_time=2.0)
        self.wait(1.4)
        # Botão w girando e seta extrapolada crescendo.
        centro_botao = RIGHT * 4.9 + DOWN * 1.15
        aro = Circle(radius=0.85, color=YELLOW, stroke_width=5).move_to(centro_botao)
        t_w = rotulo("w = 1", cor=YELLOW, fs=34).next_to(aro, DOWN, buff=0.3)
        ponteiro = Line(centro_botao, centro_botao + UP * 0.68, color=YELLOW,
                        stroke_width=7)
        anota_w = rotulo("força do guidance", cor=GREY_B, fs=25)
        anota_w.next_to(aro, UP, buff=0.28)
        nota3 = legenda("o botão w amplifica essa direção", fs=34)
        self.play(FadeIn(aro), FadeIn(ponteiro), FadeIn(t_w), FadeIn(anota_w),
                  FadeOut(nota2), FadeIn(nota3), run_time=1.8)
        self.wait(0.9)

        def extrapolada(w):
            destino = origem + (RIGHT * 2.6 + UP * 1.15) \
                + w * 0.42 * (RIGHT * 0.9 + UP * 1.0)
            return Arrow(origem, destino, color=YELLOW, buff=0.28, stroke_width=8)

        guiada = extrapolada(1.0)
        t_guiada = rotulo("previsão guiada", cor=YELLOW, fs=30)
        t_guiada.next_to(guiada.get_end(), RIGHT, buff=0.3).shift(DOWN * 0.5)
        self.play(GrowArrow(guiada), FadeIn(t_guiada), run_time=1.8)
        self.wait(1.0)
        for w, angulo in [(3, -50 * DEGREES), (7, -105 * DEGREES)]:
            novo_t_w = rotulo(f"w = {w}", cor=YELLOW, fs=34).next_to(aro, DOWN, buff=0.3)
            nova = extrapolada(w)
            novo_t_g = rotulo("previsão guiada", cor=YELLOW, fs=30)
            novo_t_g.next_to(nova.get_end(), RIGHT, buff=0.3).shift(DOWN * 0.5)
            self.play(Rotate(ponteiro, angle=angulo, about_point=centro_botao),
                      FadeOut(t_w), FadeIn(novo_t_w), Transform(guiada, nova),
                      FadeOut(t_guiada), FadeIn(novo_t_g), run_time=2.0)
            t_w, t_guiada = novo_t_w, novo_t_g
            self.wait(1.1)
        eq = MathTex(r"\hat{\epsilon} = \epsilon_\theta(x_t, \varnothing)"
                     r" + w\,\big(\epsilon_\theta(x_t, c)"
                     r" - \epsilon_\theta(x_t, \varnothing)\big)",
                     color=YELLOW).scale(0.9).to_edge(DOWN, buff=0.3)
        self.play(FadeOut(nota3), FadeIn(eq), run_time=1.4)
        self.wait(2.4)
        fecho = legenda("w maior: mais fidelidade ao prompt, menos diversidade",
                        cor=GREEN, fs=34)
        self.play(FadeOut(eq), FadeIn(fecho), run_time=1.2)
        self.wait(2.8)

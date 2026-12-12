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



class FlowMatching(Scene):
    def construct(self):
        abertura(self, "Flow matching",
                 Text("transportar ruído até os dados em linha quase reta",
                      font_size=32, color=GREY_B))
        rng = np.random.default_rng(51)
        n = 42
        inicios = [LEFT * 4.9 + RIGHT * rng.normal(0, 0.55)
                   + UP * (0.55 + rng.normal(0, 1.05)) for _ in range(n)]
        # Destino: dois agrupamentos (distribuição de dados).
        fins = []
        for i in range(n):
            centro = RIGHT * 4.4 + UP * (1.75 if i % 2 == 0 else -0.85)
            fins.append(centro + RIGHT * rng.normal(0, 0.5) + UP * rng.normal(0, 0.42))
        t_ruido = rotulo("p₀: ruído", cor=GREY_B, fs=34).move_to(LEFT * 4.9 + UP * 3.0)
        t_dados = rotulo("p₁: dados", cor=GREEN, fs=34).move_to(RIGHT * 4.4 + UP * 3.0)
        particulas = VGroup(*[Dot(p, color=YELLOW, radius=0.09) for p in inicios])
        nota = legenda("queremos um fluxo contínuo do ruído até os dados")
        self.play(FadeIn(t_ruido), FadeIn(t_dados), FadeIn(nota), run_time=1.6)
        anota_ruido = rotulo("gaussiana simples",
                             cor=GREY_B, fs=25).move_to(LEFT * 4.9 + DOWN * 2.3)
        anota_dados = rotulo("dois modos dos dados",
                             cor=GREY_B, fs=25).move_to(RIGHT * 4.4 + DOWN * 2.3)
        self.play(LaggedStart(*[FadeIn(p) for p in particulas], lag_ratio=0.03),
                  FadeIn(anota_ruido), FadeIn(anota_dados), run_time=2.0)
        self.wait(1.2)
        trilhas = VGroup(*[Line(a, b, color=TEAL, stroke_width=2).set_opacity(0.35)
                           for a, b in zip(inicios[::3], fins[::3])])
        nota2 = legenda("interpolação linear: trajetórias quase retas", fs=34)
        self.play(LaggedStart(*[Create(t) for t in trilhas], lag_ratio=0.08),
                  FadeOut(nota), FadeIn(nota2), run_time=2.6)
        self.wait(1.0)
        destinos = VGroup(*[Dot(p, color=GREEN, radius=0.09) for p in fins])
        self.play(Transform(particulas, destinos), run_time=4.2, rate_func=smooth)
        self.wait(1.6)
        self.play(FadeOut(VGroup(particulas, trilhas, t_ruido, t_dados,
                                 anota_ruido, anota_dados)), run_time=0.9)
        # Exemplo 1D do post: x0=-1, x1=3, t=0,25 -> x_t=0, velocidade 4.
        eixo = NumberLine(x_range=[-2, 4, 1], length=9.6, color=GREY_B,
                          include_numbers=True, font_size=30).move_to(UP * 0.9)
        p0 = Dot(eixo.n2p(-1), color=GREY_B, radius=0.13)
        t_p0 = rotulo("x₀ = −1 (ruído)", cor=GREY_B, fs=30).next_to(p0, UP, buff=0.4)
        p1 = Dot(eixo.n2p(3), color=GREEN, radius=0.13)
        t_p1 = rotulo("x₁ = 3 (dado)", cor=GREEN, fs=30).next_to(p1, UP, buff=0.4)
        nota3 = legenda("exemplo 1D: a velocidade alvo é constante", fs=34)
        self.play(Create(eixo), FadeIn(p0), FadeIn(t_p0), FadeIn(p1), FadeIn(t_p1),
                  FadeOut(nota2), FadeIn(nota3), run_time=2.4)
        self.wait(1.2)
        pt = Dot(eixo.n2p(0), color=YELLOW, radius=0.15)
        t_pt = rotulo("t = 0,25 → xₜ = 0", cor=YELLOW, fs=32).next_to(pt, DOWN, buff=0.55)
        velocidade = Arrow(eixo.n2p(0) + UP * 0.55, eixo.n2p(2.2) + UP * 0.55,
                           color=YELLOW, buff=0.1, stroke_width=7)
        t_vel = rotulo("v = x₁ − x₀ = 4", cor=YELLOW, fs=32)
        t_vel.next_to(velocidade, UP, buff=0.3)
        self.play(FadeIn(pt, scale=0.5), FadeIn(t_pt), run_time=1.4)
        self.wait(0.9)
        anota_vel = rotulo("v constante no caminho reto",
                           cor=GREY_B, fs=25).move_to(LEFT * 1.6 + DOWN * 0.6)
        self.play(GrowArrow(velocidade), FadeIn(t_vel), FadeIn(anota_vel),
                  run_time=1.8)
        self.wait(1.6)
        fecho = legenda("regressão local simples produz transporte global correto",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota3), FadeIn(fecho), run_time=1.2)
        self.wait(3.0)

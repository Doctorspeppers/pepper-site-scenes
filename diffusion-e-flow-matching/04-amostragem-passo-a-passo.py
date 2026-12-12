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



class AmostragemPassoAPasso(Scene):
    def construct(self):
        abertura(self, "Amostragem passo a passo",
                 Text("do ruído puro aos dados: DDPM lento, DDIM com saltos",
                      font_size=32, color=GREY_B))
        rng = np.random.default_rng(41)
        nuvem = VGroup(*[Dot(RIGHT * (4.6 + rng.normal(0, 0.55))
                             + UP * (2.15 + rng.normal(0, 0.45)),
                             color=GREY_B, radius=0.07) for _ in range(60)])
        t_nuvem = rotulo("ruído puro (início)", cor=GREY_B, fs=32)
        t_nuvem.next_to(nuvem, UP, buff=0.35)
        dados = VGroup(*[Dot(RIGHT * (-4.6 + rng.normal(0, 0.5))
                             + UP * (-1.7 + rng.normal(0, 0.4)),
                             color=GREEN, radius=0.07) for _ in range(60)])
        t_dados = rotulo("x₀: dados", cor=GREEN, fs=32).next_to(dados, RIGHT, buff=0.35)
        nota = legenda("amostrar é iterar o passo reverso aprendido")
        self.play(FadeIn(nuvem), FadeIn(t_nuvem), FadeIn(nota), run_time=2.0)
        self.play(FadeIn(dados), FadeIn(t_dados), run_time=1.6)
        self.wait(1.0)

        def caminho(n_passos, tremor, semente):
            r = np.random.default_rng(semente)
            pts = []
            for k in range(n_passos + 1):
                t = k / n_passos
                base = RIGHT * (4.6 - 9.2 * t) + UP * (2.15 - 3.85 * t
                                                        + 0.9 * np.sin(np.pi * t))
                if 0 < k < n_passos:
                    base = base + RIGHT * r.normal(0, tremor) + UP * r.normal(0, tremor)
                pts.append(base)
            return pts

        pts_ddpm = caminho(90, 0.09, 3)
        linha_ddpm = VMobject(fill_opacity=0).set_points_as_corners(pts_ddpm)
        linha_ddpm.set_stroke(BLUE, width=4).set_fill(opacity=0)
        passos_ddpm = VGroup(*[Dot(p, color=BLUE, radius=0.05) for p in pts_ddpm[::3]])
        t_ddpm = rotulo("DDPM: ≈ 1000 passos pequenos", cor=BLUE, fs=32)
        t_ddpm.move_to(UP * 2.95 + LEFT * 1.2)
        nota2 = legenda("cada passo remove um pouco do ruído previsto", fs=34)
        anota_ddpm = rotulo("cada passo usa a rede 1 vez",
                            cor=GREY_B, fs=25).move_to(LEFT * 1.55 + DOWN * 2.2)
        self.play(Create(linha_ddpm), FadeIn(passos_ddpm), FadeIn(t_ddpm),
                  FadeIn(anota_ddpm), FadeOut(nota), FadeIn(nota2), run_time=3.6)
        self.wait(1.6)
        pts_ddim = caminho(7, 0.0, 4)
        linha_ddim = VMobject(fill_opacity=0).set_points_as_corners(pts_ddim)
        linha_ddim.set_stroke(YELLOW, width=6).set_fill(opacity=0)
        saltos = VGroup(*[Dot(p, color=YELLOW, radius=0.11) for p in pts_ddim])
        t_ddim = rotulo("DDIM: ≈ 50 saltos determinísticos", cor=YELLOW, fs=32)
        t_ddim.move_to(DOWN * 0.55 + RIGHT * 1.4)
        nota3 = legenda("o mesmo destino, com passos bem maiores", fs=34)
        self.play(linha_ddpm.animate.set_stroke(opacity=0.35),
                  passos_ddpm.animate.set_opacity(0.35), run_time=1.0)
        anota_ddim = rotulo("determinístico: sem ruído novo", cor=GREY_B, fs=25)
        anota_ddim.next_to(t_ddim, DOWN, buff=0.25)
        self.play(Create(linha_ddim), LaggedStart(*[FadeIn(s, scale=0.5) for s in saltos],
                                                  lag_ratio=0.2),
                  FadeIn(t_ddim), FadeIn(anota_ddim), FadeOut(nota2), FadeIn(nota3),
                  run_time=3.0)
        self.wait(2.8)
        fecho = legenda("menos passos, mesma qualidade: amostragem viável",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota3), FadeIn(fecho), run_time=1.2)
        self.wait(4.2)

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



class ElboCaboDeGuerra(Scene):
    def construct(self):
        abertura(self, "O ELBO como cabo de guerra",
                 Text("reconstrução contra regularização", font_size=32, color=GREY_B))
        larg_par = max(Text(t, font_size=30).width for t in
                       ["reconstrução\ncódigos informativos",
                        "KL para N(0, I)\nespaço sem buracos"]) + 0.7
        esq = caixa("reconstrução\ncódigos informativos", cor=BLUE,
                    largura=larg_par, altura=1.7, fs=30)
        esq.move_to(LEFT * 4.15 + UP * 1.55)
        dir_ = caixa("KL para N(0, I)\nespaço sem buracos", cor=TEAL,
                     largura=larg_par, altura=1.7, fs=30)
        dir_.move_to(RIGHT * 4.15 + UP * 1.55)
        anota_esq = rotulo("quer códigos fiéis ao dado", cor=GREY_B, fs=25)
        anota_esq.next_to(esq, DOWN, buff=0.3)
        anota_dir = rotulo("quer códigos perto da origem", cor=GREY_B, fs=25)
        anota_dir.next_to(dir_, DOWN, buff=0.3)
        corda = Line(esq.get_right() + RIGHT * 0.15, dir_.get_left() + LEFT * 0.15,
                     color=GREY_B, stroke_width=6)
        no = Dot(ORIGIN + UP * 1.55, color=YELLOW, radius=0.17)
        t_no = rotulo("equilíbrio", cor=YELLOW, fs=32).next_to(no, UP, buff=0.35)
        nota = legenda("dois termos puxam o espaço latente em direções opostas")
        self.play(FadeIn(esq, shift=RIGHT * 0.3), FadeIn(anota_esq),
                  FadeIn(nota), run_time=1.6)
        self.wait(0.8)
        self.play(FadeIn(dir_, shift=LEFT * 0.3), FadeIn(anota_dir), run_time=1.6)
        self.play(Create(corda), FadeIn(no), FadeIn(t_no), run_time=1.6)
        self.wait(0.8)
        for desloc in [LEFT * 0.85, RIGHT * 0.7, LEFT * 0.35, RIGHT * 0.15]:
            self.play(no.animate.shift(desloc),
                      t_no.animate.shift(desloc), run_time=0.85)
        self.wait(1.0)
        eq = MathTex(r"\log p_\theta(x) \geq "
                     r"\mathbb{E}_{q_\phi(z|x)}[\log p_\theta(x|z)]"
                     r" - D_{\mathrm{KL}}(q_\phi(z|x) \,\|\, p(z))",
                     color=YELLOW).scale(0.92).to_edge(DOWN, buff=0.35)
        self.play(FadeOut(nota), FadeIn(eq), run_time=1.6)
        self.wait(2.6)
        self.play(FadeOut(VGroup(esq, dir_, corda, no, t_no, anota_esq,
                                 anota_dir)), run_time=0.9)
        # Interpolação suave no latente: 3 -> 8.
        linha = Line(LEFT * 4.6 + UP * 0.4, RIGHT * 4.6 + UP * 0.4,
                     color=GREY_B, stroke_width=4)
        t_linha = rotulo("caminho no espaço latente", cor=GREY_B, fs=30)
        t_linha.next_to(linha, UP, buff=1.55)
        digitos = VGroup()
        for i, (d, op) in enumerate([("3", 1.0), ("3", 0.75), ("8", 0.55),
                                     ("8", 0.8), ("8", 1.0)]):
            caixa_d = RoundedRectangle(corner_radius=0.15, width=1.25, height=1.55,
                                       color=TEAL, fill_color=TEAL, fill_opacity=0.12,
                                       stroke_width=3)
            texto_d = rotulo(d, cor=WHITE, fs=64).set_opacity(op)
            digitos.add(VGroup(caixa_d, texto_d.move_to(caixa_d.get_center()))
                        .move_to(RIGHT * (-4.6 + i * 2.3) + UP * 0.4))
        nota2 = legenda("interpolar entre dois dígitos gera transição suave", fs=34)
        self.play(Create(linha), FadeIn(t_linha), FadeOut(eq), FadeIn(nota2), run_time=1.8)
        anota_dig = rotulo("cada passo: um z decodificado",
                           cor=GREY_B, fs=25).move_to(DOWN * 0.85)
        self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.25) for d in digitos],
                              lag_ratio=0.35), FadeIn(anota_dig), run_time=3.0)
        self.wait(1.8)
        fecho = legenda("o equilíbrio do ELBO é o que torna o latente navegável",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota2), FadeIn(fecho), run_time=1.2)
        self.wait(3.0)

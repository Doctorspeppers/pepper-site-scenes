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



class MoeERoteador(Scene):
    def construct(self):
        abertura(self, "MoE e o roteador",
                 Text("capacidade esparsa: 2 de 8 especialistas por token",
                      font_size=32, color=GREY_B))
        token = VGroup(Circle(radius=0.48, color=YELLOW, fill_color=YELLOW,
                              fill_opacity=0.9, stroke_width=2),
                       rotulo("x", cor=BLACK, fs=34))
        token[1].move_to(token[0].get_center())
        token.move_to(LEFT * 5.6 + UP * 0.6)
        t_token = rotulo("token", cor=YELLOW, fs=32).next_to(token, DOWN, buff=0.3)
        roteador = caixa("roteador", cor=BLUE, largura=2.5, altura=1.15, fs=34)
        roteador.move_to(LEFT * 2.7 + UP * 0.6)
        seta_in = Arrow(token.get_right(), roteador.get_left(), color=YELLOW,
                        buff=0.25, stroke_width=6)
        especialistas = VGroup()
        for i in range(8):
            coluna, linha = divmod(i, 4)
            especialistas.add(caixa(f"E{i + 1}", cor=GREY_B, largura=1.7, altura=0.85,
                                    fs=32).move_to(RIGHT * (1.7 + coluna * 2.6)
                                                   + UP * (2.15 - linha * 1.25)))
        t_esp = rotulo("8 especialistas", cor=GREY_B, fs=32)
        t_esp.next_to(especialistas, UP, buff=0.35)
        anota_rot = rotulo("pontua os 8 especialistas", cor=GREY_B, fs=25)
        anota_rot.next_to(roteador, DOWN, buff=0.3)
        anota_esp = rotulo("só 2 calculam por token", cor=GREY_B, fs=25)
        anota_esp.next_to(especialistas, DOWN, buff=0.35)
        nota = legenda("cada token ativa só os especialistas mais relevantes")
        self.play(FadeIn(token), FadeIn(t_token), GrowArrow(seta_in),
                  FadeIn(roteador), FadeIn(anota_rot), FadeIn(nota), run_time=2.2)
        self.wait(0.9)
        self.play(LaggedStart(*[FadeIn(e) for e in especialistas], lag_ratio=0.12),
                  FadeIn(t_esp), FadeIn(anota_esp), run_time=2.4)
        self.wait(1.0)

        def rotas(indices, cor):
            grupo = VGroup()
            for idx in indices:
                # 2ª coluna: seta nasce da caixa da 1ª coluna (não cruza irmã).
                origem = (roteador.get_right() if idx < 4
                          else especialistas[idx - 4].get_right())
                grupo.add(Arrow(origem, especialistas[idx].get_left(),
                                color=cor, buff=0.1, stroke_width=6))
            return grupo

        def acende(indices, cor):
            anims = []
            for i, e in enumerate(especialistas):
                alvo = caixa(f"E{i + 1}", cor=cor if i in indices else GREY_B,
                             largura=1.7, altura=0.85, fs=32,
                             preenchimento=0.45 if i in indices else 0.12)
                alvo.move_to(e.get_center())
                anims.append(Transform(e, alvo))
            return anims

        r1 = rotas([1, 5], GREEN)
        nota2 = legenda("top-2: este token vai para E2 e E6", fs=34)
        self.play(LaggedStart(*[GrowArrow(a) for a in r1], lag_ratio=0.3),
                  *acende([1, 5], GREEN), FadeOut(nota), FadeIn(nota2), run_time=2.4)
        self.wait(2.4)
        r2 = rotas([2, 4], TEAL)
        nota3 = legenda("o próximo token pode tomar outro caminho: E3 e E5", fs=34)
        self.play(Transform(r1, r2), *acende([2, 4], TEAL),
                  FadeOut(nota2), FadeIn(nota3), run_time=2.4)
        self.wait(1.6)
        fecho = legenda("Mixtral: 46,7B no total, só ≈ 12,9B ativos por token",
                        cor=GREEN, fs=34)
        self.play(FadeOut(nota3), FadeIn(fecho), run_time=1.2)
        self.wait(4.6)

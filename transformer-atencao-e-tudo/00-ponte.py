"""Cena de ponte da série Arquiteturas de Aprendizado (ver scenes/GUIA-DE-CENAS.md).
Conecta o post anterior a este: recapitula onde paramos e anuncia a
pergunta deste post. Cabeçalho copiado de scenes/_template.py."""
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


def caixa(texto, cor=BLUE, w=2.8, h=0.85, fs=30):
    t = Text(texto, font_size=fs)
    # Helper nativo: SurroundingRectangle com buff=0.35 (margem interna
    # mínima da série); stretch_to_fit_* uniformiza os blocos do diagrama
    # sem o texto encostar nem vazar (largura = maior texto + 0.7).
    largura = max(w, t.width + 0.7)
    r = SurroundingRectangle(t, buff=0.35, corner_radius=0.14, color=cor,
                             fill_color=cor, fill_opacity=0.16, stroke_width=3)
    r.stretch_to_fit_width(largura)
    r.stretch_to_fit_height(max(h, t.height + 0.7))
    t.move_to(r.get_center())
    return VGroup(r, t)


def anotacao(texto, pos):
    """Explicação curta do papel do elemento: fonte 25, fora de setas."""
    return Text(texto, font_size=25, color=GREY_B).move_to(pos)



class PonteAtencaoTransformer(Scene):
    def construct(self):
        abertura(self, "Ponte: atenção → Transformer",
                 Text("onde paramos, e a pergunta de hoje",
                      font_size=32, color=GREY_B))
        # Recapitulacao: tres blocos uniformes do post anterior, com
        # respiro de 0.35 entre bordas e anotacao curta sob cada um.
        rotulo = Text("Onde paramos", font_size=30, color=GREY_B).move_to([0, 3.0, 0])
        dados = [('alinhamento', 'quem olha para quem', YELLOW), ('pesos suaves', 'busca suave', TEAL), ('contexto na hora', 'vetor sob demanda', GREEN)]
        # Blocos uniformes: largura do maior texto + margem, fileira com
        # arrange(buff=0.35) (respiro mínimo entre bordas).
        largura_blocos = max(Text(nome, font_size=28).width
                             for nome, _, _ in dados) + 0.7
        blocos = VGroup(*[caixa(nome, cor=cor, w=largura_blocos, h=0.95, fs=28)
                          for nome, _, cor in dados])
        blocos.arrange(RIGHT, buff=0.35).move_to([0, 1.95, 0])
        notas = VGroup(*[anotacao(papel, [bloco.get_center()[0], 1.05, 0])
                         for bloco, (_, papel, _) in zip(blocos, dados)])
        self.play(FadeIn(rotulo),
                  LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in blocos],
                              lag_ratio=0.35),
                  run_time=1.6)
        self.play(FadeIn(notas), run_time=0.9)
        self.wait(1.2)
        # A limitacao que motiva este post, em faixa propria.
        limite = Text("Mas a RNN ainda lê palavra por palavra", font_size=30, color=YELLOW).move_to([0, 0.05, 0])
        self.play(FadeIn(limite, shift=UP * 0.2), run_time=0.9)
        self.wait(1.0)
        # A pergunta deste post, em caixa larga centrada.
        pergunta = caixa("E se atenção bastasse, sem recorrência?", cor=BLUE, w=8.6, h=1.15, fs=32)
        pergunta.move_to([0, -1.75, 0])
        seta = Arrow([0, -0.42, 0], [0, -1.05, 0], color=WHITE, buff=0.08,
                     stroke_width=6)
        self.play(GrowArrow(seta), FadeIn(pergunta, shift=UP * 0.2), run_time=1.2)
        fecho = anotacao("Transformer: atenção é tudo que você precisa", [0, -2.78, 0])
        self.play(FadeIn(fecho), run_time=0.8)
        self.wait(1.6)

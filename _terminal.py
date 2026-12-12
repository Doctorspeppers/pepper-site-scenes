"""Componente de terminal reutilizável das cenas (recriado 2026-12-11;
o original se perdeu com a VPS antiga).

Como o render recebe só o sceneCode, copie as funções `terminal()` e
`_janela_terminal()` para o arquivo da cena (ou cole este arquivo
inteiro e adicione a sua Scene). Uso:

    terminal(self, "nmap -sV pepper.dev.br", [
        "PORT    STATE SERVICE VERSION",
        "80/tcp  open  http    nginx",
        "443/tcp open  https   nginx",
    ])

Guardrails: fonte mono 28 (legível em 1080p), margem interna de 0.45
da borda da janela, linhas que não cabem são reduzidas para caber
(scale_to_fit_width), nada vaza da janela.
"""
from manim import *
import numpy as np

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60

FONTE_MONO = "DejaVu Sans Mono"
COR_FUNDO = "#0d1117"
COR_BARRA = "#161b22"
COR_BORDA = "#30363d"
COR_PROMPT = "#3fb950"
COR_COMANDO = "#e6edf3"
COR_SAIDA = "#8b949e"
COR_CURSOR = "#3fb950"


def _linha(texto, cor, fs=28):
    return Text(texto, font=FONTE_MONO, font_size=fs, color=cor)


def _janela_terminal(titulo, largura, altura):
    """Janela + barra de título + três pontinhos. Retorna (grupo, topo_y)
    onde topo_y é o y da primeira linha de conteúdo."""
    janela = RoundedRectangle(
        corner_radius=0.18, width=largura, height=altura,
        color=COR_BORDA, fill_color=COR_FUNDO, fill_opacity=1,
        stroke_width=2,
    )
    barra_h = 0.55
    barra = RoundedRectangle(
        corner_radius=0.18, width=largura, height=barra_h,
        color=COR_BORDA, fill_color=COR_BARRA, fill_opacity=1,
        stroke_width=2,
    )
    barra.move_to(janela.get_top() + DOWN * (barra_h / 2))
    # cobre os cantos inferiores arredondados da barra
    tampa = Rectangle(
        width=largura - 0.04, height=0.2,
        fill_color=COR_BARRA, fill_opacity=1, stroke_width=0,
    ).move_to(barra.get_bottom() + UP * 0.1)
    pontos = VGroup(*[
        Dot(radius=0.09, color=c)
        for c in ["#ff5f57", "#febc2e", "#28c840"]
    ]).arrange(RIGHT, buff=0.18)
    pontos.move_to(barra.get_left() + RIGHT * 0.65)
    titulo_t = Text(titulo, font=FONTE_MONO, font_size=24, color=COR_SAIDA)
    titulo_t.move_to(barra.get_center())
    grupo = VGroup(janela, barra, tampa, pontos, titulo_t)
    topo_y = janela.get_top()[1] - barra_h - 0.55
    return grupo, topo_y


def terminal(scene, comando, saida, prompt="pepper@sprawl:~$",
             titulo="terminal — zsh", largura=11.6, altura=5.7,
             centro=ORIGIN, espera_final=1.2):
    """Anima: janela entra, comando é digitado, saída linha a linha,
    cursor piscando no prompt seguinte. Retorna o VGroup da janela."""
    grupo, topo_y = _janela_terminal(titulo, largura, altura)
    grupo.move_to(centro)
    # recalcula topo após mover
    topo_y += centro[1]
    margem_x = centro[0] - largura / 2 + 0.45
    largura_util = largura - 0.9
    dy = 0.52

    scene.play(FadeIn(grupo, shift=UP * 0.25), run_time=0.7)

    # prompt + comando digitado
    p = _linha(prompt + " ", COR_PROMPT)
    p.move_to([margem_x + p.width / 2, topo_y, 0])
    cmd = _linha(comando, COR_COMANDO)
    if cmd.width > largura_util - p.width:
        cmd.scale_to_fit_width(largura_util - p.width)
    cmd.next_to(p, RIGHT, buff=0.18)
    cmd.set_y(topo_y)
    scene.play(FadeIn(p), run_time=0.3)
    scene.play(AddTextLetterByLetter(cmd), run_time=max(0.8, len(comando) * 0.045))
    scene.wait(0.35)

    # saída linha a linha
    y = topo_y - dy
    for linha in saida:
        t = _linha(linha if linha else " ", COR_SAIDA)
        if t.width > largura_util:
            t.scale_to_fit_width(largura_util)
        t.move_to([margem_x + t.width / 2, y, 0])
        scene.play(FadeIn(t, shift=RIGHT * 0.12), run_time=0.28)
        y -= dy

    # prompt seguinte + cursor piscando
    p2 = _linha(prompt + " ", COR_PROMPT)
    p2.move_to([margem_x + p2.width / 2, y, 0])
    cursor = Rectangle(width=0.16, height=0.34, fill_color=COR_CURSOR,
                       fill_opacity=1, stroke_width=0)
    cursor.next_to(p2, RIGHT, buff=0.08)
    cursor.set_y(y)
    scene.play(FadeIn(p2), FadeIn(cursor), run_time=0.3)
    for _ in range(2):
        scene.play(FadeOut(cursor), run_time=0.35)
        scene.play(FadeIn(cursor), run_time=0.35)
    scene.wait(espera_final)
    return grupo


def abertura(scene, titulo, subtitulo=None):
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)


class TerminalDemo(Scene):
    def construct(self):
        abertura(self, "O terminal",
                 Text("componente reutilizável das cenas",
                      font_size=32, color=GREY_B))
        terminal(self, "nmap -sV pepper.dev.br", [
            "Starting Nmap 7.95 ( https://nmap.org )",
            "Nmap scan report for pepper.dev.br",
            "PORT    STATE SERVICE VERSION",
            "80/tcp  open  http    nginx",
            "443/tcp open  https   nginx",
            "Nmap done: 1 IP address scanned in 2.31 seconds",
        ], espera_final=0.6)
        self.wait(0.8)
        self.play(FadeOut(*self.mobjects), run_time=0.6)
        terminal(self, "curl -I https://pepper.dev.br", [
            "HTTP/2 200",
            "server: nginx",
            "content-type: text/html; charset=utf-8",
            "strict-transport-security: max-age=31536000",
        ])

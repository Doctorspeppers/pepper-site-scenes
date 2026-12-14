"""Programar com cabos e chaves — frente História (Quem construiu isto), sépia/dourado.
Cabeçalho e helpers P0 copiados de scenes/_template.py."""
"""Template de cena da série. Copie o cabeçalho para cada arquivo de cena
(o render recebe só o sceneCode, sem imports locais).
Checklist completo em scenes/GUIA-DE-CENAS.md."""
from manim import *
import numpy as np

# Guardrail: 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60


def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo.
    Em ThreeDScene, fixe o grupo no frame e remova após o FadeOut
    (ver 04-a-paisagem-do-custo.py)."""
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)

def caixa(texto, cor=BLUE, w=2.8, h=0.85, fs=30):
    """Caixa com margem interna mínima de 0.35 por lado: a caixa cresce
    com o texto, o texto nunca encosta nem vaza (feedback 2026-12-11)."""
    t = Text(texto, font_size=fs)
    w = max(w, t.width + 0.7)
    h = max(h, t.height + 0.36)
    r = RoundedRectangle(corner_radius=0.14, width=w, height=h, color=cor,
                         fill_color=cor, fill_opacity=0.16, stroke_width=3)
    t.move_to(r.get_center())
    return VGroup(r, t)


def chip(texto, cor=BLUE, fs=30):
    t = Text(texto, font_size=fs)
    r = RoundedRectangle(corner_radius=0.12, width=max(1.0, t.width + 0.7),
                         height=max(0.66, t.height + 0.36), color=cor,
                         fill_color=cor, fill_opacity=0.18, stroke_width=3)
    t.move_to(r.get_center())
    return VGroup(r, t)


# --- Helpers P0 (inspirados no 3Blue1Brown, código nosso; ver
# ANALISE-3B1B.md). Copiar junto com o cabeçalho para cada cena. ---

def valor_cor(v, vmax=1.0):
    """Número -> cor: positivo azul, negativo vermelho, perto de zero
    quase branco; intensidade = magnitude (teto em vmax)."""
    t = min(abs(v) / vmax, 1.0) if vmax else 0.0
    base = BLUE if v >= 0 else RED
    return interpolate_color(WHITE, base, 0.25 + 0.75 * t)


def _ponto_na_borda(obj, direcao):
    """Ponto onde o raio centro+direcao sai da caixa envolvente de obj."""
    c = obj.get_center()
    dx, dy = direcao[0], direcao[1]
    ts = []
    if abs(dx) > 1e-6:
        ts.append((obj.width / 2) / abs(dx))
    if abs(dy) > 1e-6:
        ts.append((obj.height / 2) / abs(dy))
    return c + direcao * (min(ts) if ts else 0)


def seta_entre(a, b, rotulo=None, cor=GREY_B, fs=26):
    """Seta da borda de a até a borda de b (respiro 0.08 nas pontas,
    comprimento visível) com rótulo fora da linha, deslocado na
    perpendicular para cima. Devolve VGroup(seta[, rótulo])."""
    ca, cb = a.get_center(), b.get_center()
    d = cb - ca
    norma = np.linalg.norm(d[:2])
    direcao = d / norma if norma > 1e-6 else RIGHT
    inicio = _ponto_na_borda(a, direcao) + direcao * 0.08
    fim = _ponto_na_borda(b, -direcao) - direcao * 0.08
    seta = Arrow(inicio, fim, buff=0, color=cor, stroke_width=4,
                 max_tip_length_to_length_ratio=0.18)
    grupo = VGroup(seta)
    if rotulo is not None:
        t = Text(rotulo, font_size=fs, color=cor)
        perp = np.array([-direcao[1], direcao[0], 0.0])
        if perp[1] < 0:
            perp = -perp
        meio = (inicio + fim) / 2
        t.move_to(meio + perp * (t.height / 2 + 0.15))
        grupo.add(t)
    return grupo


def _esticar_fundo(item, largura=None, altura=None):
    """Uniformiza sem distorcer o texto: numa caixa()/chip() (VGroup
    fundo+texto) só o fundo estica e o texto recentra; objeto simples
    escala proporcionalmente."""
    if isinstance(item, VGroup) and len(item.submobjects) >= 2:
        fundo = item.submobjects[0]
        if largura is not None:
            fundo.stretch_to_fit_width(largura)
        if altura is not None:
            fundo.stretch_to_fit_height(altura)
        for resto in item.submobjects[1:]:
            resto.move_to(fundo.get_center())
    elif largura is not None:
        item.scale(largura / item.width)
    elif altura is not None:
        item.scale(altura / item.height)


def coluna(itens, buff=0.25):
    """Blocos empilhados com respiro >=0.25 e todos da mesma largura
    (a do maior bloco) — regra 'blocos do mesmo tamanho' num passo."""
    itens = list(itens)
    largura = max(i.width for i in itens)
    for i in itens:
        if i.width < largura - 1e-6:
            _esticar_fundo(i, largura=largura)
    return VGroup(*itens).arrange(DOWN, buff=buff)


def fileira(itens, buff=0.25):
    """Blocos lado a lado com respiro >=0.25 e todos da mesma altura."""
    itens = list(itens)
    altura = max(i.height for i in itens)
    for i in itens:
        if i.height < altura - 1e-6:
            _esticar_fundo(i, altura=altura)
    return VGroup(*itens).arrange(RIGHT, buff=buff)


def destaque(obj, cor=YELLOW, buff=0.18):
    """Destaque com teto: moldura entra, pulsa uma vez e sai; nunca
    cobre o diagrama. Amarelo é só para o foco do beat (um por vez).
    Uso: self.play(destaque(bloco))"""
    moldura = SurroundingRectangle(obj, buff=buff, color=cor,
                                   stroke_width=4, corner_radius=0.12)
    return Succession(
        Create(moldura, run_time=0.35),
        moldura.animate.set_stroke(width=7),
        moldura.animate.set_stroke(width=4),
        FadeOut(moldura, run_time=0.35),
    )


def cascata(grupo, anim=FadeIn, lag=None, run_time=1.2, **kw):
    """Entrada em cascata padronizada: lag proporcional ao tamanho do
    grupo (grupos grandes cascateiam suave, sem arrastar)."""
    itens = list(grupo.submobjects) if isinstance(grupo, VGroup) else list(grupo)
    if lag is None:
        lag = min(0.15, 1.0 / max(len(itens), 1))
    return LaggedStart(*[anim(i, **kw) for i in itens],
                       lag_ratio=lag, run_time=run_time)


def trocar_texto(scene, antigo, novo_texto, fs=None, cor=None, run_time=0.6):
    """Troca um texto por outro na mesma posição (FadeOut+FadeIn, nunca
    Transform entre textos) e DEVOLVE a referência nova:
    leg = trocar_texto(self, leg, 'novo texto')."""
    if fs is None:
        fs = getattr(antigo, "font_size", 30) if antigo is not None else 30
    if cor is None and antigo is not None:
        cor = antigo.get_color()
    novo = Text(novo_texto, font_size=fs, color=cor or WHITE)
    if novo.width > 12.4:
        novo.scale_to_fit_width(12.4)
    if antigo is None:
        scene.play(FadeIn(novo, shift=UP * 0.15), run_time=run_time)
        return novo
    novo.move_to(antigo.get_center())
    scene.play(AnimationGroup(FadeOut(antigo, shift=UP * 0.15),
                              FadeIn(novo, shift=UP * 0.15),
                              lag_ratio=0.35),
               run_time=run_time)
    return novo


def anotacao(texto):
    """Explicação curta do papel de um elemento (não só o nome):
    font 25, GREY_B, posicionar ao lado com next_to, fora de setas."""
    return Text(texto, font_size=25, color=GREY_B)



DOURO = ManimColor('#E3B341')
SEPIA = ManimColor('#C89B6A')



class ProgramarCabos(Scene):
    def construct(self):
        # Lógica mostrada: o programa É a fiação. Mesmo valor de entrada,
        # cabo numa unidade soma, cabo noutra subtrai; chave muda o valor;
        # fluxo desenhado no papel vira caminho do sinal; problema novo =
        # desplugar, religar, depurar; trajetória pronta antes do projétil.
        abertura(self, "Programar com cabos e chaves", Text("1946", font_size=32, color=GREY_B))
        entrada = caixa("entrada", cor=SEPIA, w=2.3, fs=28).move_to([-4.9, 0.6, 0])
        soma = caixa("soma", cor=DOURO, w=2.3, fs=28).move_to([-0.6, 2.15, 0])
        subtrai = caixa("subtrai", cor=TEAL, w=2.3, fs=28).move_to([-0.6, -1.15, 0])
        subtrai.set_opacity(0.35)
        saida = caixa("saída", cor=GREEN, w=2.3, fs=28).move_to([3.9, 0.6, 0])
        valor_in = Text("8", font_size=44, color=WHITE).move_to([-4.9, -0.55, 0])
        valor_chave = Text("+ 3", font_size=36, color=DOURO).move_to([-0.6, 1.25, 0])
        valor_out = Text("?", font_size=48, color=GREY_B).move_to([3.9, -0.55, 0])
        sem_ling = VGroup(caixa("linguagem", cor=GREY_B, w=2.6, fs=28),
                          Text("✕", font_size=44, color=RED))
        sem_ling[1].move_to(sem_ling[0].get_center() + RIGHT * 1.85)
        sem_ling.move_to([-4.9, 2.6, 0])
        self.play(FadeIn(entrada), FadeIn(soma), FadeIn(subtrai),
                  FadeIn(saida), FadeIn(valor_in), FadeIn(sem_ling),
                  run_time=1.0)                                          # 3.4
        self.play(FadeOut(sem_ling), FadeIn(valor_chave), FadeIn(valor_out),
                  run_time=0.6)                                          # 4.3

        def cabo(a, b, cor=DOURO):
            pa, pb = a.get_center(), b.get_center()
            return CubicBezier(pa + RIGHT * 1.15, pa + RIGHT * 2.2,
                               pb + LEFT * 2.2, pb + LEFT * 1.15,
                               color=cor, stroke_width=6)

        cabo1 = cabo(entrada, soma)
        cabo2 = cabo(soma, saida)
        self.play(Create(cabo1), Create(cabo2), run_time=1.0)            # 5.7
        pulso = Dot(cabo1.get_start(), color=YELLOW, radius=0.16)
        self.play(FadeIn(pulso), MoveAlongPath(pulso, cabo1), run_time=0.7)   # 6.6
        self.play(destaque(soma, cor=DOURO), run_time=0.6)               # 7.4
        self.play(MoveAlongPath(pulso, cabo2), run_time=0.7)             # 8.3
        resultado = Text("11", font_size=48, color=GREEN).move_to(valor_out.get_center())
        self.play(FadeOut(valor_out), FadeIn(resultado), FadeOut(pulso),
                  run_time=0.5)                                          # 9.0
        # Chaves: virar a chave muda o valor que entra na soma (3 -> 4).
        chaves = VGroup()
        for i in range(4):
            base = Dot([-2.1 + i * 1.0, -2.75, 0], color=SEPIA, radius=0.09)
            alavanca = Line(base.get_center(), base.get_center() + UP * 0.45,
                            color=WHITE, stroke_width=5)
            chaves.add(VGroup(base, alavanca))
        rot_chaves = Text("chaves", font_size=28, color=SEPIA).move_to([-4.9, -2.75, 0])
        self.play(FadeIn(chaves), FadeIn(rot_chaves), run_time=0.6)      # 9.8
        novo_chave = Text("+ 4", font_size=36, color=DOURO).move_to(valor_chave.get_center())
        self.play(*[Rotate(c[1], angle=-0.75, about_point=c[0].get_center())
                    for c in chaves],
                  FadeOut(valor_chave), FadeIn(novo_chave), run_time=0.8)  # 10.8
        valor_chave = novo_chave
        pulso = Dot(cabo1.get_start(), color=YELLOW, radius=0.16)
        self.play(FadeIn(pulso), MoveAlongPath(pulso, cabo1), run_time=0.6)   # 11.5
        self.play(MoveAlongPath(pulso, cabo2), run_time=0.6)             # 12.2
        resultado2 = Text("12", font_size=48, color=GREEN).move_to(resultado.get_center())
        self.play(FadeOut(resultado), FadeIn(resultado2), FadeOut(pulso),
                  run_time=0.5)                                          # 12.8
        resultado = resultado2
        # Fluxo no papel antes de tocar na máquina: caixas e setas desenhadas
        # à esquerda; depois o sinal percorre exatamente esse caminho.
        papel = RoundedRectangle(corner_radius=0.08, width=6.6, height=1.35,
                                 color=GREY_B, fill_color=WHITE, fill_opacity=0.08,
                                 stroke_width=3).move_to([-2.95, -2.85, 0])
        fluxo = VGroup(caixa("8", cor=SEPIA, w=1.5, fs=28).move_to([-5.15, -2.85, 0]),
                       caixa("+ 4", cor=DOURO, w=1.5, fs=28).move_to([-2.95, -2.85, 0]),
                       caixa("12", cor=GREEN, w=1.5, fs=28).move_to([-0.75, -2.85, 0]))
        setas_fluxo = VGroup(seta_entre(fluxo[0], fluxo[1], cor=GREY_B),
                             seta_entre(fluxo[1], fluxo[2], cor=GREY_B))
        rot_papel = Text("papel", font_size=28, color=GREY_B).move_to([-6.05, -1.95, 0])
        self.play(FadeOut(valor_in), FadeOut(chaves), FadeOut(rot_chaves),
                  FadeIn(papel), FadeIn(rot_papel), run_time=0.7)        # 13.7
        self.play(cascata(fluxo), Create(setas_fluxo), run_time=1.2)     # 15.2
        pulso = Dot(cabo1.get_start(), color=YELLOW, radius=0.16)
        self.play(FadeIn(pulso), MoveAlongPath(pulso, cabo1),
                  destaque(fluxo[1], cor=DOURO), run_time=0.8)           # 16.2
        self.play(MoveAlongPath(pulso, cabo2),
                  destaque(fluxo[2], cor=GREEN), run_time=0.8)           # 17.2
        self.play(FadeOut(pulso), run_time=0.3)                          # 17.6
        # Problema novo: desplugar tudo, dias passam, religar noutra unidade.
        # O mesmo 8, com cabo no "subtrai", vira 8 - 4 = 4: a fiação decide.
        dias = VGroup(*[chip(f"dia {i}", cor=SEPIA, fs=26) for i in (1, 2, 3)])
        dias.arrange(RIGHT, buff=0.35).move_to([4.15, -2.85, 0])
        rot_novo = Text("problema novo", font_size=28, color=RED).move_to([1.6, 3.15, 0])
        self.play(FadeOut(cabo1), FadeOut(cabo2), FadeIn(rot_novo),
                  run_time=0.8)                                          # 18.6
        self.play(cascata(dias), run_time=1.2)                           # 20.1
        cabo3 = cabo(entrada, subtrai, cor=TEAL)
        cabo4 = cabo(subtrai, saida, cor=TEAL)
        sinal_chave = Text("− 4", font_size=36, color=TEAL).move_to([-0.6, -2.05, 0])
        # O fluxo no papel também muda: problema novo, lógica nova.
        fluxo_novo = VGroup(caixa("− 4", cor=TEAL, w=1.5, fs=28).move_to([-2.95, -2.85, 0]),
                            caixa("4", cor=GREEN, w=1.5, fs=28).move_to([-0.75, -2.85, 0]))
        self.play(Create(cabo3), Create(cabo4), FadeIn(sinal_chave),
                  FadeOut(valor_chave), subtrai.animate.set_opacity(1),
                  soma.animate.set_opacity(0.35),
                  FadeOut(fluxo[1]), FadeOut(fluxo[2]), FadeIn(fluxo_novo),
                  run_time=1.1)                    # 21.5
        # Depuração: primeira tentativa sai errada, confere o fluxo, corrige.
        pulso = Dot(cabo3.get_start(), color=YELLOW, radius=0.16)
        errado = Text("13", font_size=48, color=RED).move_to(resultado.get_center())
        self.play(FadeIn(pulso), MoveAlongPath(pulso, cabo3), run_time=0.7)   # 22.3
        self.play(MoveAlongPath(pulso, cabo4), FadeOut(resultado),
                  FadeIn(errado), run_time=0.7)                          # 23.2
        rot_depurar = Text("depurar", font_size=28, color=RED).move_to([3.9, -1.55, 0])
        self.play(FadeIn(rot_depurar), destaque(subtrai, cor=RED),
                  FadeOut(pulso), run_time=0.8)                          # 24.3
        certo = Text("4", font_size=48, color=GREEN).move_to(errado.get_center())
        pulso = Dot(cabo3.get_start(), color=YELLOW, radius=0.16)
        self.play(FadeIn(pulso), MoveAlongPath(pulso, cabo3), run_time=0.6)   # 25.0
        self.play(MoveAlongPath(pulso, cabo4), FadeOut(errado),
                  FadeIn(certo), FadeOut(rot_depurar), run_time=0.7)     # 25.9
        # Inauguração: Betty e Jean ligam o programa da trajetória; o cálculo
        # termina (tabela pronta) antes de o projétil pousar.
        cena_unidades = VGroup(entrada, soma, subtrai, saida, cabo3, cabo4,
                               sinal_chave, certo, papel, fluxo, fluxo_novo, setas_fluxo,
                               rot_papel, dias, rot_novo, pulso)
        nomes = VGroup(chip("Betty Snyder", cor=DOURO, fs=28),
                       chip("Jean Jennings", cor=TEAL, fs=28))
        nomes.arrange(RIGHT, buff=0.5).move_to([0, 2.85, 0])
        solo = Line([-6.1, -1.9, 0], [6.1, -1.9, 0], color=SEPIA, stroke_width=4)
        arco = ParametricFunction(
            lambda t: np.array([-5.4 + 10.8 * t, -1.9 + 3.4 * 4 * t * (1 - t), 0]),
            t_range=[0, 1], color=DOURO, stroke_width=5)
        self.play(FadeOut(cena_unidades), FadeIn(nomes), Create(solo),
                  run_time=0.9)                                          # 27.0
        self.play(Create(arco), run_time=0.8)                            # 27.9
        pronto = VGroup(Text("tabela pronta", font_size=30, color=GREEN),
                        Text("✓", font_size=40, color=GREEN))
        pronto.arrange(RIGHT, buff=0.3).move_to([3.6, 1.55, 0])
        proj = Dot([-5.4, -1.9, 0], color=TEAL, radius=0.15)
        self.play(FadeIn(pronto), FadeIn(proj), run_time=0.6)            # 28.7
        self.play(MoveAlongPath(proj, arco), run_time=2.4)
        # A tabela segue sendo preenchida: outros ângulos, outros voos,
        # sempre prontos antes do pouso.
        linhas_tab = VGroup(*[chip(f"{a}° ✓", cor=GREEN, fs=26)
                              for a in (30, 45, 60)])
        linhas_tab.arrange(RIGHT, buff=0.45).move_to([0, -2.85, 0])
        self.play(cascata(linhas_tab), run_time=1.0)
        arco2 = ParametricFunction(
            lambda t: np.array([-5.4 + 8.6 * t, -1.9 + 2.4 * 4 * t * (1 - t), 0]),
            t_range=[0, 1], color=TEAL, stroke_width=5)
        proj2 = Dot([-5.4, -1.9, 0], color=TEAL, radius=0.15)
        self.play(Create(arco2), FadeIn(proj2), run_time=0.6)
        self.play(MoveAlongPath(proj2, arco2), run_time=1.6)
        self.play(destaque(pronto, cor=GREEN), run_time=1.0)
        self.play(destaque(nomes[0], cor=DOURO), run_time=0.9)
        self.play(destaque(nomes[1], cor=TEAL), run_time=0.9)
        self.wait(0.9)

"""O apagamento e o resgate — frente História (Quem construiu isto), sépia/dourado.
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



class ApagamentoResgate(Scene):
    def construct(self):
        # Lógica mostrada: mesa da inauguração com seis cadeiras vazias e os
        # nomes fora; a historiadora reencontra os nomes apagados um a um;
        # eles entram na moldura de 1997; a máquina gigante encolhe até
        # virar chip no Vale do Silício, com trilhas se espalhando.
        abertura(self, "O apagamento e o resgate", Text("1946–1997", font_size=32, color=GREY_B))
        nomes_lista = ["Kay McNulty", "Jean Jennings", "Betty Snyder",
                       "Marlyn Wescoff", "Frances Bilas", "Ruth Lichterman"]
        # Mesa de jantar vista de cima: tampo, pratos e seis cadeiras vazias.
        mesa = RoundedRectangle(corner_radius=0.3, width=7.6, height=2.6,
                                color=SEPIA, fill_color=SEPIA, fill_opacity=0.12,
                                stroke_width=3).move_to([0.6, 0.35, 0])
        cadeiras = VGroup()
        pratos = VGroup()
        for i in range(6):
            x = -2.55 + i * 1.27
            cima = i % 2 == 0
            y_cad = 2.15 if cima else -1.45
            y_prato = 1.15 if cima else -0.45
            cadeiras.add(RoundedRectangle(corner_radius=0.1, width=0.95, height=0.7,
                                          color=GREY_B, stroke_width=3).move_to([x, y_cad, 0]))
            pratos.add(Circle(radius=0.3, color=GREY_B, stroke_width=3).move_to([x, y_prato, 0]))
        rot_1946 = Text("1946 · inauguração", font_size=30, color=DOURO).move_to([0.6, 3.15, 0])
        self.play(FadeIn(mesa), cascata(cadeiras), cascata(pratos),
                  FadeIn(rot_1946), run_time=1.6)                        # 3.7
        # Os seis nomes aparecem fora da mesa, apagados, e somem: não foram
        # convidadas.
        nomes_fora = VGroup(*[Text(n, font_size=26, color=GREY_D) for n in nomes_lista])
        nomes_fora.arrange(DOWN, buff=0.28).move_to([-5.15, 0.35, 0])
        if nomes_fora.width > 2.9:
            nomes_fora.scale_to_fit_width(2.9)
        porta = Line([-3.55, -2.2, 0], [-3.55, 2.9, 0], color=RED, stroke_width=4)
        self.play(cascata(nomes_fora), Create(porta), run_time=1.8)      # 5.5
        self.play(nomes_fora.animate.set_opacity(0.4), run_time=1.6)    # 7.1
        self.wait(0.6)                                                   # 7.7
        # Resgate: lupa da historiadora passa sobre os nomes e cada um volta
        # a acender; o ano marca a virada.
        cena_mesa = VGroup(mesa, cadeiras, pratos, rot_1946, porta)
        rot_kathy = Text("Kathy Kleiman · 1980s", font_size=30,
                         color=TEAL).move_to([0.4, 3.15, 0])
        lupa = VGroup(Circle(radius=0.75, color=TEAL, stroke_width=5),
                      Line([0.55, -0.55, 0], [1.25, -1.25, 0],
                           color=TEAL, stroke_width=7))
        lupa.move_to([0.8, 2.1, 0])
        self.play(FadeOut(cena_mesa), FadeIn(rot_kathy), FadeIn(lupa),
                  nomes_fora.animate.move_to([0.4, 0.2, 0]).set_opacity(0.55),
                  run_time=1.2)                                          # 8.9
        for i, nome in enumerate(nomes_fora):
            self.play(lupa.animate.move_to(nome.get_center() + RIGHT * 0.4),
                      nome.animate.set_color(DOURO).set_opacity(1),
                      run_time=0.75)
        # 8.9 + 6 * 0.75 = 13.4
        # 1997: os nomes entram na moldura do Hall da Fama, em duas colunas.
        moldura = RoundedRectangle(corner_radius=0.15, width=8.6, height=4.9,
                                   color=DOURO, stroke_width=4).move_to([0.6, 0.15, 0])
        rot_1997 = Text("1997 · Hall da Fama", font_size=32,
                        color=DOURO).move_to([0.6, 3.15, 0])
        destinos = []
        for i in range(6):
            col, lin = i % 2, i // 2
            destinos.append(np.array([-1.7 + col * 4.6, 1.55 - lin * 1.35, 0]))
        self.play(FadeOut(lupa), FadeOut(rot_kathy), Create(moldura),
                  FadeIn(rot_1997), run_time=1.2)                       # 14.6
        self.play(*[nome.animate.move_to(destinos[i])
                    for i, nome in enumerate(nomes_fora)], run_time=1.8)  # 16.4
        self.play(destaque(moldura, cor=DOURO), run_time=1.2)            # 17.6
        self.wait(0.8)                                                   # 18.4
        # Próximo post: a sala de painéis encolhe até caber num chip; ao
        # fundo, as colinas do Vale do Silício.
        cena_hall = VGroup(moldura, rot_1997, nomes_fora)
        paineis = VGroup()
        for lin in range(3):
            for col in range(5):
                paineis.add(RoundedRectangle(
                    corner_radius=0.08, width=1.9, height=1.35, color=SEPIA,
                    fill_color=SEPIA, fill_opacity=0.15, stroke_width=3).move_to(
                        [-4.4 + col * 2.2, 1.9 - lin * 1.65, 0]))
        rot_eniac = Text("ENIAC", font_size=30, color=DOURO).move_to([0, 3.2, 0])
        self.play(FadeOut(cena_hall), FadeIn(paineis), FadeIn(rot_eniac),
                  run_time=1.2)                                          # 19.6
        chip_final = VGroup(
            RoundedRectangle(corner_radius=0.1, width=1.7, height=1.7,
                             color=TEAL, fill_color=TEAL, fill_opacity=0.2,
                             stroke_width=4),
            Text("chip", font_size=28, color=TEAL))
        chip_final[1].move_to(chip_final[0].get_center())
        chip_final.move_to([0.8, 0.9, 0])
        colinas = VGroup(
            ParametricFunction(lambda t: np.array(
                [-6.4 + 7.5 * t, -2.6 + 1.5 * np.sin(np.pi * t), 0]),
                t_range=[0, 1], color=SEPIA, stroke_width=4),
            ParametricFunction(lambda t: np.array(
                [-1.5 + 7.9 * t, -2.6 + 2.0 * np.sin(np.pi * t), 0]),
                t_range=[0, 1], color=DOURO, stroke_width=4))
        rot_vale = Text("Vale do Silício", font_size=32,
                        color=DOURO).move_to([0.8, -3.25, 0])
        self.play(paineis.animate.set_width(1.7).move_to([0.8, 0.9, 0]),
                  FadeOut(rot_eniac), Create(colinas), FadeIn(rot_vale),
                  run_time=2.4)                                          # 22.0
        self.play(FadeOut(paineis), FadeIn(chip_final), run_time=0.8)    # 22.8
        # Respiro final: trilhas de circuito crescem a partir do chip e
        # pulsos viajam por elas, a máquina pequena se espalhando.
        trilhas = VGroup()
        for dx, dy in [(-2.6, 1.6), (-3.1, 0.2), (-2.4, -1.5),
                       (2.4, 1.7), (2.9, 0.1), (2.3, -1.6)]:
            inicio = chip_final.get_center() + np.array([np.sign(dx) * 0.85, 0, 0])
            meio = inicio + np.array([dx * 0.55, 0, 0])
            fim = chip_final.get_center() + np.array([dx, dy, 0])
            trilhas.add(VMobject().set_points_as_corners([inicio, meio, fim])
                        .set_color(TEAL).set_stroke(width=4))
        self.play(cascata(trilhas, anim=Create), run_time=2.2)           # 25.0
        for trilha in trilhas:
            pulso = Dot(trilha.get_start(), color=YELLOW, radius=0.13)
            self.play(FadeIn(pulso), MoveAlongPath(pulso, trilha),
                      run_time=0.65)
            self.play(FadeOut(pulso), run_time=0.2)
        # 25.0 + 6 * 0.85 = 30.1
        self.play(destaque(chip_final, cor=TEAL), run_time=0.7)          # 30.8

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



# --- Adaptações para ThreeDScene (mesmas da demo genérica) ---
# trocar_texto() cria o texto novo dentro do play: numa ThreeDScene ele
# nasceria no plano 3D, inclinado com a câmera. A versão fixa registra o
# texto novo na camada fixa ANTES de animar. destaque() funciona com o
# mesmo truque: registrar a moldura (animations[0].mobject) como fixa.

def abertura_fixa(scene, titulo, subtitulo=None):
    """abertura() na camada fixa: título entra, segura e sai por completo
    antes do conteúdo 3D (padrão do GUIA para ThreeDScene)."""
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.add_fixed_in_frame_mobjects(grupo)
    scene.play(FadeIn(grupo, shift=UP * 0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP * 0.3), run_time=0.6)
    scene.remove_fixed_in_frame_mobjects(grupo)


def trocar_texto_fixo(scene, antigo, novo_texto, fs=30, cor=GREY_B):
    """trocar_texto() para a camada fixa da ThreeDScene: mesmo contrato
    (FadeOut+FadeIn, devolve a referência nova), sem inclinar o texto."""
    novo = Text(novo_texto, font_size=fs, color=cor)
    if novo.width > 12.4:
        novo.scale_to_fit_width(12.4)
    novo.move_to(antigo.get_center())
    scene.add_fixed_in_frame_mobjects(novo)
    scene.play(AnimationGroup(FadeOut(antigo, shift=UP * 0.15),
                              FadeIn(novo, shift=UP * 0.15),
                              lag_ratio=0.35),
               run_time=0.6)
    scene.remove_fixed_in_frame_mobjects(antigo)
    return novo


def destaque_fixo(scene, obj):
    """destaque() sobre elemento da camada fixa: registra a moldura como
    fixa antes de tocar a animação."""
    anim = destaque(obj)
    moldura = anim.animations[0].mobject
    scene.add_fixed_in_frame_mobjects(moldura)
    scene.play(anim)
    scene.remove_fixed_in_frame_mobjects(moldura)


# Cores CPK clássicas da química molecular.
COR_ATOMO = {"C": GREY_B, "O": RED, "H": WHITE}
RAIO_ATOMO = {"C": 0.30, "O": 0.28, "H": 0.17}


def atomo(elemento, pos):
    # Dot (disco) em vez de Sphere: no Cairo, 24 esferas a 1080p60
    # inviabilizam o render; o disco mantém cor CPK e leitura bola-e-vareta.
    return Dot(pos, radius=RAIO_ATOMO[elemento],
               color=COR_ATOMO[elemento], fill_opacity=1)


def ligacao(a, b, espessura=0.035):
    return Line3D(a, b, thickness=espessura, color=GREY_B)


class Fermentacao3D(ThreeDScene):
    """Fermentação alcoólica em 3D: glicose C6H12O6 (24 átomos) se
    rearranja em 2 etanol + 2 CO2, átomo por átomo, com os helpers P0.
    Modelo bola-e-vareta esquemático (anel piranose simplificado)."""
    def construct(self):
        abertura_fixa(self, "Fermentação alcoólica",
                      Text("a glicose se divide: etanol e gás carbônico",
                           font_size=32, color=GREY_B))
        self.set_camera_orientation(phi=68 * DEGREES, theta=-32 * DEGREES,
                                    zoom=0.92)

        # --- Glicose: anel de 5 carbonos + 1 oxigênio, substituintes ---
        pos, elem = {}, {}
        anel = ["C1", "C2", "C3", "C4", "C5", "O5"]
        for i, nome in enumerate(anel):
            ang = i * 60 * DEGREES + 30 * DEGREES
            pos[nome] = np.array([1.35 * np.cos(ang), 1.35 * np.sin(ang),
                                  0.22 if i % 2 == 0 else -0.22])
            elem[nome] = nome[0]
        for i, nome in enumerate(["C1", "C2", "C3", "C4"]):
            fora = pos[nome].copy()
            fora[2] = 0
            fora = fora / np.linalg.norm(fora)
            pos[f"O{i + 1}"] = pos[nome] + fora * 0.95 + OUT * 0.25
            elem[f"O{i + 1}"] = "O"
            pos[f"H{nome}"] = pos[nome] + OUT * (0.75 if i % 2 == 0 else -0.75)
            elem[f"H{nome}"] = "H"
            pos[f"HO{i + 1}"] = pos[f"O{i + 1}"] + fora * 0.55 + OUT * 0.3
            elem[f"HO{i + 1}"] = "H"
        fora5 = pos["C5"].copy()
        fora5[2] = 0
        fora5 = fora5 / np.linalg.norm(fora5)
        pos["C6"] = pos["C5"] + fora5 * 1.0 + OUT * 0.45
        elem["C6"] = "C"
        pos["O6"] = pos["C6"] + fora5 * 0.9 + OUT * 0.2
        elem["O6"] = "O"
        pos["HO6"] = pos["O6"] + fora5 * 0.55 + OUT * 0.3
        elem["HO6"] = "H"
        pos["HC5"] = pos["C5"] + OUT * 0.75
        elem["HC5"] = "H"
        pos["HC6a"] = pos["C6"] + np.array([0.3, 0.55, 0.45])
        elem["HC6a"] = "H"
        pos["HC6b"] = pos["C6"] + np.array([-0.45, 0.35, -0.5])
        elem["HC6b"] = "H"

        atomos = {nome: atomo(elem[nome], pos[nome]) for nome in pos}
        pares_glicose = [("C1", "C2"), ("C2", "C3"), ("C3", "C4"),
                         ("C4", "C5"), ("C5", "O5"), ("O5", "C1"),
                         ("C1", "O1"), ("C2", "O2"), ("C3", "O3"),
                         ("C4", "O4"), ("C5", "C6"), ("C6", "O6"),
                         ("C1", "HC1"), ("C2", "HC2"), ("C3", "HC3"),
                         ("C4", "HC4"), ("C5", "HC5"),
                         ("O1", "HO1"), ("O2", "HO2"), ("O3", "HO3"),
                         ("O4", "HO4"), ("O6", "HO6"),
                         ("C6", "HC6a"), ("C6", "HC6b")]
        lig_glicose = VGroup(*[ligacao(pos[a], pos[b])
                               for a, b in pares_glicose])

        titulo_mol = Text("glicose · C₆H₁₂O₆", font_size=34, color=YELLOW)
        titulo_mol.move_to(UP * 3.15)
        leg = Text("a glicose guarda energia nas ligações",
                   font_size=30, color=GREY_B).move_to(DOWN * 2.6)
        self.add_fixed_in_frame_mobjects(titulo_mol, leg)
        self.play(cascata(VGroup(*atomos.values()), run_time=2.0),
                  FadeIn(titulo_mol), FadeIn(leg))
        self.play(cascata(lig_glicose, anim=Create, run_time=1.4))
        self.begin_ambient_camera_rotation(rate=0.07)
        self.wait(2.5)
        self.stop_ambient_camera_rotation()

        # --- Legenda fixa com coluna(); levedura como catalisador ---
        legenda = coluna([chip("carbono", GREY_B, fs=25),
                          chip("oxigênio", RED, fs=25),
                          chip("hidrogênio", WHITE, fs=25)], buff=0.25)
        legenda.move_to(LEFT * 5.3 + UP * 1.9)
        levedura = chip("levedura: catalisador", GREEN, fs=26)
        levedura.move_to(RIGHT * 4.6 + UP * 3.05)
        self.add_fixed_in_frame_mobjects(legenda, levedura)
        leg = trocar_texto_fixo(
            self, leg, "a levedura catalisa a quebra, sem ser consumida")
        self.play(cascata(legenda, shift=LEFT * 0.2, run_time=1.0),
                  FadeIn(levedura, shift=DOWN * 0.2))
        destaque_fixo(self, levedura)

        # --- valor_cor marca o destino de cada carbono ---
        leg = trocar_texto_fixo(
            self, leg,
            "azul: carbono que vai para o etanol · laranja: para o CO₂")
        self.play(AnimationGroup(
            *[atomos[n].animate.set_color(valor_cor(0.85))
              for n in ["C1", "C2", "C3", "C4"]],
            *[atomos[n].animate.set_color(ORANGE)
              for n in ["C5", "C6"]],
            lag_ratio=0.08), run_time=1.4)
        self.wait(0.6)

        # --- Produtos: 2 etanol (esquerda) + 2 CO2 (direita) ---
        destino = {}

        def etanol(c_metil, c_metileno, oxigenio, hidrogenios, centro, sinal):
            destino[c_metil] = centro + np.array([-0.95, 0.1 * sinal, 0.0])
            destino[c_metileno] = centro + np.array([0.05, 0.55 * sinal, 0.25])
            destino[oxigenio] = centro + np.array([0.95, 0.05 * sinal, -0.1])
            desloc = [np.array([-1.35, 0.65 * sinal, 0.3]),
                      np.array([-1.3, -0.5 * sinal, -0.35]),
                      np.array([-0.85, 0.25 * sinal, 0.75]),
                      np.array([-0.05, 1.15 * sinal, -0.3]),
                      np.array([0.15, 0.75 * sinal, 0.85]),
                      np.array([1.5, 0.45 * sinal, 0.25])]
            for h, d in zip(hidrogenios, desloc):
                destino[h] = centro + d
            return [(c_metil, c_metileno), (c_metileno, oxigenio)] + \
                   [(c_metil, h) for h in hidrogenios[:3]] + \
                   [(c_metileno, h) for h in hidrogenios[3:5]] + \
                   [(oxigenio, hidrogenios[5])]

        pares_produtos = []
        pares_produtos += etanol(
            "C1", "C2", "O1",
            ["HC1", "HC2", "HO1", "HC3", "HC4", "HO2"],
            np.array([-2.7, 1.35, 0.0]), 1)
        pares_produtos += etanol(
            "C3", "C4", "O3",
            ["HO3", "HO4", "HC5", "HO6", "HC6a", "HC6b"],
            np.array([-2.7, -1.35, 0.0]), -1)
        for carbono, ox_a, ox_b, centro in [
                ("C5", "O5", "O4", np.array([2.9, 1.35, 0.15])),
                ("C6", "O6", "O2", np.array([2.9, -1.35, -0.15]))]:
            eixo = np.array([1.0, 0.35, 0.1])
            eixo = eixo / np.linalg.norm(eixo)
            destino[carbono] = centro
            destino[ox_a] = centro + eixo * 1.0
            destino[ox_b] = centro - eixo * 1.0
            pares_produtos += [(carbono, ox_a), (carbono, ox_b)]

        # --- A quebra: cascata move cada átomo ao seu destino ---
        leg = trocar_texto_fixo(
            self, leg, "os mesmos 24 átomos, rearranjados")
        self.play(FadeOut(titulo_mol), FadeOut(levedura),
                  FadeOut(lig_glicose), run_time=0.8)
        self.remove_fixed_in_frame_mobjects(titulo_mol)
        destinos = {id(atomos[n]): destino[n] for n in destino}
        self.play(cascata(list(atomos.values()),
                          anim=lambda a: a.animate.move_to(destinos[id(a)]),
                          lag=0.02, run_time=3.2))

        lig_produtos = VGroup()
        for a, b in pares_produtos:
            if elem[a] == "C" and elem[b] == "O" and a in ("C5", "C6"):
                # ligação dupla do CO2: duas linhas paralelas
                eixo = destino[b] - destino[a]
                perp = np.cross(eixo, OUT)
                perp = perp / np.linalg.norm(perp) * 0.07
                lig_produtos.add(ligacao(destino[a] + perp, destino[b] + perp))
                lig_produtos.add(ligacao(destino[a] - perp, destino[b] - perp))
            else:
                lig_produtos.add(ligacao(destino[a], destino[b]))
        self.play(cascata(lig_produtos, anim=Create, run_time=1.4))

        # --- Rótulos, equação balanceada e fecho ---
        rot_etanol = Text("etanol ×2", font_size=30, color=BLUE_B)
        rot_etanol.move_to(LEFT * 1.9 + UP * 2.8)
        rot_co2 = Text("gás carbônico ×2", font_size=30, color=ORANGE)
        rot_co2.move_to(RIGHT * 5.0 + UP * 0.35)
        equacao = Text("C₆H₁₂O₆  →  2 C₂H₅OH  +  2 CO₂",
                       font_size=38, color=WHITE)
        equacao.move_to(DOWN * 3.3)
        self.add_fixed_in_frame_mobjects(rot_etanol, rot_co2, equacao)
        leg = trocar_texto_fixo(
            self, leg, "fermentação alcoólica: açúcar vira etanol e gás")
        self.play(FadeIn(rot_etanol, shift=DOWN * 0.15),
                  FadeIn(rot_co2, shift=DOWN * 0.15),
                  Write(equacao), run_time=1.6)
        self.wait(2.8)

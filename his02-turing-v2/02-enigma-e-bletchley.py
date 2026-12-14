"""Enigma e Bletchley Park — frente História (Quem construiu isto), sépia/dourado.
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



# --- Âncoras de layout (referências nomeadas; posicionamento relativo
# a elas e entre elementos, sem coordenada solta inconsistente) ---
AREA_X = 6.2
AREA_TOPO = 3.35
AREA_BASE = -3.35
CENTRO = ORIGIN
ESQ = LEFT * 4.6
DIR = RIGHT * 4.6
MEIO_ESQ = LEFT * 2.3
MEIO_DIR = RIGHT * 2.3
LINHA_TITULO = 3.0
LINHA_BASE = -2.6

DOURO = ManimColor('#E3B341')
SEPIA = ManimColor('#C89B6A')



class EnigmaBletchley(Scene):
    def construct(self):
        abertura(self, "Enigma e Bletchley Park",
                 Text("Bletchley Park", font_size=32, color=GREY_B))
        # Enigma grande, ocupando a largura útil: fileiras de 6 caixas
        # iguais (1,55) = 11,05; rotores de raio 1,12 em x=-3,9/0/+3,9
        # (derivados de MEIO_ESQ/MEIO_DIR afastados), letras por ângulo.
        claro = ["A", "T", "A", "Q", "U", "E"]
        cifrado = ["X", "Q", "M", "Z", "B", "K"]
        linha_claro = VGroup()
        linha_cifra = VGroup()
        for a, b in zip(claro, cifrado):
            linha_claro.add(caixa(a, cor=TEAL, w=1.55, h=0.85, fs=34))
            linha_cifra.add(caixa(b, cor=RED, w=1.55, h=0.85, fs=34))
        linha_claro.arrange(RIGHT, buff=0.35).move_to(CENTRO + UP * 2.7)
        linha_cifra.arrange(RIGHT, buff=0.35).move_to(CENTRO + DOWN * 1.85)
        centros_rotor = [MEIO_ESQ[0] - 1.6, CENTRO[0], MEIO_DIR[0] + 1.6]
        y_rotor = 0.6
        raio_rotor = 1.12
        rotores = VGroup()
        for cx in centros_rotor:
            circ = Circle(radius=raio_rotor, color=SEPIA, fill_color=SEPIA,
                          fill_opacity=0.14, stroke_width=3)
            letras = VGroup()
            for k, letra in enumerate(("A", "B", "C", "D")):
                rad = (90 - k * 90) * DEGREES
                t = Text(letra, font_size=30, color=DOURO)
                t.move_to([0.74 * np.cos(rad), 0.74 * np.sin(rad), 0])
                letras.add(t)
            eixo = Dot(color=DOURO, radius=0.1)
            rotor = VGroup(circ, letras, eixo).move_to([cx, y_rotor, 0])
            rotores.add(rotor)
        # Fluxo completo e alinhado: claro desce aos rotores, atravessa
        # na horizontal e desce à cifra (antes só havia um toco vertical).
        fluxo = VGroup()
        for cx in centros_rotor:
            fluxo.add(Arrow([cx, linha_claro.get_bottom()[1] - 0.08, 0],
                            [cx, y_rotor + raio_rotor + 0.1, 0],
                            buff=0.02, color=TEAL))
            fluxo.add(Arrow([cx, y_rotor - raio_rotor - 0.1, 0],
                            [cx, linha_cifra.get_top()[1] + 0.08, 0],
                            buff=0.02, color=RED))
        for a, b in zip(centros_rotor, centros_rotor[1:]):
            fluxo.add(Arrow([a + raio_rotor + 0.1, y_rotor, 0],
                            [b - raio_rotor - 0.1, y_rotor, 0],
                            buff=0.05, color=GREY_B))
        self.play(cascata(linha_claro, shift=DOWN * 0.15),
                  cascata(rotores, shift=UP * 0.15), run_time=1.6)
        self.play(Create(fluxo), cascata(linha_cifra, shift=UP * 0.15), run_time=1.2)
        trocas = [(0, "P"), (2, "W"), (0, "F")]
        for idx, nova in trocas:
            novo_chip = caixa(nova, cor=RED, w=1.55, h=0.85, fs=34)
            novo_chip.move_to(linha_cifra[idx].get_center())
            self.play(Rotate(rotores[0], angle=-90 * DEGREES,
                             about_point=rotores[0].get_center()),
                      Rotate(rotores[1], angle=-30 * DEGREES,
                             about_point=rotores[1].get_center()),
                      FadeOut(linha_cifra[idx]), FadeIn(novo_chip), run_time=1.1)
            linha_cifra.submobjects[idx] = novo_chip
            self.wait(0.35)
        # Chave diária: rótulo relativo à fileira da cifra.
        rot_chave = chip("chave diária", cor=GREY_B, fs=28)
        rot_chave.next_to(linha_cifra, DOWN, buff=0.3)
        self.play(FadeIn(rot_chave), run_time=0.6)
        novas = ["G", "Q", "S", "Z", "B", "K"]
        anims = [Rotate(r, angle=120 * DEGREES, about_point=r.get_center())
                 for r in rotores]
        for i, nova in enumerate(novas):
            if nova != cifrado[i]:
                nc = caixa(nova, cor=RED, w=1.55, h=0.85, fs=34)
                nc.move_to(linha_cifra[i].get_center())
                anims += [FadeOut(linha_cifra[i]), FadeIn(nc)]
                linha_cifra.submobjects[i] = nc
        self.play(*anims, run_time=1.3)
        cifrado = novas
        # Bombe: rotores encolhem para o topo, cifra logo abaixo e a
        # grade de candidatas ocupa a largura útil (12 x 0,60, passo
        # 0,92, bordas em ±5,36). Rótulos em faixa própria sob a grade,
        # alinhados às bordas da grade (nunca encostados na tela).
        self.play(FadeOut(linha_claro), FadeOut(fluxo), FadeOut(rot_chave),
                  rotores.animate.scale(0.68).move_to(CENTRO + UP * 2.25),
                  linha_cifra.animate.scale(0.8).move_to(CENTRO + UP * 0.9),
                  run_time=1.0)
        grade = VGroup()
        passo_gx, passo_gy, lado = 0.92, 0.7, 0.6
        x0_grade = -5.5 * passo_gx
        y0_grade = -0.15
        for lin in range(4):
            for col in range(12):
                q = Square(side_length=lado, color=GREY_B, fill_color=GREY_B,
                           fill_opacity=0.25, stroke_width=2)
                q.move_to([x0_grade + col * passo_gx, y0_grade - lin * passo_gy, 0])
                grade.add(q)
        y_rotulos = grade.get_bottom()[1] - 0.42
        rot_cand = Text("candidatas", font_size=28, color=DOURO)
        rot_cand.move_to([grade.get_left()[0] + rot_cand.width / 2, y_rotulos, 0])
        contador = Text("milhões", font_size=28, color=DOURO)
        contador.move_to([grade.get_right()[0] - contador.width / 2, y_rotulos, 0])
        self.play(cascata(grade, shift=UP * 0.1), FadeIn(rot_cand),
                  FadeIn(contador), run_time=1.4)
        vivas = list(range(len(grade)))
        marcas_x = VGroup()
        sobrevivente = 29
        rotulos_contador = ["milhares", "centenas", "poucas"]
        for onda in range(3):
            varredura = Line([grade.get_left()[0] - 0.3, grade.get_top()[1] + 0.15, 0],
                             [grade.get_left()[0] - 0.3, grade.get_bottom()[1] - 0.15, 0],
                             color=DOURO, stroke_width=4)
            self.play(Create(varredura), run_time=0.4)
            self.play(varredura.animate.move_to(
                [CENTRO[0], grade.get_center()[1], 0]), run_time=0.9)
            eliminar = [i for i in vivas if i != sobrevivente][::2] \
                if onda < 2 else [i for i in vivas if i != sobrevivente]
            anims = []
            for i in eliminar:
                x1 = Line(grade[i].get_corner(UL), grade[i].get_corner(DR),
                          color=RED, stroke_width=3)
                x2 = Line(grade[i].get_corner(UR), grade[i].get_corner(DL),
                          color=RED, stroke_width=3)
                marcas_x.add(x1, x2)
                anims += [Create(x1), Create(x2),
                          grade[i].animate.set_fill(color=RED, opacity=0.12)]
            novo_cont = Text(rotulos_contador[onda], font_size=28, color=DOURO)
            novo_cont.move_to([grade.get_right()[0] - novo_cont.width / 2,
                               y_rotulos, 0])
            anims += [FadeOut(contador), FadeIn(novo_cont),
                      varredura.animate.move_to(
                          [grade.get_right()[0] + 0.3, grade.get_center()[1], 0])]
            self.play(LaggedStart(*anims, lag_ratio=0.04), run_time=1.6)
            contador = novo_cont
            vivas = [i for i in vivas if i not in eliminar]
            self.play(FadeOut(varredura), run_time=0.35)
        self.play(grade[sobrevivente].animate.set_fill(color=DOURO, opacity=0.85)
                  .set_stroke(color=DOURO, width=4),
                  destaque(grade[sobrevivente], cor=DOURO, buff=0.12), run_time=1.2)
        um = Text("1", font_size=32, color=DOURO)
        um.move_to([grade.get_right()[0] - um.width / 2, y_rotulos, 0])
        self.play(FadeOut(contador), FadeIn(um), run_time=0.5)
        contador = um
        # A configuração sobrevivente sobe como token até pousar sob a
        # cifra, sem cobrir texto (antes uma seta cruzava a grade toda).
        token = Dot(grade[sobrevivente].get_center(), radius=0.15, color=DOURO)
        pouso = [linha_cifra[2].get_center()[0],
                 linha_cifra.get_bottom()[1] - 0.22, 0]
        self.play(FadeIn(token), token.animate.move_to(pouso),
                  Rotate(rotores[0], angle=90 * DEGREES,
                         about_point=rotores[0].get_center()),
                  Rotate(rotores[2], angle=-90 * DEGREES,
                         about_point=rotores[2].get_center()), run_time=1.1)
        anims = [FadeOut(token)]
        for i, letra in enumerate(claro):
            nc = caixa(letra, cor=TEAL, w=1.55, h=0.85, fs=34)
            nc.scale(0.8).move_to(linha_cifra[i].get_center())
            anims += [FadeOut(linha_cifra[i]), FadeIn(nc)]
            linha_cifra.submobjects[i] = nc
        self.play(LaggedStart(*anims, lag_ratio=0.15), run_time=1.4)
        # Segredo até 1970: a grade sai e a rota do comboio ganha faixa
        # própria larga, sem triângulos sobre as células eliminadas.
        rot_segredo = chip("segredo", cor=GREY_B, fs=28).move_to(ESQ + DOWN * 0.75)
        rot_1970 = chip("1970", cor=SEPIA, fs=28).move_to(MEIO_ESQ + DOWN * 0.75)
        rota_y = -1.85
        rota = DashedLine([-AREA_X + 0.3, rota_y, 0], [AREA_X - 0.3, rota_y, 0],
                          color=TEAL, stroke_width=3)
        comboio = VGroup(*[Triangle(color=TEAL, fill_color=TEAL, fill_opacity=1)
                           .scale(0.28).rotate(-90 * DEGREES)
                           .move_to([-5.2 + k * 0.85, rota_y + 0.35, 0])
                           for k in range(3)])
        self.play(FadeOut(grade), FadeOut(marcas_x), FadeOut(rot_cand),
                  FadeOut(contador), run_time=0.5)
        self.play(FadeIn(rot_segredo), Create(rota), FadeIn(comboio), run_time=0.6)
        self.play(comboio.animate.move_to([CENTRO[0], rota_y + 0.35, 0]),
                  FadeIn(rot_1970), run_time=2.7)
        self.play(comboio.animate.move_to([3.9, rota_y + 0.35, 0]),
                  destaque(linha_cifra, cor=DOURO, buff=0.15), run_time=2.6)
        self.wait(1.6)

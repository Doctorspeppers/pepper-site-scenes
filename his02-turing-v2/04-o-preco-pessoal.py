"""O preço pessoal — frente História (Quem construiu isto), sépia/dourado.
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



import base64 as _b64
_FOTO_B64 = (
    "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"
)

def foto_mobject(altura=5.0):
    """Foto livre/domínio público embutida (o render remoto só recebe o
    sceneCode, sem arquivo local): decodifica e devolve ImageMobject."""
    caminho = "/tmp/foto-his02-turing.jpg"
    with open(caminho, "wb") as f:
        f.write(_b64.b64decode(_FOTO_B64))
    img = ImageMobject(caminho)
    img.scale(altura / img.height)
    return img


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



class PrecoPessoal(Scene):
    def construct(self):
        abertura(self, "O preço pessoal",
                 Text("1936–2013", font_size=32, color=GREY_B))
        # Foto ancorada na borda esquerda da área segura; crédito
        # relativo à moldura, na largura da foto.
        img = foto_mobject(altura=5.35)
        img.move_to([-AREA_X + 0.15 + img.width / 2, 0.45, 0])
        moldura = SurroundingRectangle(img, buff=0.1, color=DOURO, stroke_width=3)
        cred = Text("Alan Turing, Princeton, 1936 · domínio público",
                    font_size=25, color=GREY_B)
        cred.scale_to_fit_width(img.width)
        cred.next_to(moldura, DOWN, buff=0.2)
        self.play(FadeIn(img), Create(moldura), FadeIn(cred), run_time=1.0)
        # Linha do tempo: fio em x derivado da foto, nós em passo igual
        # de 1,05 e rótulos TODOS com a mesma largura de chip e a mesma
        # borda esquerda (next_to ao nó), sem zigue-zague de alinhamento.
        marcos = [("1936", "máquina", SEPIA),
                  ("1952", "condenação", RED),
                  ("1954", "41 anos", GREY_B),
                  ("2013", "perdão", DOURO),
                  ("2021", "£50", DOURO)]
        fio_x = moldura.get_right()[0] + 1.15
        y_topo_marco, passo_marco = 2.6, 1.05
        fio = Line([fio_x, y_topo_marco + 0.35, 0],
                   [fio_x, y_topo_marco - 4 * passo_marco - 0.45, 0],
                   color=SEPIA, stroke_width=4)
        nos = VGroup()
        rotulos = VGroup()
        for k, (ano, nome, cor) in enumerate(marcos):
            cy = y_topo_marco - k * passo_marco
            no = Dot([fio_x, cy, 0], radius=0.14, color=cor)
            anel = Circle(radius=0.26, color=cor, stroke_width=3).move_to(no)
            grupo_no = VGroup(no, anel)
            chip_ano = chip(ano, cor=cor, fs=30)
            _esticar_fundo(chip_ano, largura=1.7, altura=0.78)
            chip_nome = chip(nome, cor=cor, fs=30)
            _esticar_fundo(chip_nome, largura=3.6, altura=0.78)
            rot = VGroup(chip_ano, chip_nome).arrange(RIGHT, buff=0.35)
            rot.next_to(grupo_no, RIGHT, buff=0.45)
            nos.add(grupo_no); rotulos.add(rot)
        self.play(Create(fio), cascata(nos, shift=RIGHT * 0.15), run_time=1.0)
        marcador = Dot([fio_x, y_topo_marco + 0.35, 0], radius=0.2, color=DOURO)
        self.play(FadeIn(marcador), run_time=0.4)
        self.play(marcador.animate.move_to(nos[0].get_center()),
                  FadeIn(rotulos[0], shift=RIGHT * 0.15), run_time=0.8)
        self.play(destaque(rotulos[0], cor=DOURO, buff=0.12), run_time=0.7)
        self.wait(0.4)
        self.play(marcador.animate.move_to(nos[1].get_center()),
                  FadeIn(rotulos[1], shift=RIGHT * 0.15), run_time=1.2)
        self.play(img.animate.set_opacity(0.35),
                  moldura.animate.set_stroke(color=RED), run_time=1.4)
        self.wait(4.4)
        self.play(marcador.animate.move_to(nos[2].get_center()),
                  FadeIn(rotulos[2], shift=RIGHT * 0.15), run_time=1.2)
        self.play(img.animate.set_opacity(0.15), run_time=1.6)
        self.wait(2.0)
        self.play(marcador.animate.move_to(nos[3].get_center()),
                  FadeIn(rotulos[3], shift=RIGHT * 0.15), run_time=1.2)
        self.play(img.animate.set_opacity(1.0),
                  moldura.animate.set_stroke(color=DOURO), run_time=1.4)
        self.play(marcador.animate.move_to(nos[4].get_center()),
                  FadeIn(rotulos[4], shift=RIGHT * 0.15), run_time=1.0)
        # Nota de £50 na mesma coluna e largura dos rótulos, com a base
        # acima de AREA_BASE (antes vazava para a borda inferior).
        nota = RoundedRectangle(corner_radius=0.14, width=rotulos[0].width,
                                height=1.05, color=DOURO, fill_color=DOURO,
                                fill_opacity=0.14, stroke_width=3)
        nota.move_to([rotulos[0].get_center()[0], AREA_BASE + 0.58, 0])
        mini_foto = foto_mobject(altura=0.9)
        mini_foto.move_to([nota.get_left()[0] + 0.55, nota.get_center()[1], 0])
        valor = Text("£50", font_size=42, color=DOURO)
        valor.move_to([nota.get_center()[0] + 0.95, nota.get_center()[1], 0])
        self.play(FadeIn(nota), FadeIn(mini_foto), FadeIn(valor), run_time=1.2)
        # Próximo post: fita sob a foto (mesma coluna), caixa de máquina
        # entre a fita e o fio, tudo acima de AREA_BASE.
        fita = VGroup()
        for v in (1, 0, 1, 1):
            q = Square(side_length=0.62, color=SEPIA,
                       fill_color=valor_cor(v * 2 - 1), fill_opacity=0.55,
                       stroke_width=2)
            t = Text(str(v), font_size=28, color=BLACK).move_to(q.get_center())
            fita.add(VGroup(q, t))
        fita.arrange(RIGHT, buff=0.14)
        fita.move_to([img.get_center()[0], AREA_BASE + 0.42, 0])
        inter = chr(63)
        caixa_maquina = caixa(inter, cor=DOURO, w=1.0, h=0.62, fs=30)
        caixa_maquina.move_to([(fita.get_right()[0] + fio_x) / 2,
                               AREA_BASE + 0.42, 0])
        seta_prox = Arrow(fita.get_right(), caixa_maquina.get_left(),
                          buff=0.15, color=DOURO)
        self.play(FadeOut(cred), cascata(fita, shift=UP * 0.12),
                  FadeIn(caixa_maquina), run_time=1.2)
        self.play(Create(seta_prox), run_time=0.7)
        self.play(destaque(nota, cor=DOURO, buff=0.12), run_time=1.1)
        cabeca = Triangle(color=DOURO, fill_color=DOURO, fill_opacity=1)
        cabeca.scale(0.13).rotate(PI).next_to(fita[0], UP, buff=0.06)
        self.play(FadeIn(cabeca), run_time=0.5)
        for i in range(1, 4):
            self.play(cabeca.animate.next_to(fita[i], UP, buff=0.06),
                      destaque(fita[i], cor=DOURO, buff=0.06), run_time=0.9)
        self.play(cascata(rotulos, anim=lambda r: destaque(r, cor=DOURO, buff=0.1)),
                  run_time=2.2)
        self.wait(3.2)

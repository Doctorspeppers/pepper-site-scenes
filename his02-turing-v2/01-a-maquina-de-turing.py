"""A máquina de Turing — frente História (Quem construiu isto), sépia/dourado.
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



class MaquinaTuring(Scene):
    def construct(self):
        abertura(self, "A máquina de Turing", Text("1936", font_size=32, color=GREY_B))
        # Fita: 9 casas de 1,12 com respiro 0,20 = 11,68 de largura,
        # centrada em CENTRO (x), linha derivada de LINHA_TITULO.
        valores = [1, 0, 1, 1, 0, 1, 0, 0, 1]
        celulas = VGroup()
        for v in valores:
            q = Square(side_length=1.12, color=SEPIA,
                       fill_color=valor_cor(v * 2 - 1), fill_opacity=0.55,
                       stroke_width=3)
            t = Text(str(v), font_size=38, color=BLACK).move_to(q.get_center())
            celulas.add(VGroup(q, t))
        celulas.arrange(RIGHT, buff=0.2).move_to(CENTRO + UP * 1.15)
        passo_x = celulas[1].get_center()[0] - celulas[0].get_center()[0]
        self.play(cascata(celulas, shift=UP * 0.2), run_time=1.4)
        # Cabeça sob a casa atual; o estado fica NA MESMA coluna da
        # cabeça (âncora: x da casa, y em LINHA_TITULO) e viaja junto,
        # então o fio estado-cabeça é sempre vertical e curto.
        cabeca = Triangle(color=DOURO, fill_color=DOURO, fill_opacity=1)
        cabeca.scale(0.3).rotate(PI).next_to(celulas[0], UP, buff=0.16)
        estado_y = LINHA_TITULO - 0.05
        estado_fundo = RoundedRectangle(corner_radius=0.12, width=1.5, height=0.7,
                                        color=DOURO, fill_color=DOURO,
                                        fill_opacity=0.18, stroke_width=3)
        estado_fundo.move_to([celulas[0].get_center()[0], estado_y, 0])
        estado_txt = Text("q1", font_size=30, color=WHITE)
        estado_txt.move_to(estado_fundo.get_center())
        fio = always_redraw(lambda: Line(estado_fundo.get_bottom(),
                                         cabeca.get_top(), color=DOURO,
                                         stroke_width=3))
        self.play(FadeIn(cabeca), FadeIn(estado_fundo), FadeIn(estado_txt),
                  Create(fio), run_time=0.8)
        self.wait(0.5)
        # Tabela de regras: grade 2x2 derivada (arrange_in_grid), caixas
        # iguais de 5,55 ocupando a largura útil; rótulo relativo à grade.
        regras_def = [("q1", 1, 0, "q2"), ("q1", 0, 1, "q1"),
                      ("q2", 1, 0, "q2"), ("q2", 0, 1, "q1")]
        regras = VGroup()
        for q0, lido, escrito, q1 in regras_def:
            regras.add(caixa(f"{q0} · {lido}  →  {escrito} · → · {q1}",
                             cor=SEPIA, w=5.55, h=0.92, fs=30))
        regras.arrange_in_grid(rows=2, cols=2, buff=(0.35, 0.3))
        regras.move_to(CENTRO + DOWN * 1.6)
        rot_regras = chip("regras", cor=GREY_B, fs=26)
        rot_regras.next_to(regras, UP, buff=0.22)
        self.play(FadeIn(rot_regras), cascata(regras, shift=UP * 0.15), run_time=1.2)

        estado = ["q1"]
        estado_txt_ref = [estado_txt]
        pos = [0]

        def passo(com_regras=True):
            i = pos[0]
            lido = valores[i]
            idx = next(k for k, r in enumerate(regras_def)
                       if r[0] == estado[0] and r[1] == lido)
            escrito, novo_estado = regras_def[idx][2], regras_def[idx][3]
            moldura = None
            if com_regras:
                moldura = SurroundingRectangle(regras[idx], buff=0.1, color=DOURO,
                                               stroke_width=5, corner_radius=0.12)
                self.play(Create(moldura),
                          destaque(celulas[i], cor=DOURO, buff=0.08), run_time=0.7)
            valores[i] = escrito
            novo_txt = Text(str(escrito), font_size=38, color=BLACK)
            novo_txt.move_to(celulas[i][0].get_center())
            anims = [celulas[i][0].animate.set_fill(
                        color=valor_cor(escrito * 2 - 1), opacity=0.55),
                     FadeOut(celulas[i][1]), FadeIn(novo_txt)]
            if novo_estado != estado[0]:
                novo_estado_txt = Text(novo_estado, font_size=30, color=WHITE)
                novo_estado_txt.move_to(estado_fundo.get_center())
                anims += [FadeOut(estado_txt_ref[0]), FadeIn(novo_estado_txt)]
                estado[0] = novo_estado
                estado_txt_ref[0] = novo_estado_txt
            self.play(*anims, run_time=0.6)
            celulas[i].submobjects[1] = novo_txt
            # Anda: cabeça E estado avançam uma casa juntos (mesmo passo_x).
            pos[0] = min(i + 1, len(valores) - 1)
            dx = (pos[0] - i) * passo_x
            self.play(cabeca.animate.next_to(celulas[pos[0]], UP, buff=0.16),
                      estado_fundo.animate.shift(RIGHT * dx),
                      estado_txt_ref[0].animate.shift(RIGHT * dx),
                      run_time=0.5)
            if moldura is not None:
                self.play(FadeOut(moldura), run_time=0.35)

        for _ in range(5):
            passo()
        self.play(destaque(celulas, cor=DOURO, buff=0.15), run_time=1.1)
        # Máquina universal: a descrição entra NA fita. As mini-casas têm
        # o MESMO passo_x da fita, alinhadas em coluna sob as casas de
        # destino; o rótulo fica ancorado na borda direita da área.
        self.play(FadeOut(regras), FadeOut(rot_regras), run_time=0.6)
        descricao = [0, 1, 1, 0, 1, 0, 1]
        mini = VGroup()
        for v in descricao:
            q = Square(side_length=1.0, color=TEAL,
                       fill_color=valor_cor(v * 2 - 1), fill_opacity=0.55,
                       stroke_width=3)
            t = Text(str(v), font_size=34, color=BLACK).move_to(q.get_center())
            mini.add(VGroup(q, t))
        mini.arrange(RIGHT, buff=passo_x - 1.0)
        centro_destino = (celulas[0].get_center() + celulas[len(descricao) - 1].get_center()) / 2
        mini.move_to([centro_destino[0], -1.45, 0])
        rot_desc = chip("descrição", cor=TEAL, fs=28)
        rot_desc.move_to([AREA_X - rot_desc.width / 2 - 0.1, -1.45, 0])
        seta_desc = Arrow(rot_desc.get_left(), mini.get_right(),
                          buff=0.15, color=TEAL)
        self.play(cascata(mini), FadeIn(rot_desc),
                  Create(seta_desc), run_time=1.1)
        destinos = [celulas[i].get_center() for i in range(len(descricao))]
        self.play(FadeOut(rot_desc), FadeOut(seta_desc),
                  LaggedStart(*[m.animate.move_to(d) for m, d in zip(mini, destinos)],
                              lag_ratio=0.12), run_time=1.4)
        for i, v in enumerate(descricao):
            valores[i] = v
            novo_txt = Text(str(v), font_size=38, color=BLACK)
            novo_txt.move_to(celulas[i][0].get_center())
            celulas[i][0].set_fill(color=valor_cor(v * 2 - 1), opacity=0.55)
            self.remove(celulas[i][1]); self.add(novo_txt)
            celulas[i].submobjects[1] = novo_txt
        volta_x = celulas[0].get_center()[0] - estado_fundo.get_center()[0]
        self.play(FadeOut(mini), cabeca.animate.next_to(celulas[0], UP, buff=0.16),
                  estado_fundo.animate.shift(RIGHT * volta_x),
                  estado_txt_ref[0].animate.shift(RIGHT * volta_x),
                  run_time=0.7)
        pos[0] = 0
        self.play(FadeIn(rot_regras), cascata(regras, shift=UP * 0.15), run_time=0.9)
        for _ in range(3):
            passo()
        self.play(FadeOut(regras), FadeOut(rot_regras), run_time=0.6)
        # Instruções e dados: chips alinhados em coluna sob casas da
        # fita (x derivado das casas), "=" em CENTRO, setas verticais.
        linha_chips = LINHA_BASE + 0.55
        c_inst = chip("instruções", cor=TEAL, fs=32)
        c_inst.move_to([celulas[1].get_center()[0], linha_chips, 0])
        c_dados = chip("dados", cor=SEPIA, fs=32)
        c_dados.move_to([celulas[7].get_center()[0], linha_chips, 0])
        igual = Text("=", font_size=44, color=DOURO).move_to([0, linha_chips, 0])
        seta_i = Arrow(c_inst.get_top(), celulas[1].get_bottom(),
                       buff=0.25, color=TEAL)
        seta_d = Arrow(c_dados.get_top(), celulas[7].get_bottom(),
                       buff=0.25, color=SEPIA)
        self.play(FadeIn(c_inst), FadeIn(c_dados), FadeIn(igual), run_time=0.9)
        self.play(Create(seta_i), Create(seta_d), run_time=0.8)
        self.play(cascata(celulas, anim=lambda c: destaque(c, cor=DOURO, buff=0.06)),
                  run_time=1.4)
        # A máquina segue computando; os chips ficam como base do quadro
        # (sem buraco preto) e só saem no fim.
        self.play(FadeOut(igual), FadeOut(seta_i), FadeOut(seta_d), run_time=0.6)
        for _ in range(2):
            passo(com_regras=False)
        self.wait(1.4)
        self.play(FadeOut(c_inst), FadeOut(c_dados), run_time=0.6)

"""A máquina de 30 toneladas — frente História (Quem construiu isto), sépia/dourado.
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
    caminho = "/tmp/foto-his03-eniac.jpg"
    with open(caminho, "wb") as f:
        f.write(_b64.b64decode(_FOTO_B64))
    img = ImageMobject(caminho)
    img.scale(altura / img.height)
    if img.width > 6.1:
        img.scale(6.1 / img.width)
    return img


DOURO = ManimColor('#E3B341')
SEPIA = ManimColor('#C89B6A')



class Maquina30t(Scene):
    def construct(self):
        # Lógica mostrada: ângulo do projétil -> trajetória -> linha da
        # tabela; válvulas acendendo -> somas por segundo; painéis, cabos
        # e chaves com sinal viajando; 1945 (fim da guerra) antes de 1946.
        abertura(self, "A máquina de 30 toneladas", Text("1946", font_size=32, color=GREY_B))
        img = foto_mobject(altura=4.2).move_to([-3.9, 0.45, 0])
        moldura = SurroundingRectangle(img, buff=0.12, color=DOURO, stroke_width=3)
        cred = Text("Betty Snyder no ENIAC · Exército dos EUA, domínio público", font_size=25, color=GREY_B)
        cred.scale_to_fit_width(4.8)
        cred.move_to([-3.9, -2.35, 0])
        foto = Group(img, moldura, cred)

        def arco_trajetoria(x0, x1, altura, y_base=-0.55, cor=DOURO):
            return ParametricFunction(
                lambda t: np.array([x0 + (x1 - x0) * t,
                                    y_base + altura * 4 * t * (1 - t), 0]),
                t_range=[0, 1], color=cor, stroke_width=5)

        solo = Line([-0.7, -0.55, 0], [6.35, -0.55, 0], color=SEPIA, stroke_width=4)
        rot_traj = Text("trajetória", font_size=30, color=DOURO).move_to([2.8, 2.75, 0])
        arco45 = arco_trajetoria(-0.3, 5.9, 2.5)
        proj = Dot([-0.3, -0.55, 0], color=YELLOW, radius=0.13)
        self.play(FadeIn(foto), Create(solo), Create(arco45),
                  FadeIn(rot_traj), FadeIn(proj), run_time=1.2)          # 3.3
        self.play(MoveAlongPath(proj, arco45), run_time=2.5)             # 5.8
        # A trajetória calculada vira linha de tabela (ângulo -> alcance,
        # alcance como barra, sem inventar número histórico).
        tab_moldura = RoundedRectangle(corner_radius=0.12, width=6.4, height=1.85,
                                       color=SEPIA, stroke_width=3).move_to([2.8, -1.95, 0])
        tab_rot = Text("tabela", font_size=26, color=SEPIA).move_to([0.35, -1.35, 0])
        linha45 = VGroup(Text("45°", font_size=28, color=WHITE).move_to([0.45, -1.95, 0]),
                         Rectangle(width=4.4, height=0.3, color=DOURO,
                                   fill_color=DOURO, fill_opacity=0.85).move_to([3.15, -1.95, 0]))
        self.play(FadeIn(tab_moldura), FadeIn(tab_rot), FadeIn(linha45[0]),
                  GrowFromEdge(linha45[1], LEFT), run_time=1.2)          # 7.0
        arco30 = arco_trajetoria(-0.3, 4.3, 1.7, cor=TEAL)
        proj2 = Dot([-0.3, -0.55, 0], color=TEAL, radius=0.13)
        linha30 = VGroup(Text("30°", font_size=28, color=WHITE).move_to([0.45, -2.5, 0]),
                         Rectangle(width=3.1, height=0.3, color=TEAL,
                                   fill_color=TEAL, fill_opacity=0.85).move_to([2.5, -2.5, 0]))
        self.play(Create(arco30), FadeIn(proj2), run_time=0.6)           # 7.6
        self.play(MoveAlongPath(proj2, arco30), run_time=1.1)            # 8.7
        self.play(FadeIn(linha30[0]), GrowFromEdge(linha30[1], LEFT),
                  run_time=0.8)                                          # 9.5
        cena_traj = VGroup(solo, rot_traj, arco45, arco30, proj, proj2,
                           tab_moldura, tab_rot, linha45, linha30)

        # Válvulas: grade de pontos apagados acendendo em cascata.
        painel = RoundedRectangle(corner_radius=0.15, width=6.6, height=4.5,
                                  color=SEPIA, stroke_width=3).move_to([2.8, 0.55, 0])
        valvulas = VGroup()
        for lin in range(6):
            for col in range(10):
                valvulas.add(Dot([0.05 + col * 0.61, 2.25 - lin * 0.68, 0],
                                 color=GREY_D, radius=0.11))
        rot_valv = Text("18 mil válvulas", font_size=30, color=DOURO).move_to([2.8, -2.15, 0])
        chip30 = chip("30 toneladas", cor=SEPIA, fs=26).move_to([-3.9, -3.05, 0])
        self.play(FadeOut(cena_traj), FadeIn(painel), FadeIn(valvulas),
                  FadeIn(rot_valv), FadeIn(chip30), run_time=1.1)       # 10.6
        self.play(cascata(valvulas,
                          anim=lambda d: d.animate.set_color(DOURO)),
                  run_time=2.2)                                          # 12.8
        # Somas por segundo: contador subindo até 5.000 com pulsos no painel.
        contador = Text("0", font_size=48, color=YELLOW).move_to([2.8, 0.55, 0])
        fundo_cont = RoundedRectangle(corner_radius=0.12, width=3.4, height=1.15,
                                      color=DOURO, fill_color=BLACK,
                                      fill_opacity=0.85, stroke_width=3).move_to([2.8, 0.55, 0])
        rot_somas = Text("somas/s", font_size=28, color=DOURO).move_to([2.8, -2.15, 0])
        self.play(FadeOut(rot_valv), FadeIn(fundo_cont), FadeIn(contador),
                  FadeIn(rot_somas), run_time=0.7)                       # 13.5
        for valor in ("1.000", "2.000", "3.000", "4.000", "5.000"):
            novo_cont = Text(valor, font_size=48, color=YELLOW).move_to([2.8, 0.55, 0])
            self.play(FadeOut(contador), FadeIn(novo_cont), run_time=0.4)
            contador = novo_cont
        # 13.5 + 5 * 0.4 = 15.5
        # Sala de painéis: cabos ligando unidades, sinal viajando, chaves virando.
        cabos = VGroup()
        pares = [(0, 29), (9, 40), (20, 59), (5, 34), (45, 14)]
        for a, b in pares:
            pa, pb = valvulas[a].get_center(), valvulas[b].get_center()
            cabos.add(CubicBezier(pa, pa + RIGHT * 1.1, pb + LEFT * 1.1, pb,
                                  color=TEAL, stroke_width=4))
        chaves = VGroup()
        for i in range(5):
            base = Dot([-0.1 + i * 1.45, -2.85, 0], color=SEPIA, radius=0.09)
            alavanca = Line(base.get_center(), base.get_center() + UP * 0.42,
                            color=WHITE, stroke_width=5)
            chaves.add(VGroup(base, alavanca))
        rot_cabos = Text("painéis · cabos · chaves", font_size=28,
                         color=TEAL).move_to([2.8, 3.15, 0])
        self.play(FadeOut(fundo_cont), FadeOut(contador), FadeOut(rot_somas),
                  Create(cabos), FadeIn(chaves), FadeIn(rot_cabos),
                  run_time=1.6)                                          # 17.1
        pulso = Dot(valvulas[0].get_center(), color=YELLOW, radius=0.15)
        self.play(FadeIn(pulso), MoveAlongPath(pulso, cabos[0]),
                  *[Rotate(c[1], angle=-0.7, about_point=c[0].get_center())
                    for c in chaves], run_time=1.4)                      # 18.5
        pulso2 = Dot(valvulas[20].get_center(), color=YELLOW, radius=0.15)
        self.play(FadeIn(pulso2), MoveAlongPath(pulso2, cabos[2]),
                  img.animate.set_width(img.width * 1.05), run_time=1.2)  # 19.7
        # Linha do tempo: a guerra acaba (1945) antes da apresentação (1946).
        linha_tempo = Line([-0.5, -2.6, 0], [6.1, -2.6, 0], color=SEPIA, stroke_width=4)
        p45 = Dot([0.6, -2.6, 0], color=TEAL, radius=0.14)
        p46 = Dot([5.0, -2.6, 0], color=DOURO, radius=0.14)
        rot45 = VGroup(Text("1945", font_size=30, color=TEAL),
                       Text("fim da guerra", font_size=25, color=GREY_B))
        rot45.arrange(DOWN, buff=0.12).move_to([0.6, -3.25, 0])
        rot46 = VGroup(Text("1946", font_size=30, color=DOURO),
                       Text("apresentação", font_size=25, color=GREY_B))
        rot46.arrange(DOWN, buff=0.12).move_to([5.0, -3.25, 0])
        marcador = Dot([0.6, -2.6, 0], color=YELLOW, radius=0.17)
        self.play(FadeOut(chaves), Create(linha_tempo), FadeIn(p45),
                  FadeIn(rot45), FadeIn(marcador), run_time=1.2)         # 20.9
        self.play(marcador.animate.move_to([5.0, -2.6, 0]),
                  FadeIn(p46), FadeIn(rot46), run_time=2.2)              # 23.1
        self.play(destaque(p46, cor=DOURO), run_time=1.1)                # 24.2
        # Respiro final sem narração: a máquina segue calculando trajetórias
        # e preenchendo a tabela, em vez de foto e número parados.
        cena_painel = VGroup(painel, valvulas, cabos, rot_cabos, pulso, pulso2,
                             linha_tempo, p45, p46, rot45, rot46, marcador)
        solo2 = Line([-0.7, -0.35, 0], [6.35, -0.35, 0], color=SEPIA, stroke_width=4)
        tab2 = RoundedRectangle(corner_radius=0.12, width=6.4, height=2.3,
                                color=SEPIA, stroke_width=3).move_to([2.8, -2.0, 0])
        rot_tab2 = Text("tabela de trajetória", font_size=28,
                        color=DOURO).move_to([2.8, 3.05, 0])
        self.play(FadeOut(cena_painel), FadeIn(solo2), FadeIn(tab2),
                  FadeIn(rot_tab2), run_time=1.0)                        # 25.2
        angulos = [(30, 4.3, 1.7, TEAL, 3.1), (45, 5.9, 2.5, DOURO, 4.4),
                   (60, 5.0, 3.0, SEPIA, 3.8)]
        for i, (ang, x1, alt, cor, larg) in enumerate(angulos):
            arco = arco_trajetoria(-0.3, x1, alt, y_base=-0.35, cor=cor)
            p = Dot([-0.3, -0.35, 0], color=cor, radius=0.13)
            y = -1.45 - i * 0.55
            rotulo = Text(f"{ang}°", font_size=28, color=WHITE).move_to([0.45, y, 0])
            barra = Rectangle(width=larg, height=0.3, color=cor,
                              fill_color=cor, fill_opacity=0.85).move_to(
                                  [0.95 + larg / 2, y, 0])
            self.play(Create(arco), FadeIn(p), run_time=0.5)
            self.play(MoveAlongPath(p, arco), run_time=1.2)
            self.play(FadeIn(rotulo), GrowFromEdge(barra, LEFT), run_time=0.7)
        # 25.2 + 3 * 2.4 = 32.4
        self.play(destaque(tab2, cor=DOURO), run_time=1.2)               # 33.6
        self.wait(1.0)                                                   # 34.6

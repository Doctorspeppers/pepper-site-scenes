"""As seis programadoras — frente História (Quem construiu isto), sépia/dourado.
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



class SeisProgramadoras(Scene):
    def construct(self):
        # Lógica mostrada: cada nome liga um cabo numa unidade da máquina e
        # o sinal passa; calculistas (papel) viram programadoras (cabos);
        # problema grande se decompõe em partes, testa, depura e roda;
        # no fim, o programa assinado pelas autoras.
        abertura(self, "As seis programadoras", Text("1946", font_size=32, color=GREY_B))
        nomes_lista = ["Kay McNulty", "Jean Jennings", "Betty Snyder",
                       "Marlyn Wescoff", "Frances Bilas", "Ruth Lichterman"]
        cores = [SEPIA, DOURO, TEAL, GREEN, SEPIA, DOURO]
        blocos = coluna([caixa(n, cor=c, fs=26) for n, c in zip(nomes_lista, cores)],
                        buff=0.2)
        blocos.move_to([-4.35, 0.35, 0])
        # Máquina à direita: seis unidades, uma para cada programadora.
        unidades = VGroup()
        for i in range(6):
            col, lin = i % 2, i // 2
            unidades.add(RoundedRectangle(
                corner_radius=0.12, width=2.5, height=1.45, color=SEPIA,
                fill_color=SEPIA, fill_opacity=0.08, stroke_width=3).move_to(
                    [1.55 + col * 2.95, 2.15 - lin * 1.85, 0]))
        rot_maquina = Text("ENIAC", font_size=30, color=DOURO).move_to([3.0, 3.25, 0])
        self.play(FadeIn(unidades), FadeIn(rot_maquina), run_time=0.9)   # 3.0
        cabos = VGroup()
        for i, bloco in enumerate(blocos):
            pa = bloco.get_center() + RIGHT * (bloco.width / 2)
            pb = unidades[i].get_center() + LEFT * 1.25
            cabos.add(CubicBezier(pa, pa + RIGHT * 1.3, pb + LEFT * 1.3, pb,
                                  color=cores[i], stroke_width=5))
        # Nomes entram um a um (como a narração os lista), cada um ligando
        # seu cabo e acendendo sua unidade com um pulso.
        for i, bloco in enumerate(blocos):
            pulso = Dot(cabos[i].get_start(), color=YELLOW, radius=0.14)
            self.play(FadeIn(bloco, shift=RIGHT * 0.2), Create(cabos[i]),
                      run_time=0.6)
            self.play(FadeIn(pulso), MoveAlongPath(pulso, cabos[i]),
                      unidades[i].animate.set_fill(DOURO, opacity=0.3),
                      run_time=0.5)
            self.play(FadeOut(pulso), run_time=0.15)
        # 3.0 + 6 * 1.25 = 10.5
        # Calculistas -> programadoras: a tabela de papel vira caminho de cabos.
        papel = RoundedRectangle(corner_radius=0.08, width=3.4, height=0.9,
                                 color=GREY_B, fill_color=WHITE, fill_opacity=0.08,
                                 stroke_width=3).move_to([-4.35, -3.3, 0])
        rot_papel = Text("calculistas", font_size=28, color=GREY_B).move_to(papel.get_center())
        seta = Arrow([-2.45, -3.3, 0], [-1.35, -3.3, 0], buff=0.25,
                     color=DOURO, stroke_width=5)
        rot_prog = Text("programadoras", font_size=28, color=DOURO).move_to([1.15, -3.3, 0])
        self.play(FadeIn(papel), FadeIn(rot_papel), run_time=0.8)        # 13.7
        self.play(Create(seta), FadeIn(rot_prog), run_time=0.9)          # 14.6
        pulsos = VGroup(*[Dot(c.get_start(), color=YELLOW, radius=0.13)
                          for c in cabos])
        self.play(FadeIn(pulsos),
                  *[MoveAlongPath(p, c) for p, c in zip(pulsos, cabos)],
                  run_time=1.2)                                          # 15.8
        self.play(FadeOut(pulsos), run_time=0.4)                         # 16.2
        # Máquina complexa: válvulas acendem dentro das unidades, sinal cruza.
        valvulas = VGroup()
        for unidade in unidades:
            cx, cy = unidade.get_center()[:2]
            for lin in range(2):
                for col in range(4):
                    valvulas.add(Dot([cx - 0.75 + col * 0.5, cy + 0.3 - lin * 0.6, 0],
                                     color=GREY_D, radius=0.09))
        self.play(FadeIn(valvulas), run_time=0.8)                        # 17.0
        self.play(cascata(valvulas,
                          anim=lambda d: d.animate.set_color(DOURO)),
                  run_time=1.8)                                          # 18.8
        pulsos = VGroup(*[Dot(c.get_start(), color=YELLOW, radius=0.13)
                          for c in cabos])
        self.play(FadeIn(pulsos),
                  *[MoveAlongPath(p, c) for p, c in zip(pulsos, cabos)],
                  run_time=1.4)                                          # 17.8
        self.play(FadeOut(pulsos), run_time=0.4)                         # 18.2
        # Decompor, testar, depurar: problema grande -> três partes ligadas;
        # uma parte falha no teste, o cabo é religado e o sinal passa.
        cena_maquina = VGroup(unidades, rot_maquina, cabos, valvulas,
                              papel, rot_papel, seta, rot_prog)
        problema = caixa("problema", cor=RED, w=3.8, fs=34).move_to([2.9, 2.2, 0])
        self.play(FadeOut(cena_maquina), FadeIn(problema), run_time=1.0)  # 19.8
        partes = VGroup(caixa("parte 1", cor=TEAL, w=2.3, fs=32).move_to([0.0, 0.9, 0]),
                        caixa("parte 2", cor=DOURO, w=2.3, fs=32).move_to([2.9, 0.9, 0]),
                        caixa("parte 3", cor=GREEN, w=2.3, fs=32).move_to([5.8, 0.9, 0]))
        ligacoes = VGroup(seta_entre(partes[0], partes[1], cor=GREY_B),
                          seta_entre(partes[1], partes[2], cor=GREY_B))
        rot_decompor = Text("decompor", font_size=32, color=DOURO).move_to([2.9, -0.45, 0])
        self.play(FadeOut(problema), cascata(partes), Create(ligacoes),
                  FadeIn(rot_decompor), run_time=1.4)                   # 21.2
        pulso = Dot(partes[0].get_center(), color=YELLOW, radius=0.15)
        rot_testar = Text("testar", font_size=30, color=TEAL).move_to(rot_decompor.get_center())
        self.play(FadeOut(rot_decompor), FadeIn(rot_testar), FadeIn(pulso),
                  pulso.animate.move_to(partes[1].get_center()), run_time=1.0)  # 22.2
        erro = Text("✕", font_size=44, color=RED).move_to(partes[1].get_center() + UP * 0.85)
        rot_depurar = Text("depurar", font_size=30, color=RED).move_to(rot_testar.get_center())
        self.play(FadeIn(erro), FadeOut(rot_testar), FadeIn(rot_depurar),
                  destaque(partes[1], cor=RED), run_time=1.1)            # 23.3
        certo = Text("✓", font_size=44, color=GREEN).move_to(erro.get_center())
        self.play(FadeOut(erro), FadeIn(certo),
                  pulso.animate.move_to(partes[2].get_center()), run_time=1.1)  # 24.4
        # Autoras do programa: o fluxo pronto, assinado pelos seis nomes.
        cena_partes = VGroup(partes, ligacoes, rot_depurar, certo, pulso)
        moldura = RoundedRectangle(corner_radius=0.15, width=6.4, height=4.6,
                                   color=DOURO, stroke_width=4).move_to([2.9, 0.75, 0])
        fluxo = VGroup(caixa("entrada", cor=SEPIA, w=3.6, fs=32).move_to([2.9, 2.15, 0]),
                       caixa("cálculo", cor=DOURO, w=3.6, fs=32).move_to([2.9, 0.85, 0]),
                       caixa("tabela", cor=GREEN, w=3.6, fs=32).move_to([2.9, -0.45, 0]))
        setas_fluxo = VGroup(seta_entre(fluxo[0], fluxo[1], cor=GREY_B),
                             seta_entre(fluxo[1], fluxo[2], cor=GREY_B))
        rot_autoras = Text("autoras do programa", font_size=30,
                           color=DOURO).move_to([2.9, -2.15, 0])
        self.play(FadeOut(cena_partes), Create(moldura), cascata(fluxo),
                  Create(setas_fluxo), run_time=1.6)                    # 26.0
        self.play(FadeIn(rot_autoras), run_time=0.8)                     # 26.8
        # Respiro final: o programa roda em ciclo, sinal descendo o fluxo e
        # cada nome acendendo na sua vez.
        for i in range(3):
            pulso = Dot(fluxo[0].get_center(), color=YELLOW, radius=0.15)
            self.play(FadeIn(pulso),
                      pulso.animate.move_to(fluxo[1].get_center()),
                      destaque(blocos[i * 2], cor=DOURO), run_time=0.9)
            self.play(pulso.animate.move_to(fluxo[2].get_center()),
                      destaque(blocos[i * 2 + 1], cor=DOURO), run_time=0.9)
            self.play(FadeOut(pulso), run_time=0.3)
        # 26.2 + 3 * 2.1 = 32.5
        self.wait(0.4)                                                   # 32.9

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



def equacao_fermentacao(fs=64, com_atp=False):
    """Equação em Text unicode colorido (sem depender de LaTeX)."""
    partes = [
        Text("C₆H₁₂O₆", font_size=fs, color=GREEN_B),
        Text("⟶", font_size=fs, color=WHITE),
        Text("2 C₂H₅OH", font_size=fs, color=BLUE_B),
        Text("+", font_size=fs, color=WHITE),
        Text("2 CO₂", font_size=fs, color=ORANGE),
    ]
    if com_atp:
        partes.append(Text("+ 2 ATP", font_size=fs, color=YELLOW))
    return VGroup(*partes).arrange(RIGHT, buff=0.35)


class Fermentacao2D(Scene):
    def titulo_secao(self, texto):
        t = Text(texto, font_size=38, color=YELLOW).to_edge(UP, buff=0.45)
        self.play(FadeIn(t, shift=DOWN * 0.2), run_time=0.6)
        return t

    def nota(self, texto, cor=GREY_B):
        n = Text(texto, font_size=28, color=cor)
        if n.width > 12.4:
            n.scale_to_fit_width(12.4)
        n.to_edge(DOWN, buff=0.4)
        self.play(FadeIn(n, shift=UP * 0.15), run_time=0.6)
        return n

    def construct(self):
        abertura(self, "Fermentação alcoólica",
                 Text("fórmulas, açúcares, energia e entropia",
                      font_size=32, color=GREY_B))

        # ---- 1. A equação e o balanço de átomos ----
        tit = self.titulo_secao("1. A equação geral")
        eq = equacao_fermentacao(64)
        eq.move_to(UP * 1.5)
        rotulos = VGroup(
            Text("glicose", font_size=28, color=GREEN_B).next_to(eq[0], DOWN, buff=0.25),
            Text("etanol (álcool)", font_size=28, color=BLUE_B).next_to(eq[2], DOWN, buff=0.25),
            Text("gás carbônico", font_size=28, color=ORANGE).next_to(eq[4], DOWN, buff=0.25),
        )
        self.play(FadeIn(eq, shift=UP * 0.2), run_time=1.2)
        self.play(cascata(rotulos), run_time=1.0)
        self.wait(1.9)

        linhas = [
            ("carbono (C)", "6", "2×2 + 2×1 = 6"),
            ("hidrogênio (H)", "12", "2×6 = 12"),
            ("oxigênio (O)", "6", "2×1 + 2×2 = 6"),
        ]
        tabela = VGroup()
        cab = VGroup(Text("átomo", font_size=26, color=GREY_B),
                     Text("antes", font_size=26, color=GREY_B),
                     Text("depois", font_size=26, color=GREY_B))
        cab.arrange(RIGHT, buff=1.6)
        tabela.add(cab)
        for nome, antes, depois in linhas:
            linha = VGroup(Text(nome, font_size=28),
                           Text(antes, font_size=28, color=GREEN_B),
                           Text(depois, font_size=28, color=BLUE_B))
            linha[1].next_to(linha[0], RIGHT, buff=0.8)
            linha[2].next_to(linha[1], RIGHT, buff=0.8)
            tabela.add(linha)
        tabela.arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        tabela.move_to(DOWN * 1.35)
        self.play(cascata(tabela), run_time=1.4)
        nota = self.nota("Nenhum átomo some: eles só se rearranjam. A equação está balanceada.")
        self.wait(4.0)
        self.play(FadeOut(VGroup(tit, eq, rotulos, tabela, nota)), run_time=0.7)

        # ---- 2. Açúcares: quem fermenta e quem não ----
        tit = self.titulo_secao("2. Nem todo açúcar fermenta")
        dados = [
            ("glicose", "C₆H₁₂O₆ · monossacarídeo", "fermenta direto", GREEN_B),
            ("frutose", "C₆H₁₂O₆ · monossacarídeo", "fermenta direto", GREEN_B),
            ("sacarose", "C₁₂H₂₂O₁₁ · dissacarídeo", "a levedura quebra antes", TEAL_B),
            ("maltose", "C₁₂H₂₂O₁₁ · dissacarídeo", "fermenta, mais devagar", TEAL_B),
            ("lactose", "C₁₂H₂₂O₁₁ · dissacarídeo", "não fermenta", RED_B),
        ]
        blocos = []
        for nome, formula, veredito, cor in dados:
            b = caixa(nome, cor=cor, w=2.5, fs=30)
            f = Text(formula, font_size=25, color=GREY_B)
            v = Text(veredito, font_size=25, color=cor)
            blocos.append(VGroup(b, f, v).arrange(DOWN, buff=0.16))
        grade = VGroup(*blocos[:3]).arrange(RIGHT, buff=0.55)
        grade2 = VGroup(*blocos[3:]).arrange(RIGHT, buff=0.55)
        tudo = VGroup(grade, grade2).arrange(DOWN, buff=0.55)
        tudo.move_to(UP * 0.55)
        self.play(cascata(VGroup(*blocos), run_time=1.8))
        self.wait(1.7)
        nota = self.nota("Monossacarídeo é açúcar simples, de uma unidade. Dissacarídeo são duas unidades ligadas.")
        self.wait(4.2)
        nota2 = trocar_texto(self, nota,
                             "Sacarose e maltose são quebradas por enzimas da levedura. Lactose exigiria lactase, que ela não tem.")
        self.wait(4.4)
        self.play(FadeOut(VGroup(tit, tudo, nota2)), run_time=0.7)

        # ---- 3. Glicólise e o caminho até o etanol ----
        tit = self.titulo_secao("3. O caminho: glicólise e depois")
        etapas = [
            caixa("glicose\nC₆H₁₂O₆", cor=GREEN_B, fs=27),
            caixa("2 piruvato\nC₃H₄O₃", cor=TEAL_B, fs=27),
            caixa("2 acetaldeído\nC₂H₄O", cor=YELLOW_B, fs=27),
            caixa("2 etanol\nC₂H₅OH", cor=BLUE_B, fs=27),
        ]
        fluxo = fileira(etapas, buff=0.85)
        fluxo.move_to(UP * 0.9)
        setas = VGroup(*[seta_entre(etapas[i], etapas[i + 1]) for i in range(3)])
        self.play(cascata(fluxo), run_time=1.2)
        self.play(cascata(setas), run_time=0.9)
        co2 = Text("+ 2 CO₂ escapando como gás", font_size=27, color=ORANGE)
        co2.next_to(etapas[2], DOWN, buff=0.45)
        self.play(FadeIn(co2, shift=DOWN * 0.2), run_time=0.7)
        self.wait(1.9)
        nota = self.nota("Glicólise é a quebra da glicose em duas metades de três carbonos, gerando piruvato.")
        self.wait(4.2)
        nota2 = trocar_texto(self, nota,
                             "Saldo da glicólise: 2 ATP, a adenosina trifosfato, a moeda de energia da célula.")
        self.wait(4.2)
        nota3 = trocar_texto(self, nota2,
                             "Virar etanol recicla o NADH, a nicotinamida adenina dinucleotídeo, para a glicólise continuar.")
        self.wait(4.6)
        self.play(FadeOut(VGroup(tit, fluxo, setas, co2, nota3)), run_time=0.7)

        # ---- 4. Energia: delta G e o gráfico ----
        tit = self.titulo_secao("4. Energia: por que ela acontece")
        eixos = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2],
                     x_length=6.4, y_length=4.2,
                     axis_config={"color": GREY_B, "include_tip": True})
        eixos.move_to(LEFT * 2.9 + DOWN * 0.35)
        rot_x = Text("progresso da reação", font_size=25, color=GREY_B)
        rot_x.next_to(eixos, DOWN, buff=0.25)
        rot_y = Text("energia livre (G)", font_size=25, color=GREY_B)
        rot_y.next_to(eixos, UP, buff=0.2).shift(LEFT * 1.6)
        curva = eixos.plot(lambda x: 8.6 - 6.4 / (1 + np.exp(-(x - 5) * 1.1)),
                           x_range=[0.2, 9.8], color=BLUE_B, stroke_width=5)
        p_ini = Dot(eixos.c2p(0.6, 8.5), color=GREEN_B, radius=0.09)
        p_fim = Dot(eixos.c2p(9.4, 2.3), color=ORANGE, radius=0.09)
        lab_ini = Text("glicose", font_size=25, color=GREEN_B).next_to(p_ini, RIGHT, buff=0.22).shift(UP * 0.32)
        lab_fim = Text("etanol + CO₂", font_size=25, color=ORANGE).next_to(p_fim, DOWN, buff=0.18)
        self.play(Create(eixos), FadeIn(rot_x), FadeIn(rot_y), run_time=1.0)
        self.play(Create(curva), run_time=1.6)
        self.play(FadeIn(p_ini), FadeIn(lab_ini), FadeIn(p_fim), FadeIn(lab_fim), run_time=0.8)
        self.wait(1.7)

        dg = Text("ΔG°′ ≈ −235 kJ/mol", font_size=46, color=YELLOW)
        dg.move_to(RIGHT * 3.6 + UP * 1.35)
        explic = VGroup(
            Text("ΔG é a variação da energia livre", font_size=26),
            Text("de Gibbs. Negativo quer dizer que", font_size=26),
            Text("a reação libera energia e é espontânea.", font_size=26),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        explic.next_to(dg, DOWN, buff=0.45)
        self.play(FadeIn(dg, shift=UP * 0.15), run_time=0.8)
        self.play(cascata(explic), run_time=1.0)
        self.wait(4.0)

        comp = VGroup(
            caixa("fermentação: 2 ATP", cor=ORANGE, fs=27),
            caixa("respiração: ~30 ATP", cor=GREEN_B, fs=27),
        )
        comp = coluna(comp, buff=0.35)
        comp.move_to(RIGHT * 3.6 + DOWN * 1.9)
        self.play(cascata(comp), run_time=1.0)
        nota = self.nota("Sem oxigênio, a levedura aceita render pouco: 2 ATP por glicose, contra cerca de 30 respirando.")
        self.wait(4.4)
        self.play(FadeOut(VGroup(tit, eixos, rot_x, rot_y, curva, p_ini, p_fim,
                                 lab_ini, lab_fim, dg, explic, comp, nota)), run_time=0.7)

        # ---- 5. Entropia ----
        tit = self.titulo_secao("5. Entropia: a desordem ajuda")
        eixos2 = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2],
                      x_length=6.4, y_length=4.2,
                      axis_config={"color": GREY_B, "include_tip": True})
        eixos2.move_to(LEFT * 2.9 + DOWN * 0.35)
        rot_x2 = Text("tempo", font_size=25, color=GREY_B).next_to(eixos2, DOWN, buff=0.25)
        rot_y2 = Text("entropia (S)", font_size=25, color=GREY_B)
        rot_y2.next_to(eixos2, UP, buff=0.2).shift(LEFT * 1.9)
        curva2 = eixos2.plot(lambda x: 1.6 + 7.2 * (1 - np.exp(-x / 3.2)),
                             x_range=[0.2, 9.8], color=ORANGE, stroke_width=5)
        self.play(Create(eixos2), FadeIn(rot_x2), FadeIn(rot_y2), run_time=1.0)
        self.play(Create(curva2), run_time=1.6)
        self.wait(1.5)

        formula = Text("ΔG = ΔH − T·ΔS", font_size=52, color=YELLOW)
        formula.move_to(RIGHT * 3.6 + UP * 1.5)
        explic2 = VGroup(
            Text("ΔH é a variação de entalpia, o calor.", font_size=26),
            Text("ΔS é a variação de entropia, a desordem.", font_size=26),
            Text("T é a temperatura absoluta.", font_size=26),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        explic2.next_to(formula, DOWN, buff=0.45)
        self.play(FadeIn(formula, shift=UP * 0.15), run_time=0.8)
        self.play(cascata(explic2), run_time=1.0)
        self.wait(3.8)

        rng = np.random.default_rng(7)
        bolhas = VGroup(*[
            Dot(RIGHT * 3.6 + np.array([rng.uniform(-1.7, 1.7),
                                        rng.uniform(-0.5, 0.5), 0]),
                color=ORANGE, radius=0.055)
            for _ in range(26)
        ])
        bolhas.move_to(RIGHT * 3.6 + DOWN * 1.85)
        rot_bolhas = Text("CO₂ escapando: moléculas livres, mais desordem",
                          font_size=25, color=ORANGE)
        rot_bolhas.next_to(bolhas, DOWN, buff=0.35)
        self.play(cascata(bolhas, run_time=1.2))
        self.play(FadeIn(rot_bolhas), run_time=0.6)
        nota = self.nota("Uma molécula organizada vira três, e o gás foge. ΔS positivo empurra ΔG para baixo.")
        self.wait(4.6)
        self.play(FadeOut(VGroup(tit, eixos2, rot_x2, rot_y2, curva2, formula,
                                 explic2, bolhas, rot_bolhas, nota)), run_time=0.7)

        # ---- 6. A levedura e o fecho ----
        tit = self.titulo_secao("6. Quem faz: a levedura")
        fatos = VGroup(
            caixa("Saccharomyces cerevisiae", cor=GREEN_B, fs=29),
            caixa("fungo unicelular, a levedura da cerveja e do pão", cor=TEAL_B, fs=26),
            caixa("sem oxigênio, fermenta; com oxigênio, respira", cor=BLUE_B, fs=26),
            caixa("o próprio etanol a mata perto de 12 a 15% de álcool", cor=ORANGE, fs=26),
        )
        fatos = coluna(fatos, buff=0.32)
        fatos.move_to(UP * 0.45)
        self.play(cascata(fatos, run_time=1.6))
        self.wait(4.2)
        self.play(FadeOut(VGroup(tit, fatos)), run_time=0.7)

        eq_final = equacao_fermentacao(54, com_atp=True)
        eq_final.move_to(UP * 0.8)
        resumo = VGroup(
            Text("Açúcar vira álcool e gás, liberando energia.", font_size=30),
            Text("A entropia cresce, o ΔG cai, e a levedura vive disso.", font_size=30),
            Text("pepper.dev.br", font_size=28, color=GREY_B),
        ).arrange(DOWN, buff=0.3)
        resumo.next_to(eq_final, DOWN, buff=0.7)
        self.play(FadeIn(eq_final, shift=UP * 0.2), run_time=1.2)
        self.play(cascata(resumo), run_time=1.2)
        self.wait(4.4)

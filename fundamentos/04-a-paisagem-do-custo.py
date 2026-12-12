from manim import *
import numpy as np

# Guardrail (ver scenes/GUIA-DE-CENAS.md): 1080p60 (padrão da série).
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 60

def abertura(scene, titulo, subtitulo=None):
    """Título de abertura: entra, segura e SAI por completo antes do conteúdo."""
    t = Text(titulo, font_size=44)
    grupo = VGroup(t)
    if subtitulo is not None:
        grupo.add(subtitulo.next_to(t, DOWN, buff=0.35))
    scene.play(FadeIn(grupo, shift=UP*0.3), run_time=0.8)
    scene.wait(0.7)
    scene.play(FadeOut(grupo, shift=UP*0.3), run_time=0.6)


class APaisagemDoCusto(ThreeDScene):
    def construct(self):
        # Título fixo no frame, com FadeOut completo ANTES da superfície entrar.
        title = Text("A paisagem do custo", font_size=44)
        eq = MathTex(r"\theta \leftarrow \theta - \eta\,\nabla\mathcal{L}").next_to(title, DOWN, buff=0.35)
        abertura_grupo = VGroup(title, eq)
        self.add_fixed_in_frame_mobjects(abertura_grupo)
        self.play(FadeIn(abertura_grupo, shift=UP*0.3), run_time=0.8)
        self.wait(0.7)
        self.play(FadeOut(abertura_grupo, shift=UP*0.3), run_time=0.6)
        self.remove_fixed_in_frame_mobjects(abertura_grupo)
        axes = ThreeDAxes(x_range=[-3,3,1], y_range=[-3,3,1], z_range=[0,4,1],
                          x_length=5.2, y_length=5.2, depth=2.4)
        def loss(x,y): return 0.35*(x**2) + 0.9*(y**2) + 0.4
        surface = Surface(lambda u,v: axes.c2p(u, v, loss(u,v)),
                          u_range=[-2.2,2.2], v_range=[-1.7,1.7],
                          resolution=(10,8), fill_opacity=0.55,
                          checkerboard_colors=[BLUE_D, BLUE_E])
        self.set_camera_orientation(phi=62*DEGREES, theta=-38*DEGREES)
        self.play(Create(axes), FadeIn(surface), run_time=2.5)
        self.wait(1.2)
        p = np.array([2.3, 1.7]); path = [p.copy()]
        for _ in range(9):
            grad = np.array([0.7*p[0], 1.8*p[1]])
            p = p - 0.32*grad; path.append(p.copy())
        ball = Sphere(radius=0.2, color=YELLOW, fill_opacity=1).move_to(axes.c2p(path[0][0], path[0][1], loss(*path[0])+0.12))
        self.play(FadeIn(ball)); self.wait(1.0)
        for q in path[1:]:
            self.play(ball.animate.move_to(axes.c2p(q[0], q[1], loss(*q)+0.12)), run_time=0.8, rate_func=smooth)
        # Câmera fixa: rotação ambiente força redraw 3D de todos os frames.
        note = Text("passo certo: desce e pousa no vale", font_size=34, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.add_fixed_in_frame_mobjects(note)
        self.play(Write(note)); self.wait(2.5)
        nota2 = Text("eta grande demais: salta o vale; pequeno demais: rasteja", font_size=32, color=RED).to_edge(DOWN, buff=0.4)
        self.add_fixed_in_frame_mobjects(nota2)
        self.play(FadeOut(note)); self.play(FadeIn(nota2, shift=UP*0.2)); self.wait(3.0)

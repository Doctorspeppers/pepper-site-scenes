"""Remonta só o HIS 01 v2 (cenas refeitas com mecanismo executando).

Usa montar() do montador de História v2 sem regenerar cenas nem TTS,
para não sobrescrever scenes/his01-ada-lovelace-v2/ nem tocar nos
outros reels. Gancho/destino apontam para trechos da Nota G executando.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import montar_reels_historia_v2 as m

cfg = dict(m.POSTS[1])
# Trechos da cena 02 nova: ciclo em execução (valores -> operação -> saída).
cfg["gancho_clip"] = ("02-a-nota-g.mp4", 9.0)
cfg["destino_clip"] = ("02-a-nota-g.mp4", 17.0)
m.montar(1, cfg)

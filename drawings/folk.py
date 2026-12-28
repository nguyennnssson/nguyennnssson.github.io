"""The bodies and wardrobes used in the drawings, and quick ways to put somebody on the page."""
from human import *
import face
from functools import lru_cache
YEL, GRN, RED, BLU, LEAF, ORA, TEA = '#f0b52b', '#2f8064', '#d4432f', '#3b6fb0', '#7da35a', '#ee8a35', '#c97f3c'
rig = lru_cache(None)(lambda kind='male_young', height=1.7: Rig(kind, height))
@lru_cache(None)
def wear(kind, height, what, **k): return garment(rig(kind, height), what, **dict(k))
def outfit(kind='male_young', height=1.7, top={}, low={}): return rig(kind, height), dict(top=wear(kind, height, 'top', **top), low=wear(kind, height, 'low', **low))
HATCH = (4.6, 64, .5)


def one(x, y, k, pose, body, yaw=0, turn=0, pitch=0, hair='short', tone=None, legs=HATCH, w=1.6, more=None, props=None, **kw):
    """one person alone, standing at (x, y) on the page. turn swings the camera round to their front"""
    s = Scene(Cam(x, y, k, turn, pitch)); r, g = body; a = s.person(r, pose, yaw=yaw, hair=hair, **g, **kw); pr = more(s, a) if more else None; s.render(); sketch(s, {(1, TOP_): tone} if tone else None, {(1, LOW_): legs} if legs else None, w=w, props=pr or props); return s, a

"""Pack what we need of the MakeHuman base body (mesh, rig and shape targets, all released CC0) into body/body.npz.
Usage: python3 pack_body.py <makehuman/data>. Only needed once; body.npz is kept."""
import json, os, sys
import numpy as np
D = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); V, F, G, g = [], [], [], ''
for l in open(D + '/3dobjs/base.obj'):
    if l[:2] == 'v ': V.append([float(a) for a in l.split()[1:4]])
    elif l[:2] == 'g ': g = l.split()[1]
    elif l[:2] == 'f ': F.append([int(a.split('/')[0]) - 1 for a in l.split()[1:]]); G.append(g)
V = np.array(V); G = np.array(G); F = np.array([f if len(f) == 4 else f + [f[2]] for f in F])
rig = json.load(open(D + '/rigs/default.mhskel')); wt = json.load(open(D + '/rigs/default_weights.mhw'))['weights']
names = []
while len(names) < len(rig['bones']): names += [b for b, v in rig['bones'].items() if b not in names and (v['parent'] is None or v['parent'] in names)]
jo = lambda b, e: rig['joints'][rig['bones'][b][e]]; W = np.zeros((len(V), len(names)), 'f4')
for i, b in enumerate(names):
    for v, w in wt.get(b, []): W[int(v), i] = w
W /= np.maximum(W.sum(1, keepdims=True), 1e-6); wi = np.argsort(-W, 1)[:, :6]; ww = np.take_along_axis(W, wi, 1); ww /= np.maximum(ww.sum(1, keepdims=True), 1e-6)
def target(p):
    o = np.zeros_like(V, 'f4')
    for l in open(p):
        if l[0] != '#' and l.strip(): a = l.split(); o[int(a[0])] = [float(x) for x in a[1:4]]
    return o
T = {}
M = D + '/targets/macrodetails/'
for s in ('male', 'female'):
    for a in ('young', 'old'):
        T[f'{s}_{a}'] = target(f'{M}asian-{s}-{a}.target') + target(f'{M}universal-{s}-{a}-averagemuscle-averageweight.target'); T[f'{s}_{a}_thin'] = target(f'{M}asian-{s}-{a}.target') + target(f'{M}universal-{s}-{a}-averagemuscle-minweight.target'); T[f'{s}_{a}_strong'] = target(f'{M}asian-{s}-{a}.target') + target(f'{M}universal-{s}-{a}-maxmuscle-averageweight.target')
os.makedirs(H + '/body', exist_ok=True)
np.savez_compressed(H + '/body/body.npz', V=V.astype('f4'), F=F, G=G, names=np.array(names), parent=np.array([names.index(rig['bones'][b]['parent']) if rig['bones'][b]['parent'] else -1 for b in names]), jh=np.array([jo(b, 'head')[:8] if len(jo(b, 'head')) >= 8 else (jo(b, 'head') * 8)[:8] for b in names]), jt=np.array([(jo(b, 'tail') * 8)[:8] for b in names]), wi=wi.astype('i2'), ww=ww, **{'T_' + k: v for k, v in T.items()})

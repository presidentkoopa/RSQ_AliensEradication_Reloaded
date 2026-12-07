#!/usr/bin/env python3
# make_aliens_art.py: the README's art for RSQ Aliens Eradication VR, drawn here from the pack's own meshes.
#   python3 tools/readme_art/make_aliens_art.py            (from the repo root)
# Writes docs/img/:
#   title.gif          the title in the series' REMA lettering (arcade.py, the series' README kit)
#   h2_*.gif           the section headings
#   divider.png        the rule between sections
#   arsenal.png        every gun family, side-on, from its own MD3 at its Ready frame (md3shot.py reads the
#                      modeldef.<gun>.txt block that binds that frame), framed by how it loads
#   loader.png         the P-5000: the cage and both arms (models/weapons/mech, carved by tools/carve_loader.py,
#                      all in mechloader.md3's coordinates), three-quarter view, frame 0
# Not a game tool. Nothing from the TC's pk3 is read; only this repo's models/ and modeldef files.
import os, sys
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import arcade as A
import md3shot as M

ROOT = os.path.dirname(os.path.dirname(HERE)); OUT = os.path.join(ROOT, 'docs', 'img')
GREEN, GOLD, ORANGE, TEAL, RED = (90, 230, 110), (255, 196, 70), (255, 140, 50), (60, 200, 210), (235, 70, 60)
BG, PANEL, EDGE = (8, 14, 12), (18, 28, 24), (40, 120, 70)

# (class, sprite, frame, modeldef file, label, how it loads, colour). Classes and Ready frames from actors/weapons/*.txt;
# the reload paths from zscript/rsr/rsr_guns.zs (RSR magazine guns, HasHandle) and rsr_pump_guns.zs (the shotguns).
GUNS = [
    ('M4A3Pistol_3D', 'MM91', 'A', 'modeldef.pistol.txt', 'M4A3 PISTOL', 'magazine + slide', GOLD),
    ('PulseRifle_3D', 'PULS', 'A', 'modeldef.rifle.txt', 'M41A PULSE RIFLE', 'magazine + handle, pump the launcher', GOLD),
    ('NewShotgun_3D', 'ATSG', 'A', 'modeldef.shotgun.txt', 'M37A2 SHOTGUN', 'shells one by one, pump by hand', ORANGE),
    ('Smartgun_3D', 'SMRT', 'G', 'modeldef.smartgun.txt', 'M56 SMARTGUN', 'drum, gimbal, lock-on', TEAL),
    ('M240Flamethrower_3D', 'FLBF', 'A', 'modeldef.flamethrower.txt', 'M240 FLAMETHROWER', 'fuel tank', TEAL),
    ('Knife_3D', 'ATKN', 'A', 'modeldef.knife.txt', 'COMBAT KNIFE', 'stab and slash by motion', RED),
    ('Satcheler_3D', 'STCF', 'A', 'modeldef.grenade.txt', 'SATCHEL CHARGE', 'throw or place', RED),
]


# After MODELDEF's own Scale (which mirrors x on most of these), these face left; flipped so every muzzle points right.
FLIP = {'M4A3Pistol_3D', 'PulseRifle_3D', 'NewShotgun_3D', 'M240Flamethrower_3D'}


def lift(tile, want=80.0, below=45.0):
    """Brighten a dark skin (the M56's averages 10 of 255) so the drawing reads; colours keep their ratios."""
    a = np.asarray(tile).astype(float); m = a[:, :, 3] > 0
    lum = a[:, :, :3][m].mean() if m.any() else want
    if lum < below:
        a[:, :, :3] = np.clip(a[:, :, :3] * (want / max(lum, 1.0)), 0, 255)
    return Image.fromarray(a.astype(np.uint8), 'RGBA')


def blocks(f):
    bl = M.modeldef_blocks([os.path.join(ROOT, f)])
    for b in bl:                                    # "Models\Weapons\rifle" -> models/weapons/rifle (the repo's case)
        b['path'] = b['path'].replace('\\', '/').lower()
    return bl


def gun_tile(cls, spr, frm, f, W, H):
    tris = M.gun_tris(ROOT, blocks(f), cls, spr, frm)
    if not tris:
        raise SystemExit('no triangles for %s %s %s' % (cls, spr, frm))
    return lift(M.shot(tris, W, H, flip=cls in FLIP))


def arsenal():
    TW, TH, COLS, GAP, Mg, LAB = 300, 150, 4, 14, 26, 52
    head = A.rema_text('THE ARSENAL', 'green', cell=3)
    rows = (len(GUNS) + 1 + COLS - 1) // COLS
    W = 2 * Mg + COLS * TW + (COLS - 1) * GAP; top = Mg + head.height + 18
    H = top + rows * (TH + LAB + GAP) + 50
    im = Image.new('RGBA', (W, H), BG + (255,)); A.frame_box(im, (0, 0, W - 1, H - 1), EDGE, w=3)
    im.alpha_composite(head, ((W - head.width) // 2, Mg))
    cells = [(g[4], g[5], g[6], gun_tile(*g[:4], TW, TH)) for g in GUNS]
    cells.append(('P-5000 POWER LOADER', 'wear it: claw, crush, arc, torch', GREEN, loader_view(TW, TH)))
    for k, (name, how, col, tile) in enumerate(cells):
        c, r = k % COLS, k // COLS; x, y = Mg + c * (TW + GAP), top + r * (TH + LAB + GAP)
        A.frame_box(im, (x - 3, y - 3, x + TW + 2, y + TH + 2), col, w=3, fill=PANEL)
        im.alpha_composite(tile, (x, y))
        A.small(im, (x + TW // 2, y + TH + 12), name, A.mix(col, (255, 255, 255), 0.35), cell=2, anchor='m', shadow=(0, 0, 0))
        A.small(im, (x + TW // 2, y + TH + 34), how, (170, 190, 180), cell=2, anchor='m')
    ky = H - 40; x = Mg
    for col, txt in ((GOLD, 'magazine by hand'), (ORANGE, 'shells by hand'), (TEAL, 'drum / tank by hand'),
                     (RED, 'melee and thrown'), (GREEN, 'worn')):
        A.frame_box(im, (x, ky, x + 14, ky + 14), col, w=3); x += 22
        x += A.small(im, (x, ky + 8), txt, (210, 225, 215), cell=2) + 24
    A.small(im, (W - Mg, ky + 8), "drawn from the pack's own meshes", (120, 150, 135), cell=2, anchor='r')
    im.convert('RGB').save(os.path.join(OUT, 'arsenal.png'), optimize=True)


def loader_tris():
    """The cage, the roof grate and both arms at frame 0, in mechloader.md3's own centimetres (x fwd, y left, z up)."""
    mech = os.path.join(ROOT, 'models', 'weapons', 'mech')
    tris = []
    for mdl, skins in (('loader_cage.md3', ['loader_upper.png', 'loader_grate.png']),
                       ('loader_arm_r.md3', ['loader_upper.png']), ('loader_arm_l.md3', ['loader_upper.png'])):
        for si, s in enumerate(M.read_md3(os.path.join(mech, mdl))):
            t = M.texture(os.path.join(mech, skins[min(si, len(skins) - 1)])); h, w = t.shape[:2]
            V = s['xyz'][0]
            for tri in s['tri']:
                uv = s['st'][tri].mean(0)
                tris.append((V[tri[0]], V[tri[1]], V[tri[2]], t[int((uv[1] % 1) * (h - 1)), int((uv[0] % 1) * (w - 1))]))
    return tris


def loader_view(W, H, yaw=-35.0, pitch=18.0, ss=3):
    """Three-quarter view from in front and to the right, a little above. Flat-shaded, back to front."""
    tris = loader_tris()
    P = np.array([[t[0], t[1], t[2]] for t in tris], float)          # (N, 3, 3) x fwd, y left, z up
    a, p = np.radians(yaw), np.radians(pitch)
    # camera looks back along -x (from the front); yaw turns it round z, pitch tips it down
    Rz = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
    Q = P @ Rz.T
    sx, up, dp = -Q[:, :, 1], Q[:, :, 2], Q[:, :, 0]                  # screen right = -y (the right side), depth = x
    up, dp = up * np.cos(p) - dp * np.sin(p), up * np.sin(p) + dp * np.cos(p)
    S = np.stack([sx, up, dp], -1)
    x0, x1, y0, y1 = S[:, :, 0].min(), S[:, :, 0].max(), S[:, :, 1].min(), S[:, :, 1].max()
    k = min((W - 12) / (x1 - x0), (H - 12) / (y1 - y0)) * ss
    ox = (W * ss - (x1 - x0) * k) / 2 - x0 * k; oy = (H * ss + (y1 - y0) * k) / 2 + y0 * k
    img = Image.new('RGBA', (W * ss, H * ss), (0, 0, 0, 0)); dr = ImageDraw.Draw(img)
    n = np.cross(S[:, 1] - S[:, 0], S[:, 2] - S[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-12
    L = np.array([0.4, 0.7, 0.6]); L /= np.linalg.norm(L)
    for i in np.argsort(S[:, :, 2].mean(1)):                           # nearest the viewer (high depth) last
        s = 0.35 + 0.65 * abs(float(n[i] @ L))
        rgb = tuple(int(min(255, v * s * 1.25)) for v in tris[i][3])
        dr.polygon([(ox + q[0] * k, oy - q[1] * k) for q in S[i]], fill=rgb + (255,))
    return img.resize((W, H), Image.LANCZOS)


def loader_card():
    W, H = 900, 420
    im = Image.new('RGBA', (W, H), BG + (255,)); A.frame_box(im, (0, 0, W - 1, H - 1), EDGE, w=3)
    head = A.rema_text('P-5000', 'amber', cell=3)
    im.alpha_composite(head, (24, 22))
    im.alpha_composite(loader_view(560, 380), (W - 580, 22))
    y = 40 + head.height
    for t, c in (('Your arms are its arms.', (235, 240, 230)), ('', None),
                 ('Swing: 100 damage, knocked aside, stunned', GOLD), ('Claw: grab, carry, crush', GOLD),
                 ('Grip + trigger: throw, or ram', GOLD), ('Off arm: arc that chains', TEAL),
                 ('Off alt: welding torch', TEAL), ('Cage takes part of every hit', GREEN),
                 ('Walk at 0.35 speed', GREEN)):
        if c: A.small(im, (30, y), t, c, cell=2)
        y += 26
    A.small(im, (30, H - 26), 'cage and arms from models/weapons/mech', (120, 150, 135), cell=1)
    im.convert('RGB').save(os.path.join(OUT, 'loader.png'), optimize=True)


HEADS = {'install': 'INSTALL', 'the-guns': 'THE GUNS', 'reloading': 'RELOADING', 'two-guns': 'TWO GUNS',
         'smartgun': 'THE SMARTGUN', 'loader': 'POWER LOADER', 'melee': 'KNIFE & FIST', 'shooting': 'SHOOTING',
         'options': 'OPTIONS', 'under-the-hood': 'UNDER THE HOOD', 'status': 'STATUS', 'credits': 'CREDITS'}


def headings():
    for name, text in HEADS.items():
        A.save_gif(A.rema_frames(text, 'green', cell=3), A.DURS, os.path.join(OUT, 'h2_%s.gif' % name))
    A.save_gif(A.rema_frames('ALIENS VR', 'green', cell=4, stretch=False), A.DURS, os.path.join(OUT, 'title.gif'))


def divider():
    W = 900; im = Image.new('RGBA', (W, 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x in range(W):
        t = 1 - abs(x - W / 2) / (W / 2); d.line((x, 4, x, 5), fill=A.mix((10, 30, 20), (90, 255, 130), t) + (int(255 * t),))
    im.save(os.path.join(OUT, 'divider.png'), optimize=True)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); headings(); divider(); arsenal(); loader_card()
    tot = 0
    for f in sorted(os.listdir(OUT)):
        n = os.path.getsize(os.path.join(OUT, f)); tot += n; print(f, Image.open(os.path.join(OUT, f)).size, n)
    print('total', tot)

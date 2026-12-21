# Il pandoro: papà spolvera lo zucchero a velo, starnuto -> papà tutto bianco. Gigi: "quest'anno il pandoro sei tu!"
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 650
TX, TY = 915, FL - 250
def SHAKE(): return m('shake')
SNZ_OFF = 0.55
def SNZ(): return m('P2_end') - SNZ_OFF
HOLD_L = ((-160, Y - 520), (-235, Y - 630), -1.75, 'open', -1, .6, .1)
import numpy as _np
def whiten(pat, k):
    sf = pat.get_surface(); sf.flush()
    a = _np.ndarray((sf.get_height(), sf.get_stride() // 4, 4), _np.uint8, buffer=sf.get_data())
    al = a[..., 3].astype(_np.int32)
    mx = a[..., :3].max(axis=2).astype(_np.int32)
    m_ = (al > 0) & (mx * 255 > 60 * _np.maximum(al, 1))
    for ch in range(3):
        v = a[..., ch].astype(_np.int32); v2 = v + ((al - v) * k).astype(_np.int32)
        a[..., ch] = _np.where(m_, v2, v).astype(_np.uint8)
    sf.mark_dirty()
def table():
    rrect(c, TX - 200, TY, 400, 34, 10); fs('#A1887F', 6)
    c.rectangle(TX - 200, TY - 4, 400, 14); c.set_source_rgb(*hexc('#E53935')); c.fill()
    for k in range(10): c.rectangle(TX - 200 + k * 40, TY - 4, 20, 14); c.set_source_rgb(1, 1, 1); c.fill()
    for sd in (-1, 1): rrect(c, TX + sd * 160 - 12, TY + 30, 24, FL - TY - 30, 6); fs('#8D6E63', 5)
def sugar_amt(t):
    a = .25 + .75 * seg(t, SHAKE() + .1, SHAKE() + 1.4) if t >= SHAKE() else 0.0
    if t >= SNZ(): a *= 1 - seg(t, SNZ(), SNZ() + .2)   # lo starnuto si porta via lo zucchero
    return a
def pandoro(x, y, t):
    # piatto
    ellipse(c, x, y + 6, 120, 22); fs('#FFFFFF', 5)
    # corpo a stella (tronco di cono con costole)
    c.move_to(x - 95, y); c.line_to(x - 40, y - 230); c.curve_to(x - 20, y - 250, x + 20, y - 250, x + 40, y - 230); c.line_to(x + 95, y); c.close_path(); fs('#F2B33D', 6)
    for k in (-2, -1, 0, 1, 2):
        c.move_to(x + k * 38, y - 4); c.line_to(x + k * 15, y - 236); c.set_source_rgb(*hexc('#C98A1E')); c.set_line_width(5); c.stroke()
    c.move_to(x - 70, y - 40); c.line_to(x - 30, y - 200); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(8); c.stroke()
    a = sugar_amt(t)
    if a > 0:
        # cappa di zucchero che cola sui fianchi
        c.move_to(x - 44 - 12 * a, y - 228 + 40 * a)
        for k in range(7):
            xx = x - 44 - 12 * a + (88 + 24 * a) * (k + .5) / 7
            c.line_to(xx, y - 228 + (40 + 30 * (k % 2)) * a)
        c.line_to(x + 44 + 12 * a, y - 228 + 40 * a)
        c.curve_to(x + 30, y - 262 - 20 * a, x - 30, y - 262 - 20 * a, x - 44 - 12 * a, y - 228 + 40 * a); c.close_path()
        c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
def setaccio(x, y, rot):
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -8, -10, 90, 18, 8); fs('#8D6E63', 4)
    ellipse(c, -70, 0, 62, 30); fs('#B0BEC5', 6)
    ellipse(c, -70, -4, 48, 20); c.set_source_rgb(*hexc('#ECEFF1')); c.fill()
    for k in range(-3, 4):
        c.move_to(-70 + k * 12, -20); c.line_to(-70 + k * 12, 14); c.set_source_rgba(.4, .45, .5, .6); c.set_line_width(2); c.stroke()
    c.restore()
def sieve_pos(t):
    h = hand(PH, 'L')
    sx, sy = (h[0] + 10, h[1] - 10) if h else (TX + 120, TY - 380)
    if SHAKE() <= t < SNZ() - .9:
        sx += 16 * math.sin(t * 28); sy += 5 * math.cos(t * 28)
    return sx, sy
def back(t, G, A):
    c.push_group()          # papà disegnato in un gruppo: poi lo "imbianchiamo"
def front_(t):
    pat = c.pop_group()
    PH[:] = list(HAND_LOG); del HAND_LOG[:]
    if t >= SNZ():
        whiten(pat, ease_io(seg(t, SNZ() + .05, SNZ() + .45)) * .85)
    c.set_source(pat); c.paint()
    table(); pandoro(TX, TY - 6, t)
def props_(t, G, A):
    del HAND_LOG[:]
    sx, sy = sieve_pos(t)
    if m('P1') <= t < SNZ() + .1:
        setaccio(sx, sy, -.15)
    # nevicata di zucchero dal setaccio
    if SHAKE() + .05 <= t < SNZ() - .9:
        for i in range(26):
            ph = (t * 1.6 + i * .137) % 1
            x = sx - 70 + 50 * math.sin(i * 7.1) + 8 * math.sin(t * 4 + i)
            y = sy + 10 + ph * (TY - 240 - sy)
            ellipse(c, x, y, 4 + i % 3, 4 + i % 3); c.set_source_rgba(1, 1, 1, .95); c.fill()
    hx, hy = head_of('papa', A['x'], A['S'])
    if t >= SNZ():
        # nuvola dello starnuto che avvolge papà e poi si dirada
        u = seg(t, SNZ() - .05, SNZ() + 1.3)
        if u < 1:
            al = 1 - ease_io(seg(t, SNZ() + .5, SNZ() + 1.3))
            g = ease_out_back(min(1, u * 2.5), 1.3)
            cx0, cy0 = (A['x'] + TX) / 2 + 110, hy + 140
            pts = [(cx0 + 230 * g * math.cos(i * .785) * 1.25, cy0 + 170 * g * math.sin(i * .785), 95 * g + 10) for i in range(8)] + [(cx0, cy0, 170 * g + 10)]
            c.push_group()
            for (x, y, r) in pts: ellipse(c, x, y, r + 7, r + 7); c.set_source_rgb(.72, .74, .78); c.fill()
            for (x, y, r) in pts: ellipse(c, x, y, r, r); c.set_source_rgb(1, 1, 1); c.fill()
            for (x, y, r) in pts[:4]: ellipse(c, x - r * .3, y - r * .35, r * .35, r * .22); c.set_source_rgb(.93, .95, 1); c.fill()
            c.pop_group_to_source(); c.paint_with_alpha(al)
            if t < SNZ() + .6:
                kk = ease_out_back(seg(t, SNZ(), SNZ() + .25), 1.7)
                text(c, 'ETCIÙ!', TX + 170, TY - 470, 110 * kk + 1, '#FFFFFF', '#5D4037', 9)
        # mucchietto di zucchero in testa a papà
        k = ease_out_back(seg(t, SNZ() + .3, SNZ() + .6), 1.5)
        if k > .01:
            S = A['S'] * .7; ty = hy - 128 * S + A.get('jy', 0)
            c.move_to(hx - 95 * S * k, ty + 30 * S); c.curve_to(hx - 70 * S * k, ty - 70 * S * k, hx + 70 * S * k, ty - 70 * S * k, hx + 95 * S * k, ty + 30 * S)
            c.curve_to(hx + 40 * S, ty + 45 * S, hx - 40 * S, ty + 45 * S, hx - 95 * S * k, ty + 30 * S); c.close_path()
            c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        # granelli che cadono ancora
        for i in range(14):
            ph = (t * .9 + i * .21) % 1
            x = A['x'] - 120 + (i * 53) % 240; y = hy - 60 + ph * 700
            ellipse(c, x, y, 3, 3); c.set_source_rgba(1, 1, 1, .9); c.fill()
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=.5, brows=BROWS['raised'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['st'].update(look=.9, smile=.6, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
def p_p1(G, A, t):
    A['st'].update(smile=.9, lid=.2, brows=BROWS['raised'], armL=HOLD_L)
    G['st'].update(armR=G2['rest']['R'], smile=.8)
def p_shake(G, A, t):
    A['st'].update(look=-1, smile=.8, brows=BROWS['raised'], armL=HOLD_L)
    G['st'].update(smile=1, lid=.2, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
def p_p2(G, A, t):
    u = seg(t, m('P2'), SNZ())
    A['st'].update(smile=-.2, lid=.6 * u, brows=BROWS['worried'], look=-.3, armL=HOLD_L)
    A['jy'] = -10 * u
    G['st'].update(smile=-.2, brows=BROWS['puzzled'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_snz(G, A, t):
    if t < SNZ(): return
    A['jy'] = 26 * math.sin(math.pi * seg(t, SNZ(), SNZ() + .3)) - 0
    A['st'].update(lid=.9 if t < SNZ() + .4 else .2, smile=-.4, shockface=False, brows=BROWS['shock'] if t > SNZ() + .6 else BROWS['worried'], look=-.6, armL=ADULT['rest']['L'])
    G['st'].update(shockface=True, smile=-.2, brows=BROWS['shock'], armL=G2['shock']['L'], armR=G2['shock']['R'])
def p_g2(G, A, t):
    A['jy'] = 0
    A['st'].update(lid=.3, smile=-.3, brows=BROWS['worried'], look=-.8)
    G['st'].update(shockface=False, smile=.9, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
SPEC = dict(bg=bg_cucina, back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['G1', 'P1', 'P2', 'G2'], spk=['gigi', 'papa', 'papa', 'gigi'], punch='G2', props=props_,
            poses=[('j87_in', p_in), ('P1', p_p1), ('shake', p_shake), ('P2', p_p2), ('P2', p_snz), ('G2', p_g2)],
            cam=[('j87_in', (1.0, 920, 540)), (lambda: m('shake') - .05, (1.15, 1040, 560)), (lambda: SNZ() - .1, (1.0, 960, 540)),
                 (lambda: SNZ() + 1.4, (1.2, 1080, 520)), (lambda: m('G2') + .05, (1.05, 930, 540))],
            burst=(880, 290, 'PANDORO!', '#F2B33D'))
SEQ = [('mark','j87'),('mark','j87_in'),('pause',0.4),
 ('line','gigi',"Papà, mi metti lo zucchero a velo sul pandoro?",'G1'),('pause',0.25),
 ('line','papa',"Certo! Adesso ci faccio nevicare sopra!",'P1'),('pause',0.1),('mark','shake'),('pause',1.6),
 ('line','papa',"Ah... ah... ETCIÙ!",'P2'),('sfx','swipe',-0.5),('sfx','boing',0.0),('pause',1.4),
 ('line','gigi',"Papà... quest'anno il pandoro sei tu!",'G2'),('sfx','rimshot',0.25),('pause',2.2),('mark','j87_end'),('pause',1.1)]

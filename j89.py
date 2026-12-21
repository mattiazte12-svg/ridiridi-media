# Il pacco scosso: papà scuote il regalo "è un maglione!" -> dentro i bicchieri della nonna in pezzi. Gigi: "Adesso è un puzzle!"
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 640
HOLD_L = ((-170, Y - 470), (-250, Y - 520), -2.6, 'open', -1, .5, .2)
def SHAKE(): return m('shake')
def OPEN(): return m('open')
def box_pos(t):
    h = hand(PH, 'L')
    x, y = (h[0] - 40, h[1] - 10) if h else (980, 560)
    if SHAKE() <= t < OPEN():
        u = t - SHAKE()
        x += 28 * math.sin(u * 26) * (1 if (u % .9) < .55 else .2); y += 8 * math.cos(u * 26)
    return x, y
def shard(x, y, r, a, col):
    c.save(); c.translate(x, y); c.rotate(a)
    c.move_to(-r, r * .4); c.line_to(0, -r); c.line_to(r * .7, r * .6); c.close_path()
    c.set_source_rgba(*hexc(col), .85); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.move_to(-r * .3, r * .1); c.line_to(0, -r * .5); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(3); c.stroke()
    c.restore()
def gift_box(x, y, s, lid_off=0.0, lid_rot=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -95, -60, 190, 130, 8); fs('#E53935', 6)
    c.rectangle(-12, -60, 24, 130); c.set_source_rgb(*hexc('#FFD54F')); c.fill()
    c.save(); c.translate(0, -60 - lid_off); c.rotate(lid_rot)
    rrect(c, -105, -26, 210, 32, 6); fs('#C62828', 6); c.rectangle(-12, -26, 24, 32); c.set_source_rgb(*hexc('#FFD54F')); c.fill()
    ellipse(c, -22, -40, 24, 14); fs('#FFD54F', 4); ellipse(c, 22, -40, 24, 14); fs('#FFD54F', 4)
    c.restore(); c.restore()
SH = [(-70, 1.1, '#B3E5FC'), (-35, .4, '#E1F5FE'), (0, 2.0, '#B3E5FC'), (30, .9, '#81D4FA'), (65, 2.6, '#E1F5FE'), (-55, 1.7, '#81D4FA'), (15, 3.0, '#B3E5FC'), (50, .2, '#E1F5FE')]
def back(t, G, A):
    xmas_tree(560)
def props_(t, G, A):
    del HAND_LOG[:]
    x, y = box_pos(t)
    if t < OPEN():
        gift_box(x, y, .9)
        if SHAKE() <= t:
            u = (t - SHAKE()) % .9; n = int((t - SHAKE()) / .9)
            if u < .5:
                text(c, ['CLINK!', 'CRASH!', 'CLINK!'][n % 3], x + (90 if n % 2 else -90), y - 150, 52, '#FFFFFF', '#0288D1', 6)
    else:
        u = seg(t, OPEN(), OPEN() + .5)
        gift_box(x, y, .9, 120 * ease_io(u), 1.2 * u)
        # cocci che saltano fuori e cadono a terra
        for i, (dx, a0, col) in enumerate(SH):
            v = min(t - OPEN(), 1.2)
            sx = x + dx * (1 + 1.2 * v); sy = y - 60 - 420 * v + 700 * v * v
            if sy > FL - 20: sy = FL - 20 - (i % 3) * 8
            shard(sx, sy, 34 + (i % 3) * 8, a0 + (t - OPEN()) * 4 * (1 if sy < FL - 30 else 0), col)
        if t < OPEN() + .7:
            k = ease_out_back(seg(t, OPEN(), OPEN() + .25), 1.6)
            text(c, 'CRASH!', x, y - 220, 100 * k + 1, '#FFFFFF', '#0288D1', 9)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=.8, brows=BROWS['raised'], armL=HOLD_L, armR=ADULT['rest']['R'])
    G['st'].update(look=.9, smile=.6, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_shake(G, A, t):
    A['st'].update(smile=1, lid=.3, brows=BROWS['raised'], look=-.5)
    G['st'].update(smile=-.3, brows=BROWS['worried'] if 'worried' in BROWS else BROWS['puzzled'], armL=G2['shock']['L'] if (t - SHAKE()) % .9 < .55 else G2['rest']['L'])
def p_p1(G, A, t):
    A['st'].update(smile=1, lid=.2, brows=BROWS['raised'], look=-.9)
def p_open(G, A, t):
    A['st'].update(shockface=t < OPEN() + 1.2, smile=-.4, brows=BROWS['shock'], armR=ADULT['shock']['R'], look=-.6)
    G['st'].update(shockface=t < OPEN() + 1.0, brows=BROWS['shock'], armL=G2['shock']['L'], armR=G2['shock']['R'])
def p_g1(G, A, t):
    A['st'].update(shockface=False, smile=-.4, brows=BROWS['worried'] if 'worried' in BROWS else BROWS['puzzled'], armR=ADULT['rest']['R'])
    G['st'].update(shockface=False, smile=.5, lid=.3, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'G1'], spk=['papa', 'gigi'], punch='G1', props=props_,
            poses=[('j89_in', p_in), ('shake', p_shake), ('P1', p_p1), ('open', p_open), ('G1', p_g1)],
            cam=[('j89_in', (1.0, 920, 540)), (lambda: m('shake') - .05, (1.2, 1020, 560)), (lambda: m('open') - .05, (1.0, 930, 560)),
                 (lambda: m('G1') - .05, (1.05, 900, 540))],
            burst=(880, 290, 'PUZZLE!', '#0288D1'))
SEQ = [('mark','j89'),('mark','j89_in'),('pause',0.3),('mark','shake'),('pause',2.0),
 ('line','papa',"Fammi indovinare... è un maglione!",'P1'),('pause',0.3),('mark','open'),('pause',1.4),
 ('line','gigi',"Papà... questi erano i bicchieri della nonna! Adesso è un puzzle!",'G1'),('sfx','rimshot',0.25),('pause',2.2),('mark','j89_end'),('pause',1.1)]

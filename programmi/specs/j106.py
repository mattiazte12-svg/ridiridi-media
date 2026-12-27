# Il tappeto elastico di Gigi: papà "solo un salto!" -> vola via e atterra dentro l albero di Natale (stella in testa)
# -> "Gigi... mi aiuti a scendere?" -> Gigi: "sei diventato una decorazione di Natale!" -> Gigi accende le luci: naso rosso lampeggiante
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 720
TJ = 70                      # papà in piedi sul telo
TX = 400                     # albero di Natale
IN_JY = 40                   # papà dentro l'albero
UP = ADULT['shock']['L'], ADULT['shock']['R']
def SUPER(): return m('super')
def LAND(): return SUPER() + 1.0
def LIGHT(): return m('G2_end') + .35
def bounce_h(t):
    if t < m('P1'): return 70
    if t < m('P1_end'): return 70 + 60 * seg(t, m('P1'), m('P1_end'))
    return 130
def papa_pos(t):
    if t < SUPER():
        return AX, TJ + bounce_h(t) * abs(math.sin(t * 5.2))
    if t < SUPER() + .4:
        u = seg(t, SUPER(), SUPER() + .4); return AX, TJ + 700 * math.sin(u * math.pi / 2)
    if t < LAND():
        u = seg(t, SUPER() + .4, LAND()); return AX + (TX - AX) * ease_io(u), 770 - (770 - IN_JY) * u * u
    v = t - LAND()
    return TX, IN_JY + 30 * math.sin(v * 12) * math.exp(-v * 4)
def squash(t):
    x, j = papa_pos(t)
    return max(0, 1 - (j - TJ) / 40) if (x == AX and j < TJ + 40) else 0
def trampoline_back(t):
    ellipse(c, AX, FL - 70, 260, 46); fs('#263238', 6)
    ellipse(c, AX, FL - 70 + 18 * squash(t), 230, 34); c.set_source_rgb(*hexc('#1E88E5')); c.fill()
def trampoline_front(t):
    for d in (-210, -80, 80, 210):
        c.move_to(AX + d, FL - 50); c.line_to(AX + d * 1.05, FL - 4); c.set_source_rgb(*hexc('#263238')); c.set_line_width(12); c.stroke()
    c.save(); c.translate(AX, FL - 70); c.scale(1, .18); c.arc(0, 0, 260, 0, math.pi); c.restore()
    c.set_source_rgb(*hexc('#FF7043')); c.set_line_width(14); c.stroke()
BALLS = ((-150, 760, '#E53935'), (120, 790, '#FFD54F'), (-90, 610, '#42A5F5'), (100, 640, '#EC407A'), (-40, 470, '#FFFFFF'), (60, 500, '#E53935'), (0, 720, '#42A5F5'))
def big_tree(t):
    sh = 0
    if t >= LAND(): sh = .05 * math.sin((t - LAND()) * 20) * math.exp(-(t - LAND()) * 3)
    c.save(); c.translate(TX, FL); c.rotate(sh); c.translate(-TX, -FL)
    rrect(c, TX - 34, FL - 90, 68, 90, 8); fs('#8D6E63', 6)
    for (y0, y1, w) in ((560, FL - 80, 270), (440, 700, 210), (330, 560, 150)):
        c.move_to(TX, y0); c.line_to(TX - w, y1); c.line_to(TX + w, y1); c.close_path(); fs('#2E7D32', 7)
    on = t >= LIGHT()
    for i, (dx, dy, col) in enumerate(BALLS):
        r = 20
        if on and int(t * 6 + i) % 2: ellipse(c, TX + dx, dy, 34, 34); c.set_source_rgba(*hexc(col), .35); c.fill()
        ellipse(c, TX + dx, dy, r, r); fs(col, 4)
    c.restore()
def star_nose(t):
    def hk(hy):
        if t < LAND(): return
        k = ease_out_back(seg(t, LAND() + .1, LAND() + .4), 1.8)
        c.save(); c.translate(0, hy - 250); c.scale(k + .01, k + .01); c.rotate(.15 * math.sin(t * 3))
        c.move_to(0, -70)
        for i in range(1, 10):
            a = -math.pi / 2 + i * math.pi / 5; r = 70 if i % 2 == 0 else 30
            c.line_to(r * math.cos(a), r * math.sin(a))
        c.close_path(); fs('#FFD54F', 6); c.restore()
        if t >= LIGHT():
            on = int(t * 6) % 2 == 0
            ellipse(c, 0, hy + NOSE_Y, 34, 30); fs('#E53935' if on else '#FF8A80', 4)
            if on: ellipse(c, 0, hy + NOSE_Y, 60, 55); c.set_source_rgba(1, .2, .2, .25); c.fill()
    return hk
NOSE_Y = 45
def back(t, G, A):
    trampoline_back(t)
    A['st']['outfit'] = dict(hat=star_nose(t))
def front_(t):
    front_capture(t)
    trampoline_front(t)
    big_tree(t)
def props_(t, G, A):
    del HAND_LOG[:]
    if SUPER() <= t < SUPER() + .6:
        k = ease_out_back(seg(t, SUPER(), SUPER() + .2), 1.7)
        text(c, 'BOOOING!', AX - 330, 700, 90 * k + 1, '#FFFFFF', '#1E88E5', 9)
    if LAND() <= t < LAND() + .8:
        text(c, 'CRASH!', TX + 250, 330, 90 * ease_out_back(seg(t, LAND(), LAND() + .2), 1.6) + 1, '#FFFFFF', '#2E7D32', 8)
        for j in range(8):
            a = j * .8; u = seg(t, LAND(), LAND() + .8)
            ellipse(c, TX + 300 * u * math.cos(a), 500 - 250 * u * math.sin(a) + 500 * u * u, 10, 10); fs('#43A047', 2)
    if LIGHT() <= t < LIGHT() + .7:
        text(c, 'CLICK!', GX + 120, 560, 60, '#FFFFFF', '#FBC02D', 6)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['x'], A['jy'] = papa_pos(t)
    up = A['jy'] > TJ + 30
    A['st']['lean'] = .05 * math.sin(t * 5.2)
    A['st'].update(look=-.9, smile=1, lid=.1 if up else .5, brows=BROWS['raised'], armL=UP[0] if up else ADULT['shrug']['L'], armR=UP[1] if up else ADULT['shrug']['R'])
    G['st'].update(look=.9, smile=-.4, brows=BROWS['angry'], armL=G2['explain']['L'] if 'explain' in G2 else G2['rest']['L'], armR=G2['explain']['R'])
    G['jy'] = 4 * abs(math.sin(t * 8))
def p_p1(G, A, t):
    A['x'], A['jy'] = papa_pos(t); up = A['jy'] > TJ + 30
    A['st']['lean'] = .06 * math.sin(t * 5.2)
    A['st'].update(look=-.9, smile=1, lid=.2, brows=BROWS['raised'], armL=UP[0] if up else ADULT['shrug']['L'], armR=UP[1] if up else ADULT['shrug']['R'])
    G['jy'] = 0
    G['st'].update(look=.9, smile=-.3, brows=BROWS['worried'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_super(G, A, t):
    A['x'], A['jy'] = papa_pos(t)
    A['st']['lean'] = -.25 * math.sin(math.pi * seg(t, SUPER() + .4, LAND()))
    A['st'].update(look=-.4, smile=-.5, lid=0, brows=BROWS['shock'], shockface=t < LAND() + .9, armL=UP[0], armR=UP[1])
    if t >= LAND():
        A['st']['lean'] = .05 * math.sin((t - LAND()) * 4)
    G['st'].update(look=.9, shockface=t < SUPER() + 1.0, armL=G2['shock']['L'], armR=G2['shock']['R'])
    G['jy'] = 30 * math.sin(math.pi * seg(t, SUPER() + .1, SUPER() + .5))
def p_p2(G, A, t):
    A['x'], A['jy'] = papa_pos(t); A['st']['lean'] = .05 * math.sin(t * 4)
    A['st'].update(shockface=False, look=.9, smile=-.4, lid=.3, brows=BROWS['worried'], armL=ADULT['shrug']['L'], armR=ADULT['shrug']['R'])
    G['jy'] = 0
    G['st'].update(shockface=False, look=-.9, smile=.4, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_g2(G, A, t):
    A['x'], A['jy'] = papa_pos(t); A['st']['lean'] = .05 * math.sin(t * 4)
    A['st'].update(look=.9, smile=-.3, brows=BROWS['worried'], armL=ADULT['shrug']['L'], armR=ADULT['shrug']['R'])
    G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(look=-.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['explain']['L'], armR=G2['rest']['R'])
    if t >= LIGHT():
        A['st'].update(shockface=t < LIGHT() + .8, brows=BROWS['shock'], smile=-.5)
        G['st'].update(laugh=1 if t > LIGHT() + .4 else 0, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
        if t > LIGHT() + .4: G['jy'] = 14 * abs(math.sin(t * 9))
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['G1', 'P1', 'P2', 'G2'], spk=['gigi', 'papa', 'papa', 'gigi'], punch='G2', props=props_,
            poses=[('j106_in', p_in), ('P1', p_p1), ('super', p_super), ('P2', p_p2), ('G2', p_g2)],
            cam=[('j106_in', (.8, 960, 560)), (lambda: m('G1') - .05, (.8, 960, 560)), (lambda: m('P1') - .05, (.8, 1080, 560)),
                 (lambda: m('super') - .05, (.72, 1000, 540)), (lambda: m('super') + .6, (.72, 640, 540)), (lambda: m('P2') - .05, (.85, 520, 480)),
                 (lambda: m('G2') - .05, (.8, 560, 540)), (lambda: m('G2_end') + .1, (.8, 560, 540))],
            burst=(880, 290, 'DECORAZIONE!', '#E53935'))
SEQ = [('mark','j106'),('mark','j106_in'),('pause',0.4),
 ('line','gigi',"Papà, il trampolino è per i bambini!",'G1'),('pause',0.3),
 ('line','papa',"Faccio solo un saltino!",'P1'),('pause',0.3),('mark','super'),('pause',2.0),
 ('line','papa',"Gigi... mi aiuti a scendere?",'P2'),('pause',0.3),
 ('line','gigi',"Papà, sei diventato una decorazione di Natale!",'G2'),('pause',2.6),('mark','j106_end'),('pause',1.0)]

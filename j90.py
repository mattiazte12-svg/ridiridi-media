# La letterina: "vorrei un fratellino..." -> papà sputa il caffè -> "Così ho qualcuno a cui dare la colpa!"
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 650
HOLD_L = ((-150, Y - 450), (-170, Y - 560), -1.9, 'open', -1, .5, .2)
def SPIT(): return m('P1') - .45
def SIP(): return m('G1_end') - 1.6
SIPL = ((-175, Y - 470), (-110, Y - 605), -1.0, 'open', -1, .5, .2)
def letter(x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -70, -95, 140, 190, 6); fs('#FFFDE7', 5)
    for k in range(7):
        c.move_to(-50, -60 + k * 22); c.line_to(50 - (k * 13) % 30, -60 + k * 22); c.set_source_rgba(.2, .3, .7, .8); c.set_line_width(4); c.stroke()
    sticker(c, '❤️', 40, 70, 30)
    c.restore()
def cup(x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-30, -30); c.line_to(30, -30); c.line_to(24, 30); c.line_to(-24, 30); c.close_path(); fs('#FFFFFF', 5)
    c.arc(34, 0, 14, -1.4, 1.4); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    ellipse(c, 0, -30, 30, 7); fs('#6D4C41', 3)
    c.restore()
def back(t, G, A):
    xmas_tree(1560)
def props_(t, G, A):
    gh = hand(HAND_LOG, 'R')
    del HAND_LOG[:]
    hx, hy = head_of('gigi', G['x'], G['S'])
    lx, ly = (gh[0] + 10, gh[1] - 70) if gh else (G['x'] + 90, hy + 170)
    letter(lx, ly, .75, .12)
    ph = hand(PH, 'L')
    px, py = head_of('papa', A['x'], A['S'])
    if ph:
        cup(ph[0] - 10, ph[1] - 25, .9)
    # sputo del caffè (spruzzo marrone dalla bocca)
    if SPIT() <= t < SPIT() + 1.1:
        u = seg(t, SPIT(), SPIT() + 1.1)
        mx, my = px - 70 * A['S'], py + 40 * A['S'] + A.get('jy', 0)
        for i in range(40):
            d = (40 + 760 * u) * (.4 + .6 * ((i * 37) % 10) / 10)
            ang = math.pi + (-.45 + .8 * ((i * 53) % 17) / 17)
            x = mx + d * math.cos(ang); y = my + d * math.sin(ang) + 260 * u * u
            r = 12 + (i * 7) % 8
            ellipse(c, x, y, r, r * .8); c.set_source_rgba(*hexc('#6D4C41'), 1 - u * .6); c.fill()
        if t < SPIT() + .5:
            k = ease_out_back(seg(t, SPIT(), SPIT() + .2), 1.6)
            text(c, 'PFFFT!', px - 260, py - 120, 80 * k + 1, '#FFFFFF', '#6D4C41', 8)
    # macchie di caffè sulla letterina
    if t >= SPIT() + .35:
        for i, (dx, dy, r) in enumerate(((-30, -20, 12), (20, 30, 9), (35, -50, 7), (-10, 60, 10))):
            ellipse(c, lx + dx * .75, ly + dy * .75, r, r * .8); c.set_source_rgba(*hexc('#6D4C41'), .85); c.fill()
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=.6, lid=.3, brows=BROWS['raised'], armL=HOLD_L, armR=ADULT['rest']['R'])
    G['st'].update(look=.9, smile=.6, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
def p_sip(G, A, t):
    if SIP() <= t < SPIT(): A['st'].update(armL=SIPL, lid=.5, smile=.2, look=-.9)
def p_p1(G, A, t):
    if t < SPIT(): return
    A['jy'] = -16 * math.sin(math.pi * seg(t, SPIT(), SPIT() + .3))
    A['st'].update(shockface=True, lid=0, smile=-.3, brows=BROWS['shock'], look=-.9, armL=HOLD_L, armR=ADULT['shock']['R'])
    G['st'].update(smile=-.2, brows=BROWS['puzzled'])
def p_g2(G, A, t):
    A['jy'] = 0
    A['st'].update(shockface=False, smile=-.3, brows=BROWS['worried'] if 'worried' in BROWS else BROWS['puzzled'], armR=ADULT['rest']['R'])
    G['st'].update(smile=1, lid=.2, brows=BROWS['raised'], armL=G2['shrug']['L'])
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['G1', 'P1', 'G2'], spk=['gigi', 'papa', 'gigi'], punch='G2', props=props_,
            poses=[('j90_in', p_in), ('G1', p_sip), ('G1', p_p1), ('G2', p_g2)],
            cam=[('j90_in', (1.0, 920, 540)), (lambda: SPIT() - .15, (1.0, 960, 540)), (lambda: m('G2') - .05, (1.05, 920, 540))],
            burst=(880, 290, 'COLPA SUA!', '#8E24AA'))
SEQ = [('mark','j90'),('mark','j90_in'),('pause',0.4),
 ('line','gigi',"Caro Babbo Natale, quest'anno vorrei un fratellino...",'G1'),('pause',0.5),('sfx','swipe',-0.05),
 ('line','papa',"Un fratellino?!",'P1'),('pause',0.35),
 ('line','gigi',"Sì! Così posso dare la colpa a lui!",'G2'),('sfx','rimshot',0.25),('pause',2.2),('mark','j90_end'),('pause',1.1)]

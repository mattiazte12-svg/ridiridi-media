# Il navigatore: "la strada la so a memoria!" -> un'ora dopo sono davanti a casa loro
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1240, 560
CXC = 930
def car(t, wet):
    x, y = CXC, FL - 40
    # body
    c.move_to(x - 230, y - 40); c.line_to(x - 230, y - 120); c.curve_to(x - 220, y - 150, x - 180, y - 150, x - 150, y - 150)
    c.line_to(x - 100, y - 240); c.line_to(x + 90, y - 240); c.line_to(x + 160, y - 150); c.curve_to(x + 220, y - 150, x + 235, y - 130, x + 235, y - 90)
    c.line_to(x + 235, y - 40); c.close_path(); fs('#E53935', 7)
    for (x0, x1) in ((-88, -10), (5, 80)):
        c.move_to(x + x0, y - 155); c.line_to(x + x0 + (12 if x0 < 0 else 0), y - 225); c.line_to(x + x1 - (0 if x0 < 0 else 12), y - 225); c.line_to(x + x1 + (0 if x0 < 0 else 50), y - 155); c.close_path(); fs('#B3E5FC', 5)
    c.move_to(x - 230, y - 95); c.line_to(x + 235, y - 95); c.set_source_rgb(*hexc('#B71C1C')); c.set_line_width(6); c.stroke()
    ellipse(c, x + 225, y - 110, 14, 10); fs('#FFF59D', 4); rrect(c, x - 238, y - 120, 14, 22, 4); fs('#FF7043', 3)
    for d in (-1, 1):
        ellipse(c, x + d * 145, y - 30, 48, 48); fs('#263238', 6); ellipse(c, x + d * 145, y - 30, 20, 20); fs('#B0BEC5', 4)
def CARD(): return m('card')
def sign():
    x, y = 880, 300   # targa sul muro di casa
    rrect(c, x - 130, y - 60, 260, 120, 14); fs('#FFF8E1', 7)
    text(c, 'CASA', x, y - 18, 44, '#E53935', '#FFFFFF', 0)
    text(c, 'DI GIGI', x, y + 30, 44, '#E53935', '#FFFFFF', 0)
    sticker(c, '🏠', x + 125, y - 60, 56)
def back(t, G, A):
    sign()
    c.save(); c.translate(CXC, FL); c.scale(.8, .8); c.translate(-CXC, -FL); car(t, False); c.restore()
def props_(t, G, A):
    del HAND_LOG[:]
    ph = hand(PH, 'L')
    if ph and t < CARD():
        sticker(c, '🔑', ph[0] - 10, ph[1] - 20, 60, .3)
    if CARD() <= t < CARD() + 1.6:
        u = seg(t, CARD(), CARD() + .25) * (1 - seg(t, CARD() + 1.35, CARD() + 1.6))
        c.rectangle(-4000, -4000, 10000, 10000); c.set_source_rgba(.08, .08, .15, u); c.fill()
        if u > .5:
            sf_ = c.get_target(); cx_, cy_ = c.device_to_user(sf_.get_width() / 2, sf_.get_height() / 2)
            text(c, "UN'ORA", cx_, cy_ - 110, 120, '#FFD54F', '#1A1A1A', 12)
            text(c, "DOPO...", cx_, cy_ + 20, 120, '#FFD54F', '#1A1A1A', 12)
            sticker(c, '🚗', cx_ + 60 * math.sin(t * 9), cy_ + 180, 130)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=.6, brows=BROWS['raised'], armL=ADULT['explain']['L'], armR=ADULT['rest']['R'])
    G['st'].update(look=.9, smile=.5, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
def p_p1(G, A, t):
    A['st'].update(smile=1, lid=.2, brows=BROWS['raised'], armL=ADULT['proud']['L'], armR=ADULT['proud']['R'])
    G['st'].update(armR=G2['rest']['R'], smile=.3, brows=BROWS['puzzled'])
def p_after(G, A, t):
    A['st'].update(smile=1, lid=0, brows=BROWS['raised'], armL=ADULT['shrug']['L'], armR=ADULT['shrug']['R'], look=-.9)
    G['st'].update(smile=0, brows=BROWS['puzzled'], look=.9, armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_g2(G, A, t):
    A['st'].update(smile=-.2, brows=BROWS['puzzled'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['st'].update(smile=.9, lid=.2, brows=BROWS['raised'], armR=G2['explain']['R'], look=.9)
SPEC = dict(bg=bg_esterno, back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['G1', 'P1', 'P2', 'G2'], spk=['gigi', 'papa', 'papa', 'gigi'], punch='G2', props=props_,
            poses=[('j93_in', p_in), ('P1', p_p1), ('card', p_after), ('G2', p_g2)],
            cam=[('j93_in', (1.0, 930, 540)), (lambda: m('card') + 1.4, (1.0, 960, 540)), (lambda: m('G2') - .05, (1.0, 920, 540))],
            burst=(880, 290, 'CASA NOSTRA!', '#E53935'))
SEQ = [('mark','j93'),('mark','j93_in'),('pause',0.4),
 ('line','gigi',"Papà, mettiamo il navigatore per andare dalla nonna?",'G1'),('pause',0.25),
 ('line','papa',"Ma quale navigatore! La strada la conosco a memoria!",'P1'),('pause',0.2),('mark','card'),('sfx','whistle',0.2),('pause',1.6),
 ('line','papa',"Ecco qua! Siamo arrivati!",'P2'),('pause',0.3),
 ('line','gigi',"Bravo papà! La strada di casa nostra la sai benissimo!",'G2'),('sfx','rimshot',0.25),('pause',2.2),('mark','j93_end'),('pause',1.1)]

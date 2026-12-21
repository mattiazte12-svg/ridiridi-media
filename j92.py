# Il panettone senza canditi: papà toglie i canditi -> "hai inventato il pandoro col groviera!"
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1190, 640
TX, TY = 915, FL - 250
CAND = [(-60, -60), (30, -90), (-20, -140), (60, -40), (-75, -120), (10, -30), (75, -110), (-40, -95), (40, -150), (-5, -175), (-65, -30), (55, -75)]
COLS = ['#E53935', '#43A047', '#FFB300', '#FB8C00']
def n_removed(t):
    if t < m('G1'): return 2
    return min(len(CAND), 2 + int((t - m('G1')) / ((m('G2') - m('G1')) / (len(CAND) - 2))))
def table():
    rrect(c, TX - 210, TY, 420, 34, 10); fs('#A1887F', 6)
    for sd in (-1, 1): rrect(c, TX + sd * 170 - 12, TY + 30, 24, FL - TY - 30, 6); fs('#8D6E63', 5)
def panettone(t):
    x, y = TX - 40, TY - 6
    ellipse(c, x, y + 4, 115, 20); fs('#FFFFFF', 5)
    c.move_to(x - 85, y); c.line_to(x - 85, y - 150); c.line_to(x + 85, y - 150); c.line_to(x + 85, y); c.close_path(); fs('#F4C46A', 6)
    c.move_to(x - 95, y - 140); c.curve_to(x - 95, y - 250, x + 95, y - 250, x + 95, y - 140); c.close_path(); fs('#8D5524', 6)
    c.rectangle(x - 88, y - 60, 176, 40); c.set_source_rgb(*hexc('#C62828')); c.fill()
    nr = n_removed(t)
    for i, (dx, dy) in enumerate(CAND):
        if i < nr:
            ellipse(c, x + dx, y + dy, 13, 11); c.set_source_rgb(*hexc('#3E2723')); c.fill()
        else:
            rrect(c, x + dx - 8, y + dy - 8, 16, 16, 3); fs(COLS[i % 4], 3)
    return x, y, nr
def plate(nr):
    x, y = TX + 140, TY - 6
    ellipse(c, x, y, 60, 13); fs('#FFFFFF', 4)
    for i in range(nr):
        rrect(c, x - 30 + (i % 5) * 13, y - 16 - (i // 5) * 12, 14, 14, 3); fs(COLS[i % 4], 3)
def front_(t):
    front_capture(t)
    table(); x, y, nr = panettone(t); plate(nr)
    # candito che vola dal panettone al piatto
    if m('G1') <= t < m('G2'):
        per = (m('G2') - m('G1')) / (len(CAND) - 2)
        u = ((t - m('G1')) % per) / per
        if u < .6 and nr < len(CAND):
            v = u / .6; dx, dy = CAND[nr]
            sx, sy = x + dx, y + dy; ex, ey = TX + 140, TY - 30
            px = sx + (ex - sx) * v; py = sy + (ey - sy) * v - 120 * math.sin(math.pi * v)
            rrect(c, px - 8, py - 8, 16, 16, 3); fs(COLS[nr % 4], 3)
def back(t, G, A): xmas_tree(1600)
def props_(t, G, A):
    del HAND_LOG[:]
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=.3, lid=.3, brows=BROWS['puzzled'], armL=ADULT['explain']['L'], armR=ADULT['rest']['R'])
    G['st'].update(look=.9, smile=0, brows=BROWS['puzzled'], armL=G2['rest']['L'], armR=G2['explain']['R'])
def p_p1(G, A, t):
    A['st'].update(look=-.6, smile=.6, lid=0, brows=BROWS['raised'], armL=ADULT['explain']['L'])
    G['st'].update(armR=G2['rest']['R'], smile=-.1)
def p_g2(G, A, t):
    A['st'].update(look=-.9, smile=.1, brows=BROWS['puzzled'], armL=ADULT['rest']['L'])
    G['st'].update(smile=1, lid=.2, brows=BROWS['raised'], armR=G2['explain']['R'])
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['G1', 'P1', 'G2'], spk=['gigi', 'papa', 'gigi'], punch='G2', props=props_,
            poses=[('j92_in', p_in), ('P1', p_p1), ('G2', p_g2)],
            cam=[('j92_in', (1.0, 920, 540)), (lambda: m('P1_end') + .05, (1.35, 900, 600)), (lambda: m('G2') - .05, (1.0, 920, 540))],
            burst=(880, 290, 'GROVIERA!', '#FFB300'))
SEQ = [('mark','j92'),('mark','j92_in'),('pause',0.4),
 ('line','gigi',"Papà, ma cosa stai facendo al panettone?",'G1'),('pause',0.25),
 ('line','papa',"Tolgo i canditi! A me non piacciono!",'P1'),('pause',1.3),
 ('line','gigi',"Papà... hai inventato il pandoro col groviera!",'G2'),('sfx','rimshot',0.25),('pause',2.2),('mark','j92_end'),('pause',1.1)]

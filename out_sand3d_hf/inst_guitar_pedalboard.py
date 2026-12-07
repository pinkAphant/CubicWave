"""inst_guitar_pedalboard - black slatted guitar effects pedalboard loaded with 5 stompboxes (540x300x104 mm)."""
import sand3d as s3d

BOARD = ("painted_metal", "#26292E")
RUBBER = ("rubber", "#23262A")
CHROME = ("chrome", "#D6DBE1")

PEDALS = [
    ("overdrive", "#E8BE34", "#FF5A3C"),
    ("distortion", "#E66A2C", "#FFEB3B"),
    ("chorus", "#3478C4", "#4CFF88"),
    ("fuzz", "#C6322E", "#FFE14C"),
    ("reverb", "#C4C9CF", "#57C8FF"),
]


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    # slatted frame: side rails + 5 cross slats + rubber feet
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b("pedalboard_rail_%s" % tag, 20, 300, 92, BOARD, x=sx * 260, z=12))
        p.append(_b("pedalboard_foot_%s_f" % tag, 30, 60, 12, RUBBER, x=sx * 250, y=-110, z=0))
        p.append(_b("pedalboard_foot_%s_b" % tag, 30, 60, 12, RUBBER, x=sx * 250, y=110, z=0))
    for i in range(5):
        p.append(_b("pedalboard_slat_%d" % i, 500, 34, 10, BOARD, y=-110 + i * 55, z=50))
    # 5 stompboxes in a row across the rails
    for i, (name, color, led) in enumerate(PEDALS):
        px = -200 + i * 100
        p.append(_b("pedal_%s_body" % name, 96, 110, 32, ("glossy_plastic", color), x=px, y=-40, z=60))
        p.append(_b("pedal_%s_switch" % name, 20, 26, 12, CHROME, x=px, y=-70, z=92))
        p.append(_b("pedal_%s_led" % name, 12, 12, 8, ("light", led), x=px, y=-10, z=92))
        for k in range(3):
            p.append(_b("pedal_%s_knob_%d" % (name, k), 16, 16, 10, CHROME,
                        x=px - 26 + k * 26, y=8, z=92))
    return s3d.assembly("inst_guitar_pedalboard", *p)

import sand3d as s3d

WIDTH = 68
DEPTH = 68
HEIGHT = 32
BODY_H = 24


def build():
    body = s3d.material(s3d.extrude("gan_brick_shell", s3d.rect(WIDTH, DEPTH, r=6), BODY_H), "plastic", color="#32363E")
    cutters = []
    for i, (x, w) in enumerate(((-22, 18), (0, 18), (22, 20))):
        cutters.append(s3d.at(s3d.box(f"port_cutter_{i}", w, 12, 10), x=x, y=-32, z=7))
    body = s3d.at(s3d.cut(body, *cutters), z=0)
    prongs = [s3d.at(s3d.material(s3d.box(f"folded_chrome_prong_{i + 1}", 8, 38, 8), "chrome", color="#D4DAE0"), x=x, y=7, z=24) for i, x in enumerate((-12, 12))]
    return s3d.assembly("charger_gan_100w_brick", body, *prongs)

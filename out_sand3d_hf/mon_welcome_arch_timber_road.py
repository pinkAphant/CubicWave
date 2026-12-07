"""Rustic rural town welcome timber gateway arch spanning a 6000mm road (9000x1400x5600 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#8A8580")
BARK = ("bark", "#5A4030")
WALNUT = ("walnut", "#5E3A20")
PINE = ("pine", "#B98A4E")
SIGN = ("painted_metal", "#7A2E22")
BIRCH = ("birch", "#E8D8B0")
STEEL = ("steel", "#9AA0A6")


def build():
    parts = []
    for side in (-1, 1):
        px = side * 3900
        pylon = s3d.chamfer(s3d.at(s3d.box("pylon_base", 1200, 1400, 1200), x=px, z=0), 40)
        parts.append(s3d.material(pylon, *CONCRETE))
        with s3d.facets(10):
            cols = [s3d.at(s3d.cylinder("log_column", 320, 3500), x=px, y=oy, z=1200)
                    for oy in (-350, 350)]
        parts.append(s3d.material(s3d.join(cols[0], cols[1]), *BARK))
        struts = [s3d.at(s3d.box("diag_strut", 110, 110, 3600), x=side * 3350, y=oy,
                         z=1150, ry=-side * 14) for oy in (-350, 350)]
        parts.append(s3d.material(s3d.join(struts[0], struts[1]), *WALNUT))

    beams = []
    for oy in (-350, 0, 350):
        beams.append(s3d.at(s3d.box("cross_beam", 8800, 280, 260), y=oy, z=4500))
        beams.append(s3d.at(s3d.box("cross_beam", 8800, 280, 260), y=oy, z=4760))
    parts.append(s3d.material(s3d.join(beams[0], *beams[1:]), *PINE))

    sign = s3d.at(s3d.box("welcome_signboard", 3600, 80, 700), z=3560)
    parts.append(s3d.material(sign, *SIGN))
    trims = [
        s3d.at(s3d.box("sign_trim", 3700, 92, 60), z=4260),
        s3d.at(s3d.box("sign_trim", 3700, 92, 60), z=3500),
        s3d.at(s3d.box("sign_trim_side", 60, 92, 700), x=-1820, z=3560),
        s3d.at(s3d.box("sign_trim_side", 60, 92, 700), x=1820, z=3560),
    ]
    parts.append(s3d.material(s3d.join(trims[0], *trims[1:]), *BIRCH))
    rods = [s3d.at(s3d.cylinder("sign_hanger", 40, 280), x=hx, z=4240)
            for hx in (-1400, 1400)]
    parts.append(s3d.material(s3d.join(rods[0], rods[1]), *STEEL))

    cap = [
        s3d.at(s3d.box("cap_post", 100, 100, 560), x=-1800, z=5010),
        s3d.at(s3d.box("cap_post", 100, 100, 560), x=1800, z=5010),
        s3d.at(s3d.box("cap_ridge", 3700, 120, 60), z=5540),
        s3d.at(s3d.box("cap_slab", 4040, 840, 36), y=-330, z=5040, rx=36),
        s3d.at(s3d.box("cap_slab", 4040, 840, 36), y=330, z=5040, rx=-36),
    ]
    parts.append(s3d.material(s3d.join(cap[0], *cap[1:]), *WALNUT))

    return s3d.assembly("mon_welcome_arch_timber_road", *parts)

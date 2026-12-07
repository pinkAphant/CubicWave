"""mon_clock_pillar_street — 900x900x3900 mm cast-iron-style four-face street clock.

Octagonal concrete anchor pad, tapered 8-facet pedestal, fluted steel column,
flared capital, and a square hooded clock head with four glowing dials, brass
rims, steel hands, and a stepped brass finial cap.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#84847d")
IRON = ("painted_metal", "#23272c")
STEEL = ("steel", "#3f444b")
BRASS = ("brass", "#c99b45")
GLOW = ("light", "#ffe9b0")

HEAD_Z = 3080  # clock head base
DIAL_Z = 3420  # dial centre height


def _dial_set(tag, face):
    """Glowing dial disc + brass rim + two hands on one head face."""
    with s3d.facets(12):
        dial = s3d.cylinder(f"dial_disc_{tag}", 440, 16)
    with s3d.facets(8):
        rim = s3d.tube(f"dial_rim_{tag}", 500, 430, 26)
    if face == "px":
        dial = s3d.at(dial, x=312, z=DIAL_Z, ry=90)
        rim = s3d.at(rim, x=306, z=DIAL_Z, ry=90)
        hh = s3d.at(s3d.box(f"hand_hour_{tag}", 14, 14, 120), x=330, z=DIAL_Z, rx=40)
        hm = s3d.at(s3d.box(f"hand_minute_{tag}", 14, 14, 170), x=338, z=DIAL_Z, rx=-70)
    elif face == "nx":
        dial = s3d.at(dial, x=-312, z=DIAL_Z, ry=-90)
        rim = s3d.at(rim, x=-306, z=DIAL_Z, ry=-90)
        hh = s3d.at(s3d.box(f"hand_hour_{tag}", 14, 14, 120), x=-330, z=DIAL_Z, rx=-40)
        hm = s3d.at(s3d.box(f"hand_minute_{tag}", 14, 14, 170), x=-338, z=DIAL_Z, rx=70)
    elif face == "py":
        dial = s3d.at(dial, y=312, z=DIAL_Z, rx=-90)
        rim = s3d.at(rim, y=306, z=DIAL_Z, rx=-90)
        hh = s3d.at(s3d.box(f"hand_hour_{tag}", 14, 14, 120), y=330, z=DIAL_Z, ry=-40)
        hm = s3d.at(s3d.box(f"hand_minute_{tag}", 14, 14, 170), y=338, z=DIAL_Z, ry=70)
    else:
        dial = s3d.at(dial, y=-312, z=DIAL_Z, rx=90)
        rim = s3d.at(rim, y=-306, z=DIAL_Z, rx=90)
        hh = s3d.at(s3d.box(f"hand_hour_{tag}", 14, 14, 120), y=-330, z=DIAL_Z, ry=40)
        hm = s3d.at(s3d.box(f"hand_minute_{tag}", 14, 14, 170), y=-338, z=DIAL_Z, ry=-70)
    return [
        s3d.material(dial, *GLOW),
        s3d.material(rim, *BRASS),
        s3d.material(hh, *STEEL),
        s3d.material(hm, *STEEL),
    ]


def build():
    with s3d.facets(8):
        pad = s3d.material(s3d.at(s3d.cylinder("anchor_pad", 900, 120), z=0), *CONCRETE)
        pedestal = s3d.material(
            s3d.at(s3d.cone("pedestal_base", 480, 1080, d2=280), z=120), *IRON)
    with s3d.facets(16):
        column = s3d.material(s3d.at(s3d.cylinder("fluted_column", 220, 1700), z=1200), *STEEL)
    # flute ribs around the column
    ribs = []
    for i in range(8):
        import math
        a = math.radians(i * 45)
        rib = s3d.at(s3d.box(f"column_flute_{i}", 26, 26, 1620),
                     x=104 * math.cos(a), y=104 * math.sin(a), z=1240)
        ribs.append(s3d.material(rib, *STEEL))
    with s3d.facets(12):
        capital = s3d.material(
            s3d.at(s3d.cone("capital_collar", 280, 180, d2=420), z=2900), *IRON)

    # square hooded clock head
    head = s3d.box("clock_head", 640, 640, 680)
    head = s3d.chamfer(head, 30, edges="side")
    head = s3d.material(s3d.at(head, z=HEAD_Z), *IRON)
    hood = s3d.material(s3d.at(s3d.box("clock_hood", 700, 700, 44), z=3760), *IRON)

    dials = []
    dials += _dial_set("px", "px")
    dials += _dial_set("nx", "nx")
    dials += _dial_set("py", "py")
    dials += _dial_set("ny", "ny")

    # stepped brass finial cap to z=3900
    with s3d.facets(12):
        cap_cone = s3d.material(s3d.at(s3d.cone("finial_cap", 320, 40, d2=110), z=3804), *BRASS)
        cap_ball = s3d.material(s3d.at(s3d.sphere("finial_ball", 56), z=3844), *BRASS)

    return s3d.assembly(
        "mon_clock_pillar_street",
        pad, pedestal, column, *ribs, capital, head, hood, *dials, cap_cone, cap_ball,
    )

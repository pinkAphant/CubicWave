"""Lacquered octagonal Chuseok tray with pine needles and 12 pastel songpyeon."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2B1A")
LEAF = ("leaf", "#2F6E38")
CAKES = [
    ("pink", "#E89AAE"),
    ("white", "#F2EEE6"),
    ("green", "#88B888"),
    ("yellow", "#E8C878"),
]


def build():
    parts = []
    with s3d.facets(8):
        tray = s3d.at(s3d.material(s3d.cylinder("octagonal_walnut_tray", 380, 24), *WALNUT), z=0)
        parts.append(tray)
        for i, (cname, hexcol) in enumerate(CAKES):
            ang = i * 30
            rad = 115
            import math
            cx = rad * math.cos(math.radians(ang))
            cy = rad * math.sin(math.radians(ang))
            cake = s3d.at(
                s3d.material(s3d.sphere(f"songpyeon_{cname}", 48), "ceramic", hexcol),
                x=cx,
                y=cy,
                z=24,
            )
            parts.append(cake)

    for i in range(8):
        import math
        ang = i * 45
        rad = 155
        cx = rad * math.cos(math.radians(ang))
        cy = rad * math.sin(math.radians(ang))
        needle = s3d.at(
            s3d.material(s3d.box(f"pine_needle_{i}", 10, 68, 10), *LEAF),
            x=cx,
            y=cy,
            z=24,
            rz=ang,
        )
        parts.append(needle)

    return s3d.assembly("wf_korean_chuseok_songpyeon_tray", *parts)

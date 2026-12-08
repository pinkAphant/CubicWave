"""Classic tabletop analog theremin with walnut cabinet, rotary knobs, and chrome antennas."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
KNOB = ("plastic", "#22252A")
CHROME = ("chrome", "#E0E6EC")

WIDTH = 360
DEPTH = 190
HEIGHT = 420


def build():
    parts = []
    # Walnut bevelled cabinet (360 x 190 x 110 at z=0..110)
    cab = s3d.at(
        s3d.material(s3d.box("theremin_walnut_cabinet", WIDTH, DEPTH, 110), *WALNUT),
        z=0,
    )
    parts.append(cab)

    # 4 rotary knobs on top of cabinet (z=110..134)
    with s3d.facets(8):
        for i, kx in enumerate((-120, -40, 40, 120)):
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"theremin_knob_{i}", 28, 24), *KNOB),
                x=kx,
                y=-45,
                z=110,
            )
            parts.append(knob)

    # Vertical chrome pitch rod antenna (x=120, y=45, z=110..420)
    with s3d.facets(8):
        pitch_rod = s3d.at(
            s3d.material(s3d.cylinder("theremin_pitch_rod", 12, 310), *CHROME),
            x=120,
            y=45,
            z=110,
        )
        parts.append(pitch_rod)

    # Horizontal chrome volume loop antenna (x=-120, y=45, z=110..420)
        vol_post = s3d.at(
            s3d.material(s3d.cylinder("theremin_vol_post", 12, 270), *CHROME),
            x=-120,
            y=45,
            z=110,
        )
        vol_loop = s3d.at(
            s3d.material(s3d.torus("theremin_vol_loop", 60, 10), *CHROME),
            x=-120,
            y=45,
            z=380,
            rx=90,
        )
        parts.extend([vol_post, vol_loop])

    return s3d.assembly("hobby_theremin_wood_antennas", *parts)

"""Classic white-lattice garden wedding arch with diamond trellis, curved crest, vines, and roses."""
import sand3d as s3d

WHITE = ("plastic", "#F0F2F4")
LEAF = ("leaf", "#467234")
ROSE = ("fabric", "#E84A6A")

WIDTH = 1900
DEPTH = 620
HEIGHT = 2350


def build():
    parts = []
    # Four corner posts seated at z=0
    for sx in (-1, 1):
        for sy in (-1, 1):
            post = s3d.at(
                s3d.material(s3d.box(f"arch_post_{sx}_{sy}", 90, 90, 1820), *WHITE),
                x=sx * 820,
                y=sy * 220,
                z=0,
            )
            parts.append(post)

    # Diamond-trellis side panels (left & right)
    for sx in (-1, 1):
        for i in range(4):
            z0 = 260 + i * 380
            bar = s3d.at(
                s3d.material(s3d.box(f"trellis_bar_{sx}_{i}", 24, 420, 24), *WHITE),
                x=sx * 820,
                y=0,
                z=z0,
                ry=45 if i % 2 == 0 else -45,
            )
            parts.append(bar)

    # Top crossbeams
    beam_f = s3d.at(s3d.material(s3d.box("top_beam_front", 1740, 70, 70), *WHITE), y=-220, z=1820)
    beam_b = s3d.at(s3d.material(s3d.box("top_beam_back", 1740, 70, 70), *WHITE), y=220, z=1820)
    parts.extend([beam_f, beam_b])

    # Curved pergola crest arch (stepped segments to stay well under tri_budget)
    with s3d.facets(8):
        for i in range(8):
            ang = 22.5 + i * 22.5
            import math
            rad = math.radians(ang)
            cx = round(-820 * math.cos(rad))
            cz = 1820 + round(530 * math.sin(rad))
            seg = s3d.at(
                s3d.material(s3d.box(f"crest_arch_{i}", 220, 520, 48), *WHITE),
                x=cx,
                z=cz,
                ry=-ang,
            )
            parts.append(seg)

    # Climbing leaf vines & pink roses on front posts
    with s3d.facets(6):
        for sx in (-1, 1):
            for i in range(4):
                vine = s3d.at(
                    s3d.material(s3d.box(f"vine_leaf_{sx}_{i}", 110, 40, 40), *LEAF),
                    x=sx * 820,
                    y=-260,
                    z=220 + i * 380,
                    ry=35 if i % 2 == 0 else -35,
                )
                rose = s3d.at(
                    s3d.material(s3d.sphere(f"rose_bud_{sx}_{i}", 64), *ROSE),
                    x=sx * 780,
                    y=-270,
                    z=260 + i * 380,
                )
                parts.extend([vine, rose])

    return s3d.assembly("sd_wedding_arch_classic_trellis_roses", *parts)

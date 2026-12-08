"""Large double-headed wooden dhol drum with beaters seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
BRASS = ("brass", "#D6A84A")
ROPE = ("fabric", "#E8DCC4")
DAGGA = ("walnut", "#5A3620")

WIDTH = 620
DEPTH = 380
HEIGHT = 420


def build():
    parts = []
    with s3d.facets(12):
        # Barrel body (360 dia x 320 mm tall at z=50..370)
        barrel = s3d.at(
            s3d.material(s3d.cylinder("dhol_barrel", 360, 320), *OAK),
            x=-120,
            z=50,
        )
        # Top & bottom drumheads (380 dia x 20 mm at z=30..50 and z=370..420)
        head_bot = s3d.at(
            s3d.material(s3d.cylinder("dhol_head_bot", 380, 20), *ROPE),
            x=-120,
            z=30,
        )
        head_top = s3d.at(
            s3d.material(s3d.cylinder("dhol_head_top", 380, 20), *ROPE),
            x=-120,
            z=370,
        )
        parts.extend([barrel, head_bot, head_top])

        # Brass tension hooks & rope harness around barrel
        for i in range(6):
            ang = i * 60
            hx = -120 + int(round(186 * __import__("math").cos(__import__("math").radians(ang))))
            hy = int(round(186 * __import__("math").sin(__import__("math").radians(ang))))
            hook = s3d.at(
                s3d.material(s3d.box(f"dhol_hook_{i}", 24, 24, 120), *BRASS),
                x=hx,
                y=hy,
                z=150,
                rz=ang,
            )
            parts.append(hook)

        rope_ring = s3d.at(
            s3d.material(s3d.torus("dhol_rope_harness", 368, 16), *ROPE),
            x=-120,
            z=202,
        )
        parts.append(rope_ring)

    with s3d.facets(8):
        # Curved dagga sticks resting on top at z=400..420
        for i, sx in enumerate([-220, -20]):
            stick = s3d.at(
                s3d.material(s3d.cylinder(f"dagga_stick_{i}", 16, 240), *DAGGA),
                x=sx,
                y=-120,
                z=412,
                rx=90,
            )
            parts.append(stick)

    return s3d.assembly("wf_holi_dhol_festival_drum", *parts)

"""Giant inflatable pink flamingo pool float seated at z=0."""
import sand3d as s3d

PINK = ("glossy_plastic", "#FF5E9C")
DARK = ("plastic", "#202226")


def build():
    parts = []
    with s3d.facets(12):
        # Plump torus swim ring seated at z=0
        ring = s3d.at(s3d.torus("flamingo_swim_ring", 820, 220), z=110)
        parts.append(s3d.material(ring, *PINK))

        # Sculpted tail and wing ridges on the ring
        tail = s3d.at(s3d.cone("flamingo_tail", 180, 260, d2=40), x=340, y=0, z=220, ry=65)
        parts.append(s3d.material(tail, *PINK))
        wing_l = s3d.at(s3d.box("flamingo_wing_l", 260, 60, 120), x=-40, y=-340, z=180)
        wing_r = s3d.at(s3d.box("flamingo_wing_r", 260, 60, 120), x=-40, y=340, z=180)
        parts.extend([s3d.material(wing_l, *PINK), s3d.material(wing_r, *PINK)])

        # Curved S-neck built from stacked segments
        neck_segs = [
            (0, -260, 220, 140),
            (-40, -340, 360, 130),
            (-20, -380, 520, 120),
            (40, -380, 680, 110),
            (120, -360, 820, 100),
        ]
        for i, (nx, ny, nz, nd) in enumerate(neck_segs):
            seg = s3d.at(s3d.cylinder(f"flamingo_neck_{i}", nd, 180), x=nx, y=ny, z=nz)
            parts.append(s3d.material(seg, *PINK))

        # Head and dark-tipped beak
        head = s3d.at(s3d.sphere("flamingo_head", 180), x=160, y=-360, z=860)
        beak = s3d.at(s3d.cone("flamingo_beak", 110, 160, d2=30), x=240, y=-360, z=900, ry=90)
        parts.extend([s3d.material(head, *PINK), s3d.material(beak, *DARK)])

    return s3d.assembly("sd_pool_flamingo_giant_rideon_float", *parts)

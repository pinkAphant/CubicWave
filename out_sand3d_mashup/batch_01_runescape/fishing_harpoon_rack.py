"""Catherby dockside timber harpoon rack with three iron harpoons (860x420x1180mm)."""
import sand3d as s3d

FRAME_MAT = ('oak', '#7A5430')
ROPE_MAT = ('steel', '#585F6A')
ACCENT_MAT = ('fabric', '#C4AC82')


def build():
    parts = []
    # Slotted timber rack seated at z=0
    for i, sx in enumerate((-1, 1)):
        foot = s3d.at(s3d.box("rack_foot_%d" % i, 84, 420, 60), x=sx * 360, z=0)
        post = s3d.at(s3d.box("rack_post_%d" % i, 72, 72, 920), x=sx * 360, z=60)
        parts.extend([s3d.material(foot, *FRAME_MAT), s3d.material(post, *FRAME_MAT)])
    rail_b = s3d.at(s3d.box("rack_rail_bot", 820, 56, 48), z=140)
    rail_t = s3d.at(s3d.box("rack_rail_top", 820, 64, 54), z=840)
    parts.extend([s3d.material(rail_b, *FRAME_MAT), s3d.material(rail_t, *FRAME_MAT)])
    with s3d.facets(12):
        for i, hx in enumerate((-220, 0, 220)):
            shaft = s3d.at(s3d.cylinder("harpoon_shaft_%d" % i, 32, 980), x=hx, z=60)
            tip = s3d.at(s3d.cone("harpoon_tip_%d" % i, 56, 140, 6), x=hx, z=1040)
            coil = s3d.at(s3d.torus("rope_coil_%d" % i, 96, 18), x=hx, y=-36, z=520, rx=90)
            parts.extend([s3d.material(shaft, *FRAME_MAT), s3d.material(tip, *ROPE_MAT), s3d.material(coil, *ACCENT_MAT)])
    return s3d.assembly("fishing_harpoon_rack", *parts)

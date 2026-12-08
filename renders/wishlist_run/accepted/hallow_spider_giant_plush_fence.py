"""Giant fuzzy tarantula prop with 8 jointed legs seated at z=0."""
import sand3d as s3d

VELVET = ("velvet", "#181A1E")
LEG = ("velvet", "#27272A")
EYE = ("light", "#EF4444")


def build():
    parts = []
    with s3d.facets(8):
        abdomen = s3d.at(s3d.material(s3d.sphere("plump_abdomen", 340), *VELVET), x=0, y=110, z=10)
        cephalothorax = s3d.at(s3d.material(s3d.sphere("plump_cephalothorax", 240), *VELVET), x=0, y=-120, z=40)
        parts.extend([abdomen, cephalothorax])
        for i, (ex, ey) in enumerate([(-45, -225), (0, -235), (45, -225)]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"eye_bead_{i}", 24), *EYE), x=ex, y=ey, z=150))
        for i, (sx, sy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"pedipalp_{i}", 40), *LEG), x=sx * 60, y=-220, z=100))

    # 8 bent segmented legs (4 per side)
    for i in range(8):
        side = -1 if i < 4 else 1
        idx = i if i < 4 else i - 4
        y = -150 + idx * 90
        seg1 = s3d.at(s3d.material(s3d.box(f"leg_{i}_femur", 220, 34, 34), *LEG), x=side * 210, y=y, z=120, rz=side * (20 + idx * 12))
        seg2 = s3d.at(s3d.material(s3d.box(f"leg_{i}_tibia", 34, 34, 130), *LEG), x=side * 300, y=y, z=0)
        parts.extend([seg1, seg2])

    return s3d.assembly("hallow_spider_giant_plush_fence", *parts)

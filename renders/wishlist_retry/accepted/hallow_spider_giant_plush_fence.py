"""Giant fuzzy tarantula prop with 8 jointed legs and glowing eyes."""
import sand3d as s3d

VELVET = ("velvet", "#181A1E")
LEG = ("velvet", "#27272A")
EYE = ("light", "#EF4444")


def build():
    parts = []
    with s3d.facets(8):
        abdomen = s3d.at(s3d.sphere("plump_abdomen", 280), x=0, y=110, z=10)
        parts.append(s3d.material(abdomen, *VELVET))
        cephalothorax = s3d.at(s3d.sphere("plump_cephalothorax", 200), x=0, y=-80, z=50)
        parts.append(s3d.material(cephalothorax, *VELVET))
        for i, (ex, ey) in enumerate(((-32, -168), (0, -176), (32, -168))):
            eye = s3d.at(s3d.sphere(f"eye_bead_{i}", 24), x=ex, y=ey, z=150)
            parts.append(s3d.material(eye, *EYE))
        for i, (ex, ey) in enumerate(((0, -160), (-24, -152), (24, -152))):
            eye = s3d.at(s3d.sphere(f"eye_bead_upper_{i}", 20), x=ex, y=ey, z=176)
            parts.append(s3d.material(eye, *EYE))
    with s3d.facets(4):
        for i in range(8):
            side = -1 if i < 4 else 1
            idx = i if i < 4 else i - 4
            y = -120 + idx * 65
            leg = s3d.wire(f"leg_{i}", [(side * 70, y, 110), (side * 220, y - 20, 180), (side * 380, y, 0)], 24)
            parts.append(s3d.material(leg, *LEG))
    return s3d.assembly("hallow_spider_giant_plush_fence", *parts)

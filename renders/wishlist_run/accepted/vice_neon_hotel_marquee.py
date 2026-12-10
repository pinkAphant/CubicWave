"""Deep purple Art Deco hotel entrance marquee with stepped fins and neon trim."""
import sand3d as s3d

PURPLE = ("painted_metal", "#3C1E5C")
MAGENTA = ("light", "#FF2E93")
CYAN = ("light", "#00F0FF")
CHROME = ("chrome", "#D8E0E6")

WIDTH = 950
DEPTH = 1200
HEIGHT = 2400


def build():
    parts = []
    # Deep purple marquee canopy seated at z=0
    canopy = s3d.at(s3d.material(s3d.box("marquee_canopy", WIDTH, DEPTH, 320), *PURPLE), z=2080)
    parts.append(canopy)

    # Stepped Art Deco fins on top
    for i, (fw, fd, fh) in enumerate([(760, 960, 120), (520, 680, 120), (280, 420, 80)]):
        fin = s3d.at(s3d.material(s3d.box(f"deco_fin_{i}", fw, fd, fh), *PURPLE), z=2080 + i * 120)
        parts.append(fin)

    # Glowing magenta and cyan neon trim strips along front and sides
    for i, z in enumerate([2120, 2240]):
        front_neon = s3d.at(s3d.material(s3d.box(f"front_neon_{i}", WIDTH - 40, 24, 40), *MAGENTA), y=-DEPTH // 2 + 12, z=z)
        parts.append(front_neon)
        side_neon = s3d.at(s3d.material(s3d.box(f"side_neon_{i}", 24, DEPTH - 40, 40), *CYAN), x=WIDTH // 2 - 12, z=z)
        parts.append(side_neon)

    # Twin chrome support columns at rear corners
    with s3d.facets(8):
        for i, cx in enumerate([-WIDTH // 2 + 60, WIDTH // 2 - 60]):
            col = s3d.at(s3d.material(s3d.cylinder(f"marquee_col_{i}", 64, 2080), *CHROME), x=cx, y=DEPTH // 2 - 60, z=0)
            parts.append(col)

    return s3d.assembly("vice_neon_hotel_marquee", *parts)

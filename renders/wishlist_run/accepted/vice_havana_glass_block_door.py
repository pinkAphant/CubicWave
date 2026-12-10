"""Vice City C12 little_havana glass block door seated at z=0: sunflower yellow (#e8b838) and turquoise (#2ab7ca) real double glass lobby door flanked by curved glass-block sidelights. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

W, D, H = 1500, 350, 2150
YELLOW = ("painted_metal", "#e8b838")
TEAL = ("painted_metal", "#2ab7ca")
GLASS = ("glass", "#9fd8e8")
STEEL = ("brushed_steel", "#a8abb0")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    s3d.facets(8)
    parts = []
    # flanking curved glass-block sidelights
    for sx in (-1, 1):
        tag = "l" if sx < 0 else "r"
        parts.append(_b(f"sidelight_{tag}_base", 220, D, 120, YELLOW, x=sx * 640))
        parts.append(_b(f"sidelight_{tag}_glass", 200, 120, 1780, GLASS, x=sx * 640, z=120))
        parts.append(_b(f"sidelight_{tag}_cap", 220, D, 250, TEAL, x=sx * 640, z=1900))
    # central double door
    parts.append(_b("door_threshold", 1060, D, 60, STEEL))
    for sx in (-1, 1):
        tag = "l" if sx < 0 else "r"
        parts.append(_b(f"door_leaf_{tag}", 500, 60, 1840, TEAL, x=sx * 260, z=60))
        parts.append(_b(f"door_glass_{tag}", 420, 20, 1500, GLASS, x=sx * 260, y=-25, z=200))
        parts.append(_b(f"door_pushbar_{tag}", 420, 40, 40, STEEL, x=sx * 260, y=-50, z=1000))
    parts.append(_b("door_transom", 1060, 120, 250, YELLOW, z=1900))
    parts.append(_b("door_lintel", W, D, 100, YELLOW, z=2050))
    return s3d.assembly("vice_havana_glass_block_door", *parts)

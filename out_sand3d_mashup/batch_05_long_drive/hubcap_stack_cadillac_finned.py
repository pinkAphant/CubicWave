"""Giant vintage finned chrome Cadillac hubcap crowning a stack of 3 rusted Lada caps (420x420x210 mm)."""
import sand3d as s3d

RUST = ("steel", "#6E4228")
CHROME = ("chrome", "#D4D9DF")
GOLD = ("brass", "#C9A044")


def build():
    parts = []
    with s3d.facets(22):
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.cone(f"lada_{i}", 295, 46, d2=200), *RUST), z=i * 38))
        # Oversized finned Cadillac cover on top
        parts.append(s3d.at(s3d.material(s3d.cone("caddy_dish", 415, 58, d2=240), *CHROME), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("caddy_spinner", 110, 48, d2=24), *GOLD), z=162))
    for ang in (0, 120, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"fin_{ang}", 185, 18, 22), *CHROME), x=90, z=172, rz=ang))
    asm = s3d.assembly("hubcap_stack_cadillac_finned", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm

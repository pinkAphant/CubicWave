"""Heavy-duty 20-ton vertical hydraulic bottle jack with cast base, chrome ram, and pump socket (185x165x345 mm)."""
import sand3d as s3d

BOT_RED = ("painted_metal", "#9E2A22")
CHROME = ("chrome", "#CFD6DC")
DARK = ("steel", "#34383C")


def build():
    parts = []
    parts.append(s3d.chamfer(s3d.material(s3d.box("base_plate", 175, 155, 28), *BOT_RED), 6))
    with s3d.facets(20):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hyd_body", 118, 195), *BOT_RED), z=28))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_nut", 72, 24), *DARK), z=223))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ram_piston", 52, 78), *CHROME), z=247))
        parts.append(s3d.at(s3d.material(s3d.cylinder("saddle_cap", 62, 18), *DARK), z=325))
        # Side pump piston & handle socket
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_cyl", 34, 92), *BOT_RED), x=72, z=28))
        parts.append(s3d.at(s3d.material(s3d.cylinder("socket", 32, 65), *DARK), x=84, z=95, ry=60))
    asm = s3d.assembly("garage_jack_bottle_20t", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm

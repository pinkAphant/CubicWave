"""Stack of 3 hubcaps topped with an inverted chrome cap holding salvaged bolts and nuts (360x360x185 mm)."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
RUST = ("steel", "#6E4228")
STEEL = ("steel", "#52565C")


def build():
    parts = []
    with s3d.facets(22):
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.cone(f"cap_{i}", 350, 44, d2=235), *RUST), z=i * 36))
        # Inverted top cap serving as mechanic parts tray
        parts.append(s3d.at(s3d.material(s3d.cone("tray_cap", 355, 52, d2=235), *CHROME), z=172, rx=180))
        # Loose salvaged hex nuts and bolts inside tray
        for bx, by in ((-55, -30), (25, 40), (65, -25), (-20, 55), (0, -10)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"nut_{bx}_{by}", 26, 18), *STEEL), x=bx, y=by, z=128))
    asm = s3d.assembly("hubcap_stack_parts_tray", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm

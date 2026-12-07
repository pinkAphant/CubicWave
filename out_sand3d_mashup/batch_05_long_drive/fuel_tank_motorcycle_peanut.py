"""Vintage rusted red motorcycle teardrop peanut fuel tank with chrome cap (460x260x235 mm)."""
import sand3d as s3d

RED_RUST = ("painted_metal", "#9C3428")
CHROME = ("chrome", "#CFD6DC")
BRASS = ("brass", "#B8903C")


def build():
    parts = []
    main = s3d.chamfer(s3d.material(s3d.box("tank_main", 440, 255, 205), *RED_RUST), 55)
    tunnel = s3d.at(s3d.box("frame_tunnel", 460, 88, 95), z=-5)
    parts.append(s3d.cut(main, tunnel))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_cap", 68, 28), *CHROME), x=-75, z=198))
        parts.append(s3d.at(s3d.material(s3d.cylinder("petcock", 22, 42), *BRASS), x=115, y=-95, z=0))
    asm = s3d.assembly("fuel_tank_motorcycle_peanut", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm

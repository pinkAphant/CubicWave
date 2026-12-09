"""Stylized low-poly tilt-whirl clamshell bumper car seated at z=0 (1550x1520x1380 mm)."""
import sand3d as s3d

TEAL = ("painted_metal", "#42A898")
CREAM = ("fabric", "#F2EDE2")
STEEL = ("steel", "#262A30")
RUBBER = ("rubber", "#1B1E22")
CHROME = ("chrome", "#D2D8DE")


def build():
    parts = []
    with s3d.facets(12):
        # 4 chunky rubber bumper wheels at z=0
        for wx in (-560, 560):
            for wy in (-480, 480):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 220, 120), *RUBBER), x=wx, y=wy, z=110, rx=90))

        # Central floor plate + scalloped clamshell spinner tub
        parts.append(s3d.at(s3d.material(s3d.box("floor_plate", 920, 920, 40), *STEEL), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tub_base", 1120, 320), *TEAL), z=260))
        parts.append(s3d.at(s3d.material(s3d.torus("tub_rim", 1120, 110), *CHROME), z=580))

        # Curved fabric canopy hood + center pole
        parts.append(s3d.at(s3d.material(s3d.box("canopy_hood", 760, 680, 420), *CREAM), y=180, z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_pole", 48, 760), *CHROME), y=120, z=260))
        parts.append(s3d.at(s3d.material(s3d.sphere("pole_cap", 110), *TEAL), y=120, z=1020))

    asm = s3d.assembly("ev_bumper_car_tilt_whirl_clamshell", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm

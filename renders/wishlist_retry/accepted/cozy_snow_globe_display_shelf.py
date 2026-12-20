"""Two-tier walnut curio shelf displaying four miniature glass snow globes."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
GLASS = ("glass", "#E6F4FA")
PINE = ("leaf", "#2A6B42")
CABIN = ("oak", "#8B5A2B")
MOUNTAIN = ("rock", "#7A828A")
MOON = ("light", "#F4E8B2")
SNOW = ("snow", "#F4F8FC")


def build():
    parts = []
    # Two-tier walnut shelf stand (420 x 120 x 180)
    for sx in (-202, 202):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_side_{sx}", 16, 120, 180), *WALNUT), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_bottom", 388, 120, 16), *WALNUT), x=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_mid", 388, 120, 16), *WALNUT), x=0, z=88))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_top", 388, 120, 16), *WALNUT), x=0, z=164))

    # Four miniature glass snow globes (2 on bottom shelf, 2 on top shelf)
    globe_specs = [
        ("pine", -100, 16, PINE),
        ("cabin", 100, 16, CABIN),
        ("mountain", -100, 104, MOUNTAIN),
        ("moon", 100, 104, MOON),
    ]
    with s3d.facets(8):
        for gname, gx, gz, mat in globe_specs:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"globe_base_{gname}", 64, 18), *WALNUT), x=gx, z=gz))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"globe_glass_{gname}", 68), *GLASS), x=gx, z=gz + 18))
            parts.append(s3d.at(s3d.material(s3d.cone(f"globe_inner_{gname}", 36, 36), *mat), x=gx, z=gz + 24))

    return s3d.assembly("cozy_snow_globe_display_shelf", *parts)

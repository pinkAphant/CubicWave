"""Two-tier walnut curio shelf displaying four miniature glass snow globes."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
GLASS = ("glass", "#E6F4FA")
PINE = ("leaf", "#2A6B3F")
CABIN = ("oak", "#8C5A34")
SNOW = ("snow", "#F4F8FB")
ROCK = ("rock", "#6B7078")
MOON = ("light", "#F5E6B8")

WIDTH = 420
DEPTH = 120
HEIGHT = 180


def build():
    parts = []
    # Two-tier walnut shelf stand (420 x 120 x 180)
    parts.append(s3d.at(s3d.material(s3d.box("shelf_base", 420, 120, 16), *WALNUT), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_mid", 420, 120, 14), *WALNUT), z=84))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_top", 420, 120, 14), *WALNUT), z=166))
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 16, 16, 166), *WALNUT), x=-202, y=52, z=14))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 16, 16, 166), *WALNUT), x=202, y=52, z=14))

    # 4 miniature glass snow globes (2 on lower shelf z=16, 2 on upper shelf z=98)
    with s3d.facets(8):
        for idx, (gx, gz, interior_mat, interior_name) in enumerate([
            (-140, 16, PINE, "pine"),
            (-45, 16, CABIN, "cabin"),
            (45, 98, ROCK, "mountain"),
            (140, 98, MOON, "moon"),
        ]):
            base = s3d.at(s3d.material(s3d.cylinder(f"globe_base_{idx}", 64, 18), *WALNUT), x=gx, y=-10, z=gz)
            interior = s3d.at(s3d.material(s3d.cone(f"globe_interior_{idx}", 44, 36, d2=12), *interior_mat), x=gx, y=-10, z=gz + 18)
            glass = s3d.at(s3d.material(s3d.sphere(f"globe_glass_{idx}", 68), *GLASS), x=gx, y=-10, z=gz + 18)
            parts.extend([base, interior, glass])

    return s3d.assembly("cozy_snow_globe_display_shelf", *parts)

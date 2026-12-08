"""Pastel wooden Easter Egg Hunt directional post with arrow plaques and bunny cutout."""
import sand3d as s3d

WHITE = ("painted_metal", "#FAF7F2")
PINK = ("oak", "#F472B6")
BLUE = ("oak", "#38BDF8")
YELLOW = ("oak", "#FDE047")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_base", 120, 24), *WHITE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_post", 48, 936), *WHITE), z=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("post_finial", 48), *YELLOW), z=912))

    # 3 pastel arrow plaques pointing different directions
    for i, (mat, dx, dz) in enumerate([(PINK, 110, 320), (BLUE, -110, 520), (YELLOW, 110, 720)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"arrow_plaque_{i}", 220, 24, 72), *mat), x=dx, z=dz))
        tip_x = dx + (140 if dx > 0 else -140)
        parts.append(s3d.at(s3d.material(s3d.wedge(f"arrow_tip_{i}", 80, 24, 72), *mat), x=tip_x, z=dz))

    # Mini bunny cutout plaque at z=180
    parts.append(s3d.at(s3d.material(s3d.box("bunny_body", 64, 20, 72), *WHITE), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("bunny_ear_l", 16, 16, 64), *WHITE), x=-16, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("bunny_ear_r", 16, 16, 64), *WHITE), x=16, z=240))

    return s3d.assembly("easter_egg_hunt_sign_arrow", *parts)

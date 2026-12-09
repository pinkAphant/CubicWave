"""Soul Rune Altar with hovering cyan soul-wisp cage (1220x1220x1650 mm)."""
import sand3d as s3d

ROCK_MAT = ('rock', '#c4baa6')
STEEL_MAT = ('steel', '#2e3440')
WISP_MAT = ('light', '#70e8ff')


def build():
    parts = []
    with s3d.facets(10):
        # Terraced pale sandstone pedestal seated at z=0
        step1 = s3d.chamfer(s3d.material(s3d.box("altar_step_1", 1220, 1220, 180), *ROCK_MAT), 16)
        step2 = s3d.at(s3d.chamfer(s3d.material(s3d.box("altar_step_2", 960, 960, 180), *ROCK_MAT), 14), z=180)
        ped = s3d.at(s3d.chamfer(s3d.material(s3d.box("altar_pedestal", 680, 680, 560), *ROCK_MAT), 18), z=360)
        slab = s3d.at(s3d.chamfer(s3d.material(s3d.box("altar_slab", 820, 820, 110), *ROCK_MAT), 16), z=920)
        parts.extend([step1, step2, ped, slab])

        # Four slender steel lantern hooks
        for i, (hx, hy) in enumerate(((-320, -320), (320, -320), (-320, 320), (320, 320))):
            hook = s3d.at(s3d.material(s3d.box(f"lantern_hook_{i}", 44, 44, 420), *STEEL_MAT), x=hx, y=hy, z=1030)
            parts.append(hook)

        # Hovering soul-wisp cage (open lattice bars + glowing core)
        for i, (cx, cy) in enumerate(((-110, -110), (110, -110), (-110, 110), (110, 110))):
            bar = s3d.at(s3d.material(s3d.box(f"wisp_bar_{i}", 26, 26, 320), *STEEL_MAT), x=cx, y=cy, z=1210)
            parts.append(bar)
        wisp_core = s3d.at(s3d.material(s3d.sphere("soul_wisp_core", 170), *WISP_MAT), z=1280)
        wisp_crown = s3d.at(s3d.material(s3d.cone("wisp_crown", 260, 140, d2=40), *WISP_MAT), z=1510)
        parts.extend([wisp_core, wisp_crown])

    return s3d.assembly("rune_altar_soul_lantern", *parts)

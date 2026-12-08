"""Ember Fire Rune Altar with four corner iron braziers and hovering flame crystal."""
import sand3d as s3d

ROCK_MAT = ('rock', '#2e2b2b')
IRON_MAT = ('steel', '#363940')
EMBER_MAT = ('light', '#ff5522')
LAVA_MAT = ('light', '#ff8833')
FLAME_CRYSTAL = ('light', '#ff4411')


def build():
    parts = []
    # Stepped charred basalt dais (1320 x 1320 x 240)
    step1 = s3d.at(s3d.material(s3d.box("basalt_dais_lower", 1320, 1320, 140), *ROCK_MAT), z=0)
    step2 = s3d.at(s3d.material(s3d.box("basalt_dais_upper", 1080, 1080, 100), *ROCK_MAT), z=140)
    parts.extend([step1, step2])

    # Central altar plinth & cracked lava-vein slab (z = 240..760)
    with s3d.facets(8):
        plinth = s3d.at(s3d.material(s3d.cylinder("altar_plinth", 480, 380), *ROCK_MAT), z=240)
        slab = s3d.at(s3d.material(s3d.box("altar_slab", 680, 520, 140), *ROCK_MAT), z=620)
        parts.extend([plinth, slab])

    # Glowing lava cracks on slab top
    for cx in (-180, 0, 180):
        parts.append(s3d.at(s3d.material(s3d.box(f"lava_vein_{cx}", 24, 360, 16), *LAVA_MAT), x=cx, z=756))

    # Four corner iron brazier bowls with glowing ember flames (z = 240..1120)
    with s3d.facets(8):
        for i, (bx, by) in enumerate(((-440, -440), (440, -440), (-440, 440), (440, 440))):
            ped = s3d.at(s3d.material(s3d.cylinder(f"brazier_ped_{i}", 140, 560), *IRON_MAT), x=bx, y=by, z=240)
            bowl = s3d.at(s3d.material(s3d.cone(f"brazier_bowl_{i}", 120, 180, d2=260), *IRON_MAT), x=bx, y=by, z=800)
            flame = s3d.at(s3d.material(s3d.cone(f"brazier_flame_{i}", 160, 140, d2=20), *EMBER_MAT), x=bx, y=by, z=980)
            parts.extend([ped, bowl, flame])

    # Hovering flame-cone crystal (z = 920..1520)
    with s3d.facets(8):
        crystal = s3d.at(s3d.material(s3d.cone("ember_flame_crystal", 220, 420, d2=24), *FLAME_CRYSTAL), z=920)
        parts.append(crystal)

    return s3d.assembly("rune_altar_fire_ember", *parts)

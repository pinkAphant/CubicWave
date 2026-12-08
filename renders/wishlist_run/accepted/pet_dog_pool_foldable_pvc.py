"""Foldable rigid-wall PVC backyard dog splash pool filled with water."""
import sand3d as s3d

PLASTIC = ("plastic", "#2A68C8")
WATER = ("water", "#8CE0FF")


def build():
    parts = []
    # 1200 x 1200 x 300 mm foldable PVC dog splash pool
    floor = s3d.at(s3d.material(s3d.box("pool_floor", 1200, 1200, 24), *PLASTIC), z=0)
    parts.append(floor)

    # 4 foldable rigid-wall PVC panels (1200 x 24 x 276 at z=24..300)
    wall_n = s3d.at(s3d.material(s3d.box("pool_wall_n", 1200, 24, 276), *PLASTIC), y=588, z=24)
    wall_s = s3d.at(s3d.material(s3d.box("pool_wall_s", 1200, 24, 276), *PLASTIC), y=-588, z=24)
    wall_e = s3d.at(s3d.material(s3d.box("pool_wall_e", 24, 1152, 276), *PLASTIC), x=588, z=24)
    wall_w = s3d.at(s3d.material(s3d.box("pool_wall_w", 24, 1152, 276), *PLASTIC), x=-588, z=24)
    parts.extend([wall_n, wall_s, wall_e, wall_w])

    # Shallow water fill (1152 x 1152 x 220 at z=24..244)
    water = s3d.at(s3d.material(s3d.box("pool_water", 1152, 1152, 220), *WATER), z=24)
    parts.append(water)

    return s3d.assembly("pet_dog_pool_foldable_pvc", *parts)

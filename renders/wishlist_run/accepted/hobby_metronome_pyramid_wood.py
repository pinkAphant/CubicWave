"""Classic pyramid mechanical wind-up metronome with brass pendulum."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
CREAM = ("birch", "#F2EAD8")
BRASS = ("brass", "#E0B43E")


def build():
    parts = []
    # Walnut base plinth (110 x 110 x 18)
    parts.append(s3d.at(s3d.material(s3d.box("metronome_base", 110, 110, 18), *WALNUT), z=0))

    # Tapered walnut pyramid body (z = 18..210)
    with s3d.facets(4):
        body = s3d.material(s3d.cone("walnut_pyramid_body", 104, 192, d2=16), *WALNUT)
        parts.append(s3d.at(body, z=18, rz=45))

    # Recessed cream scale plate on front face
    parts.append(s3d.at(s3d.material(s3d.box("scale_plate", 44, 10, 120), *CREAM), y=-34, z=48))

    # Brass pendulum rod + sliding weight
    parts.append(s3d.at(s3d.material(s3d.box("pendulum_rod", 6, 6, 148), *BRASS), y=-42, z=42))
    parts.append(s3d.at(s3d.material(s3d.box("pendulum_weight", 22, 10, 22), *BRASS), y=-42, z=118))

    # Side wind key
    with s3d.facets(8):
        key = s3d.material(s3d.cylinder("wind_key", 18, 16), *BRASS)
        parts.append(s3d.at(key, x=42, y=0, z=42, ry=90))

    return s3d.assembly("hobby_metronome_pyramid_wood", *parts)

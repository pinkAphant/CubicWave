"""Storybook brass gardener bunny seated at z=0."""
import sand3d as s3d

CONCRETE = ("concrete", "#8A8C8E")
BRASS = ("brass", "#B88A38")
COPPER = ("copper", "#C46D3B")
CARROT = ("plastic", "#F27824")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_base", 420, 60), *CONCRETE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_cap", 360, 40), *CONCRETE), z=60))
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_body", 240), *BRASS), y=20, z=100))
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_head", 160), *BRASS), y=-10, z=300))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ear_left", 44, 220), *BRASS), x=-48, y=10, z=420, rx=-10))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ear_right", 44, 220), *BRASS), x=48, y=10, z=420, rx=-10))
        parts.append(s3d.at(s3d.material(s3d.sphere("tail_puff", 90), *BRASS), y=140, z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("watering_can", 110, 130), *COPPER), x=150, y=-20, z=100))
        parts.append(s3d.at(s3d.material(s3d.cone("watering_spout", 40, 120, d2=20), *COPPER), x=200, y=-20, z=180, ry=45))
        parts.append(s3d.at(s3d.material(s3d.cone("carrot_body", 48, 140, d2=8), *CARROT), x=-150, y=-40, z=180, ry=-20))
    return s3d.assembly("sd_bunny_statue_brass_storybook_gardener", *parts)

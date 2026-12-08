"""Spring cherry-blossom garden arbor with curved pagoda roof (1650x1650x2350mm)."""
import sand3d as s3d

PINE = ("pine", "#F4F0EA")
LEAF = ("leaf", "#F4B8CC")
BARK = ("bark", "#5E4032")


def build():
    parts = []
    with s3d.facets(6):
        for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"col_{i}", 110, 2050), *PINE), x=sx * 700, y=sy * 700, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("beam_f", 1650, 100, 100), *PINE), y=-700, z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("beam_b", 1650, 100, 100), *PINE), y=700, z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("beam_l", 100, 1650, 100), *PINE), x=-700, z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("beam_r", 100, 1650, 100), *PINE), x=700, z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("roof_deck", 1500, 1500, 60), *BARK), z=2100))
    parts.append(s3d.at(s3d.material(s3d.wedge("roof_crown", 1650, 1650, 190, top=500), *LEAF), z=2160))
    return s3d.assembly("sd_spring_gazing_decor_cherry_blossom_gazebo_mini", *parts)

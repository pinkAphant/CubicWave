"""Spring cherry-blossom garden gazebo with white lattice columns and pink canopy."""
import sand3d as s3d

WHITE = ("pine", "#F4F0EA")
PINK = ("leaf", "#F4B8CC")
BARK = ("bark", "#5E4030")


def build():
    parts = []
    with s3d.facets(6):
        for name, x, y in [
            ("fl", -700, -700),
            ("fr", 700, -700),
            ("bl", -700, 700),
            ("br", 700, 700),
        ]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"col_{name}", 110, 1850), *WHITE), x=x, y=y, z=0))

    parts.append(s3d.at(s3d.material(s3d.box("beam_front", 1520, 90, 90), *WHITE), y=-700, z=1820))
    parts.append(s3d.at(s3d.material(s3d.box("beam_back", 1520, 90, 90), *WHITE), y=700, z=1820))
    parts.append(s3d.at(s3d.material(s3d.box("beam_left", 90, 1520, 90), *WHITE), x=-700, z=1820))
    parts.append(s3d.at(s3d.material(s3d.box("beam_right", 90, 1520, 90), *WHITE), x=700, z=1820))

    parts.append(s3d.at(s3d.material(s3d.box("roof_tier_1", 1650, 1650, 120), *PINK), z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("roof_tier_2", 1250, 1250, 120), *PINK), z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("roof_tier_3", 820, 820, 120), *PINK), z=2140))
    parts.append(s3d.at(s3d.material(s3d.box("roof_crown", 380, 380, 100), *BARK), z=2250))

    return s3d.assembly("sd_spring_gazing_decor_cherry_blossom_gazebo_mini", *parts)

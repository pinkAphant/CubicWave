"""Vertical bullet charcoal smoker with hinged fuel door and domed vent cap."""
import sand3d as s3d

PAINTED = ("painted_metal", "#202328")
STEEL = ("steel", "#A8B0B8")
BRASS = ("brass", "#D4A23E")

WIDTH = 520
DEPTH = 520
HEIGHT = 1120


def build():
    parts = []
    with s3d.facets(12):
        # Three steel feet at z=0..120
        for idx, (fx, fy) in enumerate([(-160, -160), (160, -160), (0, 180)]):
            foot = s3d.at(
                s3d.material(s3d.box(f"smoker_foot_{idx}", 44, 44, 120), *STEEL),
                x=fx,
                y=fy,
                z=0,
            )
            parts.append(foot)

        # Cylindrical tower (d=520, z=120..920)
        tower = s3d.at(
            s3d.material(s3d.cylinder("smoker_tower", WIDTH, 800), *PAINTED),
            z=120,
        )
        parts.append(tower)

        # Front fuel door on -Y (reaches y=-260)
        door = s3d.at(
            s3d.material(s3d.box("fuel_door", 180, 24, 180), *PAINTED),
            x=0,
            y=-248,
            z=240,
        )
        door_group = s3d.group("access_door_group", door)
        s3d.joint(
            "access_door_hinge",
            door_group,
            on=s3d.bbox(tower, "-X-Y-Z"),
            kind="revolute",
            axis="Z",
            range=(0, 105),
        )
        parts.append(door_group)

        # Brass thermometer on +Y (reaches y=+260)
        thermo = s3d.at(
            s3d.material(s3d.box("thermometer", 64, 24, 64), *BRASS),
            x=0,
            y=248,
            z=620,
        )
        parts.append(thermo)

        # Domed vent cap (z=920..1120)
        with s3d.facets(12):
            dome = s3d.at(
                s3d.material(s3d.dome("vent_cap", 480, 200), *PAINTED),
                z=920,
            )
            parts.append(dome)

    return s3d.assembly("sd_bbq_smoker_vertical_bullet_water", *parts)

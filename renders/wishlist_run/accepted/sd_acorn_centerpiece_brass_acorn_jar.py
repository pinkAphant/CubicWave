"""Lidded brass acorn candy jar with removable stem cap."""
import sand3d as s3d

WIDTH = 220
DEPTH = 220
HEIGHT = 320

CERAMIC = ("ceramic", "#EAE4D4")
BRASS = ("brass", "#C99A3B")


def build():
    with s3d.facets(12):
        # Smooth ceramic acorn body seated at z=0 (220 mm dia)
        body = s3d.at(
            s3d.material(s3d.cylinder("acorn_body", WIDTH, 220), *CERAMIC),
            z=0,
        )

        # Removable textured brass stem cap seated on top of body at z=220
        cap_cup = s3d.at(
            s3d.material(s3d.cylinder("brass_cap_cup", 200, 40), *BRASS),
            z=220,
        )
        cap_dome = s3d.at(
            s3d.material(s3d.dome("brass_cap_dome", 180, 40), *BRASS),
            z=260,
        )
        cap_stem = s3d.at(
            s3d.material(s3d.cylinder("brass_cap_stem", 24, 20), *BRASS),
            z=300,
        )
        cap_group = s3d.group("brass_stem_cap", cap_cup, cap_dome, cap_stem)
        s3d.joint(
            "cap_lift",
            cap_group,
            on=s3d.bbox(body, "+Z"),
            kind="prismatic",
            axis="Z",
            range=(0, 120),
        )

    return s3d.assembly("sd_acorn_centerpiece_brass_acorn_jar", body, cap_group)

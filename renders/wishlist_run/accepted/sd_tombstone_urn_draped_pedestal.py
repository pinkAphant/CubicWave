"""Victorian draped-urn tombstone with fluted pedestal and shroud collar."""
import sand3d as s3d

CONCRETE = ("concrete", "#727578")
ROCK = ("rock", "#5E6164")
FABRIC = ("fabric", "#8B8E90")


def build():
    parts = []
    with s3d.facets(10):
        # Fluted concrete square pedestal (480 x 480 x 700)
        ped_base = s3d.at(s3d.material(s3d.box("pedestal_base", 480, 480, 80), *CONCRETE), z=0)
        ped_shaft = s3d.at(s3d.material(s3d.box("pedestal_shaft", 380, 380, 540), *CONCRETE), z=80)
        ped_cap = s3d.at(s3d.material(s3d.box("pedestal_cap", 460, 460, 80), *CONCRETE), z=620)
        parts.extend([ped_base, ped_shaft, ped_cap])

        # Sculpted fabric shroud collar seated on pedestal cap
        shroud = s3d.at(s3d.material(s3d.cylinder("shroud_collar", 340, 120), *FABRIC), z=700)
        parts.append(shroud)

        # Turned rock funeral urn (z=820..1060)
        with s3d.facets(10):
            urn_foot = s3d.at(s3d.material(s3d.cylinder("urn_foot", 180, 60), *ROCK), z=820)
            urn_body = s3d.at(s3d.material(s3d.sphere("urn_body", 260), *ROCK), z=840)
            urn_neck = s3d.at(s3d.material(s3d.cylinder("urn_neck", 120, 60), *ROCK), z=1000)
            parts.extend([urn_foot, urn_body, urn_neck])

    return s3d.assembly("sd_tombstone_urn_draped_pedestal", *parts)

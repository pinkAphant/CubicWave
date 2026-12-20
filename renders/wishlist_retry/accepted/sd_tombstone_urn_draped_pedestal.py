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
        ped_shaft = s3d.at(s3d.material(s3d.box("pedestal_shaft", 360, 360, 540), *CONCRETE), z=80)
        ped_cap = s3d.at(s3d.material(s3d.box("pedestal_cap", 440, 440, 80), *CONCRETE), z=620)
        parts.extend([ped_base, ped_shaft, ped_cap])

        # Sculpted fabric shroud collar seated on pedestal cap at z=700
        shroud = s3d.at(s3d.material(s3d.cone("shroud_collar", 340, 120, d2=220), *FABRIC), z=700)
        # Turned rock funeral urn (d=240, h=240) seated on shroud at z=820
        urn_foot = s3d.at(s3d.material(s3d.cylinder("urn_foot", 140, 40), *ROCK), z=820)
        urn_body = s3d.at(s3d.material(s3d.sphere("urn_body", 240), *ROCK), z=820)
        urn_neck = s3d.at(s3d.material(s3d.cylinder("urn_neck", 110, 60), *ROCK), z=960)
        urn_lid = s3d.at(s3d.material(s3d.cone("urn_lid", 140, 40, d2=40), *ROCK), z=1020)
        parts.extend([shroud, urn_foot, urn_body, urn_neck, urn_lid])

    return s3d.assembly("sd_tombstone_urn_draped_pedestal", *parts)

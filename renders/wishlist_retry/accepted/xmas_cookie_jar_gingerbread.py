"""Ceramic gingerbread cottage cookie jar with lift-off frosted roof lid."""
import sand3d as s3d

BROWN = ("ceramic", "#9e6234")
SNOW = ("snow", "#faf7f2")
RED = ("glossy_plastic", "#d42626")
WHITE = ("snow", "#ffffff")


def build():
    parts = []
    with s3d.facets(8):
        # Hollowed ceramic house body (210 x 180 x 190 at z=0)
        house_outer = s3d.at(
            s3d.material(s3d.box("gingerbread_house_body", 210, 180, 190), *BROWN),
            z=0,
        )
        house_cav = s3d.at(
            s3d.box("house_interior_cavity", 186, 156, 176),
            z=14,
        )
        house = s3d.cut(house_outer, house_cav)
        parts.append(house)

        # Peppermint door relief on front (-Y)
        door = s3d.at(
            s3d.material(s3d.box("peppermint_door_relief", 56, 12, 96), *RED),
            y=-94,
            z=14,
        )
        door_top = s3d.at(
            s3d.material(s3d.box("peppermint_door_arch", 56, 12, 20), *WHITE),
            y=-94,
            z=110,
        )
        parts.extend([door, door_top])

        # Lift-off frosted gable roof lid (z=190..260)
        roof_base = s3d.at(
            s3d.material(s3d.box("frosted_roof_lid", 210, 180, 24), *SNOW),
            z=190,
        )
        roof_peak = s3d.at(
            s3d.material(s3d.wedge("gable_roof_peak", 210, 180, 46, top=20), *SNOW),
            z=214,
        )
        lid_grp = s3d.group("roof_lid_group", roof_base, roof_peak)
        parts.append(s3d.joint("lid_lift", lid_grp, on=s3d.bbox(house, "+Z"), kind="prismatic", axis="Z", range=(0, 120)))

    return s3d.assembly("xmas_cookie_jar_gingerbread", *parts)

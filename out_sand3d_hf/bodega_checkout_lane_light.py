"""Vertical supermarket checkout lane number marker pole seated at z=0 (220x220x2150 mm): square dark steel (#2B2F34) base flange (220x220x20 mm), vertical brushed_steel (#C4CCD2) tube pole (d=48, h=1880 mm, facets(10)), topped at z=1900..2150 by an illuminated beveled yellow-white light (#FFF0A8) lantern cube with dark painted_metal (#22252A) top and bottom trim caps."""
import sand3d as s3d

STEEL = ("steel", "#2B2F34")
POLE = ("brushed_steel", "#C4CCD2")
LIGHT = ("light", "#FFF0A8")
TRIM = ("painted_metal", "#22252A")

PIECE_META = {"no_collider": ["lane_light_trim"]}


def build():
    base_flange = s3d.material(
        s3d.at(s3d.box("lane_base_flange", 220, 220, 20), z=0), *STEEL
    )
    pole_tube = s3d.material(
        s3d.at(s3d.extrude("lane_pole_tube", s3d.polygon(10, 48), 1880), z=20),
        *POLE,
    )
    lantern_cube = s3d.material(
        s3d.at(s3d.box("lane_light_cube", 140, 140, 140), z=1900), *LIGHT, emission=1.2
    )
    top_trim = s3d.material(
        s3d.at(s3d.box("lane_light_trim", 160, 160, 20), z=2030), *TRIM
    )
    bottom_trim = s3d.material(
        s3d.at(s3d.box("lane_light_trim", 160, 160, 20), z=1760), *TRIM
    )
    return s3d.assembly(
        "bodega_checkout_lane_light",
        base_flange,
        pole_tube,
        lantern_cube,
        top_trim,
        bottom_trim,
    )

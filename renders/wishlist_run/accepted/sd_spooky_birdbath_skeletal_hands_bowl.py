"""Skeletal-arm birdbath with bone-ribbed struts and crimson water."""
import sand3d as s3d

ROCK = ("rock", "#4F5255")
BONE = ("ceramic", "#DFD7C8")
BOWL = ("concrete", "#6E7072")
WATER = ("water", "#781822")

WIDTH = 520
DEPTH = 520
HEIGHT = 880


def build():
    parts = []
    with s3d.facets(8):
        plinth = s3d.at(s3d.material(s3d.cylinder("mossy_rock_plinth", 420, 120), *ROCK), z=0)
        parts.append(plinth)
        for i, (x, y) in enumerate(((0, 140), (-140, -80), (140, -80))):
            strut = s3d.at(s3d.material(s3d.cylinder(f"bone_ribbed_strut_{i}", 48, 520), *BONE), x=x, y=y, z=120)
            parts.append(strut)
        bowl_outer = s3d.at(s3d.material(s3d.cylinder("concrete_birdbath_bowl", 520, 240), *BOWL), z=640)
        bowl_cut = s3d.at(s3d.cylinder("birdbath_bowl_cavity", 420, 180), z=720)
        bowl = s3d.cut(bowl_outer, bowl_cut)
        parts.append(bowl)
        water = s3d.at(s3d.material(s3d.cylinder("crimson_water_surface", 400, 20), *WATER), z=720)
        parts.append(water)
    return s3d.assembly("sd_spooky_birdbath_skeletal_hands_bowl", *parts)

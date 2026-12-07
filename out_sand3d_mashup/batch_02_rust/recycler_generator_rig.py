"""Diesel-generator powered field recycler mounted on steel trailer skid 2160x1180x1680 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#C2942A")
GEN = ("painted_metal", "#3E5648")
STEEL = ("steel", "#383D42")
PIPE = ("brushed_steel", "#707880")
LED = ("light", "#30E660")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 2160, 1180, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_housing", 1520, 1060, 1140), *BODY), x=-260, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("hopper_collar", 1340, 900, 380), *STEEL), x=-260, z=1260))
    parts.append(s3d.at(s3d.material(s3d.wedge("output_chute", 440, 260, 240), *STEEL), x=-260, y=-550, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_panel", 240, 70, 300), *STEEL), x=280, y=-560, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("power_led", 48, 20, 48), *LED), x=280, y=-604, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("diesel_gen", 540, 820, 760), *GEN), x=740, z=120))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.tube("gen_exhaust", 90, 66, 680), *PIPE), x=740, z=880))
    return s3d.assembly("recycler_generator_rig", *parts)

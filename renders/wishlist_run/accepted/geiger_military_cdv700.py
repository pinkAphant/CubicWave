"""Civil-defense CDV-700 style analog survey meter seated at z=0 (230x125x175 mm)."""
import sand3d as s3d

CASE = ("painted_metal", "#c69828")
CHROME = ("chrome", "#cfd6dc")
STEEL = ("brushed_steel", "#969ca2")
DARK = ("painted_metal", "#23262A")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("case_body", 118, 128), *CASE), x=-45, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gm_wand", 34, 175), *STEEL), x=82, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("range_knob", 44, 22), *DARK), x=-45, y=-52, z=64, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("handle_bar", 150, 16, 16), *CHROME), x=-20, z=159))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_l", 16, 16, 40), *CHROME), x=-88, z=122))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_r", 16, 16, 40), *CHROME), x=48, z=122))
    return s3d.assembly("geiger_military_cdv700", *parts)

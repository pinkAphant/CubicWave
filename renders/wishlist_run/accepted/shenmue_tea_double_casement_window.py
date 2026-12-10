"""Shenmue PS2-style tea_garden double casement window seated at z=0: bamboo (#b5a167) and dark bronze (#4a3d2e) real double casement window unit with shuttered side panels and stone sill. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BAMBOO = ("oak", "#b5a167")
BRONZE = ("copper", "#4a3d2e")
STONE = ("concrete", "#8d8a80")
PANE = ("glass", "#96b8c8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("stone_sill", 1250, 300, 80), *STONE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_l", 90, 120, 1220), *BAMBOO), x=-600, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("frame_r", 90, 120, 1220), *BAMBOO), x=600, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("frame_top", 1200, 120, 90), *BAMBOO), z=1210))
    parts.append(s3d.at(s3d.material(s3d.box("frame_mid", 1200, 120, 70), *BAMBOO), z=620))
    parts.append(s3d.at(s3d.material(s3d.box("glass_pane", 1110, 24, 520), *PANE), z=690))
    parts.append(s3d.at(s3d.material(s3d.box("shutter_l", 220, 40, 1040), *BRONZE), x=-715, z=160, rz=25))
    parts.append(s3d.at(s3d.material(s3d.box("shutter_r", 220, 40, 1040), *BRONZE), x=715, z=160, rz=-25))
    return s3d.assembly("shenmue_tea_double_casement_window", *parts)

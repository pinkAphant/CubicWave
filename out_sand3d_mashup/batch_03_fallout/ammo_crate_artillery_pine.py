"""Stenciled pine-wood heavy artillery shell ordnance crate (1040x520x420mm)."""
import sand3d as s3d

BODY = ("pine", "#8E7048")
TRIM = ("painted_metal", "#3A3E42")
STEEL = ("steel", "#2A2E34")
BRASS = ("brass", "#C89E42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_l", 90, 520, 48), *STEEL), x=-400, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_r", 90, 520, 48), *STEEL), x=400, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_box", 1040, 520, 292), *BODY), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 1058, 538, 80), *TRIM), z=340))
    parts.append(s3d.at(s3d.material(s3d.box("band_l", 48, 544, 360), *STEEL), x=-347, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("band_r", 48, 544, 360), *STEEL), x=346, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_l", 46, 26, 90), *BRASS), x=-260, y=-270, z=290))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_r", 46, 26, 90), *BRASS), x=260, y=-270, z=290))
    return s3d.assembly("ammo_crate_artillery_pine", *parts)

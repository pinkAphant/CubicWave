"""Desk-pedestal laboratory scintillation counter stand (420x380x620mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#D2D0C6")
TRIM = ("painted_metal", "#3E5868")
STEEL = ("steel", "#2A2E34")
CONCRETE = ("concrete", "#787A74")
GLOW = ("light", "#48E8FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("desk_base", 420, 380, 120), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("meter_body", 380, 320, 320), *TRIM), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("readout_glass", 310, 20, 180), *GLOW), y=-164, z=200))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("probe_tower", 64, 180), *STEEL), x=140, z=440))
    return s3d.assembly("geiger_stand_lab_scintillator", *parts)

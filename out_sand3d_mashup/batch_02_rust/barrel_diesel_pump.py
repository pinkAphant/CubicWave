"""Fuel drum fitted with vertical rotary hand-crank siphon pump and nozzle 740x680x1520 mm."""
import sand3d as s3d

DRUM = ("painted_metal", "#C69428")
PUMP = ("steel", "#40464C")
HOSE = ("rubber", "#242629")
HANDLE = ("painted_metal", "#B8342A")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_body", 590, 910), *DRUM), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_pipe", 54, 460), *PUMP), x=-80, z=910))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_head", 170, 150), *PUMP), x=-80, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("crank_arm", 180, 36, 36), *HANDLE), x=60, z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("hose_spout", 220, 44, 44), *HOSE), x=-220, z=1360))
    return s3d.assembly("barrel_diesel_pump", *parts)

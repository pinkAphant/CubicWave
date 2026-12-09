"""Linear high-output xenon strobe fixture on weighted floor stand."""
import sand3d as s3d

ALU = ("aluminium", "#282C32")
STEEL = ("steel", "#383E45")
FLASH = ("light", "#F4F8FF")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("strobe_foot", 320, 40), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("strobe_pole", 48, 1120), *STEEL), z=40))
        parts.append(s3d.at(s3d.material(s3d.box("strobe_head", 1120, 120, 120), *ALU), z=1160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("xenon_tube", 64, 1040), *FLASH), ry=90, x=-520, y=-64, z=1220))
    return s3d.assembly("ev_laser_fx_dmx_strobe_bar", *parts)

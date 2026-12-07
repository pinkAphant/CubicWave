"""Water-filled orange-and-white plastic highway crash barrier (2000x560x860mm)."""
import sand3d as s3d

PRI = ("plastic", "#FF5E1A")
SEC = ("painted_metal", "#F4F6F8")
LIGHT = ("light", "#22262C")
STEEL = ("steel", "#2D323A")
RUBBER = ("rubber", "#1C1F24")
GLASS = ("glass", "#C8E0EC")


def build():
    parts = []
    # Molded interlocking water-filled plastic crash barrier
    parts.append(s3d.material(s3d.box("lower_hull_1", 2000, 560, 360), *PRI))
    parts.append(s3d.at(s3d.material(s3d.wedge("upper_hull_2", 2000, 520, 500, top=220), *PRI), z=360))
    parts.append(s3d.at(s3d.material(s3d.box("center_band_3", 640, 540, 260), *SEC), z=260))
    parts.append(s3d.at(s3d.material(s3d.cylinder("fill_cap_4", 96, 40), *STEEL), x=-600, z=860))
    parts.append(s3d.at(s3d.material(s3d.cylinder("fill_cap_5", 96, 40), *STEEL), x=600, z=860))
    return s3d.assembly("police_barricade_water_crash", *parts)

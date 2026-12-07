"""Wheeled hotel-service bulk waste & linen tilt-truck dumpster (1480x840x1040mm)."""
import sand3d as s3d

BODY = ("plastic", "#495057")
LID = ("plastic", "#22262C")
ACC = ("painted_metal", "#ADB5BD")
STEEL = ("steel", "#262A30")
RUBBER = ("rubber", "#16191E")


def build():
    parts = []
    # Wheeled bulk hotel waste tilt-truck dumpster
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_1", 180, 54), *RUBBER), x=-520, y=-320, z=90, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_2", 180, 54), *RUBBER), x=-520, y=320, z=90, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_3", 180, 54), *RUBBER), x=520, y=-320, z=90, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_4", 180, 54), *RUBBER), x=520, y=320, z=90, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("frame_5", 1340, 760, 80), *STEEL), z=160))
    parts.append(s3d.at(s3d.material(s3d.box("tub_6", 1440, 820, 760), *BODY), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("rim_7", 1480, 860, 60), *LID), z=980))
    parts.append(s3d.at(s3d.material(s3d.cylinder("push_bar_8", 36, 760), *ACC), x=-740, z=920, rx=90))
    return s3d.assembly("dumpster_bin_hotel_cart", *parts)

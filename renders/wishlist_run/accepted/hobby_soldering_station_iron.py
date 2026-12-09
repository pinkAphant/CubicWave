"""Digital soldering iron station with brass sponge holder."""
import sand3d as s3d

BASE = ("painted_metal", "#2A68C8")
STEEL = ("steel", "#23262C")
BRASS = ("brass", "#D9AC3C")
RED = ("light", "#FF4242")
SILVER = ("chrome", "#C8D0D8")


def build():
    parts = []
    parts.append(s3d.chamfer(s3d.material(s3d.box("station_base", 180, 160, 48), *BASE), 4))
    parts.append(s3d.at(s3d.material(s3d.box("readout", 56, 10, 22), *RED), x=-36, y=-80, z=14))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("temp_dial", 34, 22), *STEEL), x=48, y=-30, z=48))
        parts.append(s3d.at(s3d.material(s3d.cylinder("iron_handle", 26, 110), *STEEL), x=62, y=20, z=62, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("iron_tip", 14, 34, d2=2), *BRASS), x=-48, y=20, z=62, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("solder_spool", 48, 24), *SILVER), x=-56, y=44, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("spring_stand", 48, 48, 56), *STEEL), x=62, y=20, z=48))
    return s3d.assembly("hobby_soldering_station_iron", *parts)

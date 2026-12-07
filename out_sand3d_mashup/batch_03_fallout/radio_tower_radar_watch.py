"""Rotating radar-sweep wasteland watchtower comms mast (1800x1800x4900mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#4E5650")
ACCENT = ("painted_metal", "#D4A428")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")
BEACON = ("light", "#5CFF88")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foundation_pad", 1800, 1800, 260), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("transceiver_box", 680, 520, 740), *MAIN), y=240, z=260))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tower_trunk", 280, 3840), *MAIN), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("radar_housing", 580, 520, 420), *ACCENT), z=4100))
    parts.append(s3d.at(s3d.material(s3d.box("radar_sail", 1680, 120, 480), *STEEL), y=-240, z=4420))
    parts.append(s3d.at(s3d.material(s3d.box("beacon_bar", 260, 120, 90), *BEACON), z=4800))
    return s3d.assembly("radio_tower_radar_watch", *parts)

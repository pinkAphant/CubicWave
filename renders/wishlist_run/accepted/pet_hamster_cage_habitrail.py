"""Modular hamster cage with running wheel, water bottle, and external tube loop."""
import sand3d as s3d

TRAY = ("plastic", "#38B6FF")
WIRE = ("steel", "#DCE2E8")
WHEEL = ("plastic", "#FFCA3A")
TUBE = ("glass", "#FF5983")
BOTTLE = ("glass", "#48C4C8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("cage_tray", 520, 340, 120), *TRAY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cage_bedding", 490, 310, 30), "sand", "#E6C990"), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("wire_back", 520, 12, 240), *WIRE), y=164, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("wire_left", 12, 340, 240), *WIRE), x=-254, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("wire_right", 12, 340, 240), *WIRE), x=254, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("wire_front", 520, 12, 240), *WIRE), y=-164, z=120))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.torus("run_wheel", 180, 24), *WHEEL), x=-120, y=100, z=210, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub", 48, 40), *WHEEL), x=-120, y=100, z=210, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_bottle", 70, 140), *BOTTLE), x=210, y=-100, z=140))
        parts.append(s3d.at(s3d.material(s3d.tube("tube_loop", 90, 68, 180), *TUBE), x=120, y=-100, z=150))
    return s3d.assembly("pet_hamster_cage_habitrail", *parts)

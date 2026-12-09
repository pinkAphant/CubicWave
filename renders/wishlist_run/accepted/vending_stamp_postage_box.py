"""Brass-and-enamel mechanical postage stamp dispenser seated at z=0."""
import sand3d as s3d

BLUE = ("painted_metal", "#22387A")
CHROME = ("chrome", "#CFD6DC")
BRASS = ("brass", "#C49A42")
PAPER = ("plastic", "#F4F2EC")


def build():
    parts = []
    # Base plinth at z=0
    parts.append(s3d.at(s3d.material(s3d.box("dispenser_plinth", 340, 220, 24), *BLUE), z=0))
    # Main blue steel wall box (z=24..440)
    parts.append(s3d.at(s3d.material(s3d.box("wall_box", 340, 220, 416), *BLUE), z=24))
    # Top brass crown trim (z=440..480)
    parts.append(s3d.at(s3d.material(s3d.box("crown_trim", 340, 220, 40), *BRASS), z=440))

    # Front stamp tear-slot & paper stack window
    parts.append(s3d.at(s3d.material(s3d.box("stamp_window", 180, 16, 120), *PAPER), x=-40, y=-112, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("tear_slot", 140, 16, 24), *CHROME), x=-40, y=-112, z=160))

    # Twin chrome coin slides + brass push knobs on right side
    with s3d.facets(10):
        for i, kz in enumerate((180, 280)):
            parts.append(s3d.at(s3d.material(s3d.box(f"coin_slide_{i}", 24, 60, 48), *CHROME), x=174, y=-20, z=kz))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"brass_knob_{i}", 36, 28), *BRASS), x=176, y=-20, z=kz + 6, ry=90))

    return s3d.assembly("vending_stamp_postage_box", *parts)

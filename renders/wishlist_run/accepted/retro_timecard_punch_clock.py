"""Mechanical factory timecard punch clock with analog dial and stamp throat."""
import sand3d as s3d

METAL = ("painted_metal", "#5C646C")
STEEL = ("brushed_steel", "#969CA2")
GLASS = ("glass", "#D8EEF4")
DIAL = ("ceramic", "#F4F2EC")
INK = ("painted_metal", "#1E2228")


def build():
    parts = []
    # Cast-metal housing (290 x 220 x 380)
    base_plate = s3d.at(s3d.material(s3d.box("clock_base_plate", 290, 220, 24), *METAL), z=0)
    back_wall = s3d.at(s3d.material(s3d.box("clock_back_wall", 290, 24, 356), *METAL), y=98, z=24)
    left_wall = s3d.at(s3d.material(s3d.box("clock_left_wall", 24, 196, 356), *METAL), x=-133, y=-12, z=24)
    right_wall = s3d.at(s3d.material(s3d.box("clock_right_wall", 24, 196, 356), *METAL), x=133, y=-12, z=24)
    top_cap = s3d.at(s3d.material(s3d.box("clock_top_cap", 290, 220, 24), *METAL), z=356)
    front_lower = s3d.at(s3d.material(s3d.box("clock_front_lower", 242, 20, 140), *METAL), y=-98, z=24)
    parts.extend([base_plate, back_wall, left_wall, right_wall, top_cap, front_lower])

    # Brushed-steel card-stamp throat & timecard slot
    stamp_throat = s3d.at(s3d.material(s3d.box("card_stamp_throat", 180, 28, 56), *STEEL), y=-100, z=120)
    parts.append(stamp_throat)

    # Circular analog clock face (d=180, protruding to y=-110 -> total Y=220 mm)
    with s3d.facets(14):
        dial_ring = s3d.at(s3d.material(s3d.cylinder("clock_dial_ring", 180, 20), *STEEL), y=-96, z=250, rx=90)
        dial_face = s3d.at(s3d.material(s3d.cylinder("clock_dial_face", 156, 10), *DIAL), y=-100, z=250, rx=90)
        glass_cover = s3d.at(s3d.material(s3d.cylinder("clock_glass_cover", 164, 10), *GLASS), y=-106, z=250, rx=90)
        parts.extend([dial_ring, dial_face, glass_cover])

    # Hour & minute hands
    hour_hand = s3d.at(s3d.material(s3d.box("clock_hour_hand", 10, 8, 48), *INK), y=-112, z=250)
    min_hand = s3d.at(s3d.material(s3d.box("clock_min_hand", 8, 8, 66), *INK), x=22, y=-112, z=246, ry=55)
    parts.extend([hour_hand, min_hand])

    return s3d.assembly("retro_timecard_punch_clock", *parts)

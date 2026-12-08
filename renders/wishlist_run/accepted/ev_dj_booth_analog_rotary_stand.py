"""Minimalist oak and steel analog rotary DJ booth with brass mixer (1200x640x980mm)."""
import sand3d as s3d

OAK = ("oak", "#8A5E36")
STEEL = ("steel", "#2C3036")
BRASS = ("brass", "#C89838")
DARK = ("painted_metal", "#1E2024")


def build():
    parts = []
    # Oak tabletop at z=920..960
    parts.append(s3d.at(s3d.material(s3d.box("oak_tabletop", 1200, 640, 40), *OAK), z=920))
    # Twin steel A-frame side legs
    for sx in (-560, 560):
        parts.append(s3d.at(s3d.material(s3d.box(f"steel_leg_f_{sx}", 44, 44, 920), *STEEL), x=sx, y=-280, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"steel_leg_b_{sx}", 44, 44, 920), *STEEL), x=sx, y=280, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"steel_foot_{sx}", 44, 640, 36), *STEEL), x=sx, y=0, z=0))
    # Brass rotary club mixer in center
    parts.append(s3d.at(s3d.material(s3d.box("brass_mixer", 280, 320, 60), *BRASS), x=0, y=0, z=960))
    with s3d.facets(8):
        for kx in (-80, 0, 80):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rotary_knob_{kx}", 36, 24), *DARK), x=kx, y=-60, z=1020))
    # Twin CDJ decks flanking mixer
    for sx in (-340, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"cdj_deck_{sx}", 320, 360, 48), *DARK), x=sx, y=0, z=960))
        parts.append(s3d.at(s3d.material(s3d.cylinder(f"jog_wheel_{sx}", 180, 20), *BRASS), x=sx, y=-20, z=1008))
    asm = s3d.assembly("ev_dj_booth_analog_rotary_stand", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm

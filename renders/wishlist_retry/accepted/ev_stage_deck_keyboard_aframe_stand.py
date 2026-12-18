"""1250x680x1180 mm stylized low-poly stage deck (keyboard aframe stand) seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#2C3036")
BLACK = ("painted_metal", "#1A1D22")
IVORY = ("plastic", "#F2EFE6")
BLACK_KEY = ("painted_metal", "#14161A")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # 2-tier A-frame stage stand holding lower 88-key workstation and upper synth
    for sx in (-560, 560):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_front_{sx}", 44, 44, 720), *STEEL), x=sx, y=-260, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_rear_{sx}", 44, 44, 720), *STEEL), x=sx, y=260, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_strut_{sx}", 36, 560, 36), *STEEL), x=sx, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("lower_rail_f", 1160, 36, 36), *STEEL), y=-260, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("lower_rail_b", 1160, 36, 36), *STEEL), y=260, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("lower_deck", 1250, 320, 44), *BLACK), y=-180, z=390))
    parts.append(s3d.at(s3d.material(s3d.box("lower_keys", 1180, 110, 20), *IVORY), y=-280, z=434))
    parts.append(s3d.at(s3d.material(s3d.box("riser_l", 36, 220, 320), *STEEL), x=-520, y=140, z=434))
    parts.append(s3d.at(s3d.material(s3d.box("riser_r", 36, 220, 320), *STEEL), x=520, y=140, z=434))
    parts.append(s3d.at(s3d.material(s3d.box("upper_deck", 1250, 300, 44), *BLACK), y=190, z=750))
    parts.append(s3d.at(s3d.material(s3d.box("upper_keys", 1180, 110, 20), *IVORY), y=90, z=794))
    parts.append(s3d.at(s3d.material(s3d.box("upper_panel", 1180, 120, 24), *BLACK_KEY), y=250, z=794))
    return s3d.assembly("ev_stage_deck_keyboard_aframe_stand", *parts)

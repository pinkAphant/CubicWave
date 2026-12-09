"""Stainless interlock cleanroom pass-through airlock box with glass door and UV indicator."""
import sand3d as s3d

STEEL = ("brushed_steel", "#9EA4AA")
GLASS = ("glass", "#CDE4EA")
UV_GREEN = ("light", "#44DD66")
DARK = ("painted_metal", "#2A2E34")

W, D, H = 680, 580, 680


def build():
    parts = []
    # Hollowed brushed_steel chamber (680 x 580 x 680)
    outer = s3d.at(s3d.material(s3d.box("chamber_outer", 680, 580, 680), *STEEL), z=0)
    inner_cut = s3d.at(s3d.box("chamber_cavity", 600, 520, 600), x=0, y=0, z=40)
    front_cut = s3d.at(s3d.box("chamber_front_open", 420, 60, 460), x=0, y=-280, z=110)
    chamber = s3d.cut(outer, inner_cut, front_cut)
    parts.append(chamber)

    # Framed hinged glass door on front (-Y)
    frame_l = s3d.at(s3d.material(s3d.box("door_frame_l", 36, 36, 460), *STEEL), x=-210, y=-290, z=110)
    frame_r = s3d.at(s3d.material(s3d.box("door_frame_r", 36, 36, 460), *STEEL), x=210, y=-290, z=110)
    frame_t = s3d.at(s3d.material(s3d.box("door_frame_t", 456, 36, 36), *STEEL), x=0, y=-290, z=534)
    frame_b = s3d.at(s3d.material(s3d.box("door_frame_b", 456, 36, 36), *STEEL), x=0, y=-290, z=110)
    door_glass = s3d.at(s3d.material(s3d.box("door_glass_pane", 384, 16, 384), *GLASS), x=0, y=-290, z=146)
    parts.extend([frame_l, frame_r, frame_t, frame_b, door_glass])

    # Mechanical interlock latch on right (+X)
    latch = s3d.at(s3d.material(s3d.box("interlock_latch", 24, 64, 120), *DARK), x=340, y=-220, z=280)
    parts.append(latch)

    # UV indicator light on top (+Z)
    with s3d.facets(10):
        uv = s3d.at(s3d.material(s3d.cylinder("uv_indicator", 48, 24), *UV_GREEN), x=220, y=180, z=656)
        parts.append(uv)

    return s3d.assembly("airlock_cleanroom_passbox", *parts)

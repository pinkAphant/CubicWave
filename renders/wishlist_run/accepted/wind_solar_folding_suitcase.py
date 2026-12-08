"""Portable folding A-frame solar suitcase kit seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#A6ACC2")
PV = ("glass", "#1E324A")
STEEL = ("steel", "#585C62")
CTRL = ("plastic", "#23262A")


def build():
    parts = []
    # Twin hinged aluminium-framed dark-blue PV panels propped at 40 deg on rear kickstands
    for side, px in [("left", -205), ("right", 205)]:
        frame = s3d.at(s3d.material(s3d.box(f"pv_frame_{side}", 400, 520, 24), *ALU), x=px, z=260, rx=40)
        glass = s3d.at(s3d.material(s3d.box(f"pv_glass_{side}", 360, 480, 12), *PV), x=px, y=0, z=272, rx=40)
        parts.extend([frame, glass])

    # Telescoping steel rear kickstands + side charge controller
    for side, kx in [("left", -280), ("right", 280)]:
        leg = s3d.at(s3d.material(s3d.box(f"kickstand_{side}", 24, 24, 340), *STEEL), x=kx, y=180, z=0)
        parts.append(leg)

    ctrl = s3d.at(s3d.material(s3d.box("charge_controller", 90, 60, 120), *CTRL), x=320, y=-120, z=0)
    parts.append(ctrl)

    return s3d.assembly("wind_solar_folding_suitcase", *parts)

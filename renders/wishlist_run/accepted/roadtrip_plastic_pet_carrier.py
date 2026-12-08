"""Two-piece ventilated pet travel kennel with hinged front gate."""
import sand3d as s3d

WIDTH = 440
DEPTH = 640
HEIGHT = 420
LOWER_H = 180
UPPER_H = 240

LOWER = ("plastic", "#eae8e0")
UPPER = ("plastic", "#2e5896")
GATE = ("chrome", "#cfd6dc")


def build():
    parts = []
    # Lower shell (z=0..180)
    lower_outer = s3d.at(s3d.material(s3d.box("lower_shell", WIDTH, DEPTH, LOWER_H), *LOWER), z=0)
    lower_cav = s3d.at(s3d.box("lower_cavity", WIDTH - 24, DEPTH - 24, LOWER_H - 16), z=16)
    lower_shell = s3d.cut(lower_outer, lower_cav)
    parts.append(lower_shell)

    # Upper shell (z=180..420)
    upper_outer = s3d.at(s3d.material(s3d.box("upper_shell", WIDTH, DEPTH, UPPER_H), *UPPER), z=LOWER_H)
    upper_cav = s3d.at(s3d.box("upper_cavity", WIDTH - 24, DEPTH - 24, UPPER_H - 16), z=LOWER_H + 16)
    upper_shell = s3d.cut(upper_outer, upper_cav)
    parts.append(upper_shell)

    # Chrome wire front gate on hinged door (y = -308..-320)
    gate_frame = s3d.at(s3d.material(s3d.box("gate_frame", 320, 12, 220), *GATE), y=-314, z=180)
    gate_open = s3d.at(s3d.box("gate_opening", 280, 20, 180), y=-314, z=200)
    gate_frame = s3d.cut(gate_frame, gate_open)
    bars = [gate_frame]
    for bx in (-90, -30, 30, 90):
        bar = s3d.at(s3d.material(s3d.box(f"gate_bar_{bx}", 10, 10, 180), *GATE), x=bx, y=-314, z=200)
        bars.append(bar)
    gate_group = s3d.group("front_gate_group", *bars)
    s3d.joint("door_hinge", gate_group, on=s3d.bbox(upper_shell, "-X-Y-Z"), kind="revolute", axis="Z", range=(0, 105))
    parts.append(gate_group)

    return s3d.assembly("roadtrip_plastic_pet_carrier", *parts)

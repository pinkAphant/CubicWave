"""Two-piece ventilated pet travel kennel with hinged front gate."""
import sand3d as s3d

WIDTH = 440
DEPTH = 640
HEIGHT = 420
LOWER_H = 190
UPPER_H = HEIGHT - LOWER_H

LOWER = ("plastic", "#eae8e0")
UPPER = ("plastic", "#2e5896")
CHROME = ("chrome", "#cfd6dc")


def build():
    parts = []
    # Lower shell (z=0..190) hollowed inside
    lower_outer = s3d.at(s3d.material(s3d.box("lower_shell", WIDTH, DEPTH, LOWER_H), *LOWER), z=0)
    lower_cav = s3d.at(s3d.box("lower_cavity", WIDTH - 32, DEPTH - 32, LOWER_H - 20), z=20)
    lower_shell = s3d.cut(lower_outer, lower_cav)
    parts.append(lower_shell)

    # Upper shell (z=190..420) hollowed inside
    upper_outer = s3d.at(s3d.material(s3d.box("upper_shell", WIDTH, DEPTH, UPPER_H), *UPPER), z=LOWER_H)
    upper_cav = s3d.at(s3d.box("upper_cavity", WIDTH - 32, DEPTH - 32, UPPER_H - 20), z=LOWER_H + 20)
    upper_shell = s3d.cut(upper_outer, upper_cav)
    parts.append(upper_shell)

    # Chrome wire front gate (y = -300..-316)
    with s3d.facets(8):
        for gx in (-160, -80, 0, 80, 160):
            bar = s3d.at(s3d.material(s3d.cylinder(f"gate_bar_{gx}", 12, 340), *CHROME), x=gx, y=-308, z=40)
            parts.append(bar)
        for gz in (40, 160, 280, 380):
            rail = s3d.at(s3d.material(s3d.cylinder(f"gate_rail_{gz}", 12, 360), *CHROME), x=-180, y=-308, z=gz, ry=90)
            parts.append(rail)

    gate_group = s3d.group("front_gate_group", *parts[4:])
    s3d.joint("door_hinge", gate_group, on=s3d.bbox(upper_shell, "-X-Y-Z"), axis="Z", range=(0, 105))

    return s3d.assembly("roadtrip_plastic_pet_carrier", *parts[:4], gate_group)

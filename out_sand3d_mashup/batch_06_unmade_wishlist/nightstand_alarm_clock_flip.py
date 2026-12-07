"""Retro mechanical flip-digit alarm clock with snooze bar and chrome legs (175x85x95 mm)."""
import sand3d as s3d

CASE = ("plastic", "#E8E2D4")
FACE = ("plastic", "#1E2024")
TILE = ("plastic", "#F4F4F0")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = [
        s3d.at(s3d.chamfer(s3d.material(s3d.box("clock_shell", 172, 82, 82), *CASE), 8), z=10),
        s3d.at(s3d.material(s3d.box("clock_window", 142, 8, 52), *FACE), y=-38, z=25),
        s3d.at(s3d.material(s3d.box("flip_hr", 56, 4, 42), *TILE), x=-34, y=-41, z=30),
        s3d.at(s3d.material(s3d.box("flip_min", 56, 4, 42), *TILE), x=34, y=-41, z=30),
        s3d.at(s3d.material(s3d.box("snooze_bar", 84, 16, 8), *CHROME), z=90),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("leg_l", 14, 12), *CHROME), x=-62, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("leg_r", 14, 12), *CHROME), x=62, z=0))
    return s3d.assembly("nightstand_alarm_clock_flip", *parts)

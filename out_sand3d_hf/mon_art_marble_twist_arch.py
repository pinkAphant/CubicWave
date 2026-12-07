"""Nine-section twisted marble ribbon arch on a dark chamfered plinth."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 3000, 1800, 3600
MARBLE = ("marble", "#EEEAE0")
ROCK = ("rock", "#414548")
CONCRETE = ("concrete", "#777A78")


def build():
    parts = [
        s3d.material(s3d.chamfer(s3d.at(s3d.box("dark_rock_chamfered_plinth", 3000, 1800, 180), z=0), 90), *ROCK),
        s3d.material(s3d.chamfer(s3d.at(s3d.box("concrete_plinth_cap", 2800, 1600, 80), z=180), 45), *CONCRETE),
    ]
    path = [(-1100, 270), (-1080, 1150), (-900, 2150), (-560, 3000), (0, 3600), (560, 3000), (900, 2150), (1080, 1150), (1100, 270)]
    sections = []
    for i, (x, z) in enumerate(path):
        sec = s3d.rect(420, 520, chamfer=35)
        sections.append(s3d.at(sec, x=x, z=z, rz=i * 22.5))
    ribbon = s3d.loft("one_hundred_eighty_degree_twisted_marble_ribbon", *sections)
    parts.append(s3d.material(ribbon, *MARBLE))
    for side in (-1, 1):
        foot = s3d.material(s3d.chamfer(s3d.at(s3d.box(f"marble_ribbon_anchor_foot_{side}", 620, 700, 100), x=side * 1100, z=250), 30), *MARBLE)
        parts.append(foot)
    return s3d.assembly("mon_art_marble_twist_arch", *parts)

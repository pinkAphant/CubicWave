"""Stylized low-poly fortune booth with a glowing crystal ball."""
import sand3d as s3d

WIDTH = 820
DEPTH = 820
HEIGHT = 920
WALNUT = ("walnut", "#52321E")
VELVET = ("velvet", "#481858")
GLASS = ("glass", "#B8E8FF")
BRASS = ("brass", "#D4A83A")


def build():
    parts = []
    with s3d.facets(12):
        for i, (x, y) in enumerate(((-250, -250), (250, -250), (0, 250))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"turned_tripod_leg_{i}", 58, 650), *WALNUT), x=x, y=y, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_brass_ring", 570, 30), *BRASS), z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("round_tabletop", WIDTH, 45), *WALNUT), z=650))
        parts.append(s3d.at(s3d.material(s3d.cylinder("velvet_tablecloth", 790, 25), *VELVET), z=695))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crystal_ball_claw_stand", 150, 45), *BRASS), z=720))
        parts.append(s3d.at(s3d.material(s3d.sphere("glowing_crystal_ball", 220), *GLASS), z=700))
    return s3d.assembly("ev_fortune_booth_crystal_ball_table", *parts)

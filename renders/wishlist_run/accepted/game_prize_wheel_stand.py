"""Tripod steel floor stand supporting a segmented pink and cyan spinning prize wheel."""
import math
import sand3d as s3d

STEEL = ("steel", "#383D43")
PINK = ("painted_metal", "#FF4E8A")
CYAN = ("painted_metal", "#48E8FF")
GOLD = ("painted_metal", "#FFD166")


def build():
    parts = []
    with s3d.facets(8):
        # 3-leg tripod base seated at z=0
        for i in range(3):
            ang = math.radians(i * 120)
            fx = int(round(260 * math.cos(ang)))
            fy = int(round(260 * math.sin(ang)))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_foot_{i}", 44, 24), *STEEL), x=fx, y=fy, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"tripod_leg_{i}", 32, 32, 620), *STEEL), x=fx // 2, y=fy // 2, z=12, rz=i * 120))

        # Central upright post
        parts.append(s3d.at(s3d.material(s3d.cylinder("upright_post", 48, 1240), *STEEL), z=12))

        # Spinning prize wheel (axis along Y, 12 segments)
        with s3d.facets(12):
            parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_rim", 620, 36), *STEEL), y=18, z=1220, rx=90))
        for i in range(12):
            deg = i * 30
            rad = math.radians(deg)
            mat = PINK if i % 2 == 0 else CYAN
            parts.append(s3d.at(s3d.material(s3d.box(f"wheel_wedge_{i}", 260, 44, 120), *mat), x=int(round(160 * math.cos(rad))), y=-22, z=1220 + int(round(160 * math.sin(rad))), ry=-deg))

        # Center hub cap + top pointer finial
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub", 96, 64), *GOLD), y=32, z=1220, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cone("top_pointer", 48, 80, d2=12), *GOLD), z=1560))

    return s3d.assembly("game_prize_wheel_stand", *parts)

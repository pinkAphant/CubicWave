"""Tabletop pink neon flamingo silhouette on a round battery base."""
import sand3d as s3d

BASE = ("plastic", "#F0F2F5")
NEON = ("light", "#FF4CA8")


def build():
    parts = []
    with s3d.facets(20):
        parts.append(s3d.material(s3d.at(s3d.cylinder("round_battery_base", 124, 20), z=0), *BASE))
    with s3d.facets(4):
        parts.append(s3d.material(s3d.wire("flamingo_body_and_neck", [
            (-31, 0, 101), (-43, 0, 119), (-38, 0, 145), (-17, 0, 157),
            (9, 0, 151), (25, 0, 134), (17, 0, 112), (-3, 0, 102),
            (15, 0, 116), (22, 0, 150), (10, 0, 187), (9, 0, 226),
            (25, 0, 254), (19, 0, 280)], 10), *NEON))
        parts.append(s3d.material(s3d.at(s3d.sphere("flamingo_head", 22), x=18, y=0, z=263), *NEON))
        parts.append(s3d.material(s3d.wire("curved_flamingo_beak", [(26, 0, 271), (42, 0, 265), (38, 0, 249)], 10), *NEON))
        parts.append(s3d.material(s3d.wire("standing_flamingo_leg", [(-12, 0, 107), (-10, 0, 65), (-18, 0, 20), (4, 0, 20)], 10), *NEON))
        parts.append(s3d.material(s3d.wire("folded_flamingo_leg", [(9, 0, 108), (23, 0, 77), (4, 0, 73), (-2, 0, 98)], 10), *NEON))
    return s3d.assembly("neon_flamingo_desk", *parts)

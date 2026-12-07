"""Straight-tube glass water pipe on flared foot with honeycomb perc disc (115x115x360 mm)."""
import sand3d as s3d

GLASS = ("glass", "#E6F6FA")
PERC = ("glass", "#42D498")
WATER = ("water", "#A8E6FA")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("tube_foot", 112, 22, 54), *GLASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_tube", 52, 326), *GLASS), z=22))
        parts.append(s3d.at(s3d.material(s3d.cylinder("perc_disc", 48, 8), *PERC), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tube_water", 46, 68), *WATER), z=26))
        parts.append(s3d.at(s3d.material(s3d.torus("tube_lip", 56, 10), *PERC), z=346))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stem_arm", 16, 68), *GLASS), x=24, z=72, ry=45))
        parts.append(s3d.at(s3d.material(s3d.cone("bowl_cup", 16, 26, 30), *PERC), x=58, z=106, ry=45))
    return s3d.assembly("smoke_bong_straight_tube", *parts)

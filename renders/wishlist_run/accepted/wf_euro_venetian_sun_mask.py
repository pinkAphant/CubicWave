"""Gilded sun-ray Venetian masquerade mask with 12 alternating rays."""
import math
import sand3d as s3d

WIDTH = 380
DEPTH = 120
HEIGHT = 420
FACE_W = 220
FACE_H = 260
FACE_Z = 160
FACE_Y = -24
FACE_T = 24
BRASS = ("brass", "#e2b644")


def build():
    parts = []
    with s3d.facets(12):
        face = s3d.at(s3d.material(s3d.cylinder("sculpted_brass_face", FACE_W, FACE_T), *BRASS), y=FACE_Y, z=FACE_Z + FACE_H // 2, rx=90)
        parts.append(face)
        for i in range(12):
            angle = math.radians(90 + i * 30)
            long_ray = i % 2 == 0
            length = 120 if long_ray else 82
            ray_w = 24 if long_ray else 20
            radius = FACE_H // 2 - 12
            cx = round(radius * math.cos(angle))
            cz = FACE_Z + FACE_H // 2 + round(radius * math.sin(angle))
            ray = s3d.at(s3d.material(s3d.box(f"sunburst_ray_{i + 1:02d}", ray_w, FACE_T, length), *BRASS), x=cx, y=FACE_Y, z=cz - length // 2, ry=round(-math.degrees(angle), 2))
            parts.append(ray)
    return s3d.assembly("wf_euro_venetian_sun_mask", *parts)

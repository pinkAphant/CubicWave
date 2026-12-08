"""crypt_bone_ossuary_pillar — 680x680x1840 mm crypt bone ossuary pillar.

`rock` (#585c60) plinth and cap sandwiching a dense column of stacked `plastic`
(#dfd8c8) skulls and femurs (`s3d.facets(8)`).
"""
import sand3d as s3d

ROCK = ("rock", "#585C60")
BONE = ("plastic", "#DFD8C8")

PLINTH_H = 220
CAP_H = 160


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(
            s3d.at(s3d.box("plinth", 680, 680, PLINTH_H), z=0), *ROCK))
        parts.append(s3d.material(
            s3d.at(s3d.box("cap", 680, 680, CAP_H), z=1840 - CAP_H), *ROCK))
        # dense column of stacked skulls and femurs
        for i in range(6):
            z0 = PLINTH_H + i * 245
            parts.append(s3d.material(
                s3d.at(s3d.sphere(f"skull_{i}", 220), z=z0), *BONE))
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"femur_{i}", 90, 240), z=z0 + 220), *BONE))
    return s3d.assembly("crypt_bone_ossuary_pillar", *parts)

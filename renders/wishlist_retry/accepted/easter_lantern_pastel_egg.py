"""Perforated pastel metal egg-cutout candle lantern with rope handle."""
import sand3d as s3d

METAL = ("painted_metal", "#BAE6FD")
WAX = ("snow", "#FFF8F0")
FLAME = ("light", "#FFE45E")
ROPE = ("fabric", "#F5EFE0")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("lantern_base", 160, 12), *METAL), z=0)
        body = s3d.at(s3d.material(s3d.cylinder("lantern_body", 152, 180), *METAL), z=12)
        body = s3d.cut(body, s3d.at(s3d.cylinder("lantern_cavity", 134, 180), z=24))
        for i in range(6):
            body = s3d.cut(
                body,
                s3d.at(s3d.cylinder(f"egg_cutout_{i}", 44, 180), z=102, rx=90, rz=i * 60),
            )
        parts.extend([base, body])

        with s3d.facets(6):
            wax = s3d.at(s3d.material(s3d.cylinder("candle_wax", 76, 96), *WAX), z=24)
            flame = s3d.at(s3d.material(s3d.cone("candle_flame", 24, 42, d2=0), *FLAME), z=120)
            parts.extend([wax, flame])

        with s3d.facets(6):
            handle = s3d.at(s3d.material(s3d.torus("rope_handle", 140, 12), *ROPE), z=192, rx=90)
            parts.append(handle)

    return s3d.assembly("easter_lantern_pastel_egg", *parts)

"""pillow_throw_square_velvet — 440x180x420 mm square velvet throw pillow, diamond-puff with karate-chop top crease."""
import sand3d as s3d

VELVET = ("velvet", "#B85C42")


def build():
    with s3d.facets(6):
        crease_prof = s3d.poly(
            [(-170, -210), (170, -210), (55, 0), (170, 210), (-170, 210), (-55, 0)],
            fillet=12,
        )
        body = s3d.loft(
            "velvet_puff",
            s3d.at(s3d.rect(380, 360, r=60), z=0),
            s3d.at(s3d.rect(410, 400, r=60), z=30),
            s3d.at(s3d.rect(440, 419, r=60), z=70),
            s3d.at(s3d.rect(434, 415, r=60), z=110),
            s3d.at(s3d.rect(400, 402, r=50), z=145),
            s3d.at(crease_prof, z=180),
        )
    body = s3d.material(body, *VELVET)
    return s3d.assembly("pillow_throw_square_velvet", body)

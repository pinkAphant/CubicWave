"""Plush blue velvet giant dreidel floor pillow with brass trim."""
import sand3d as s3d

VELVET = ("velvet", "#1d4ed8")
BRASS = ("brass", "#e5c158")


def build():
    parts = []
    with s3d.facets(8):
        # Tapered bottom point seated at z=0
        bottom_point = s3d.at(
            s3d.material(s3d.cone("dreidel_bottom_point", 120, 110, d2=240), *VELVET),
            z=0,
        )
        # Faceted plush cube body (340 x 340 x 220)
        cube_body = s3d.at(
            s3d.material(s3d.box("dreidel_cube_body", 340, 340, 220), *VELVET),
            z=110,
        )
        # Top handle stem + brass finial reaching z=420
        stem = s3d.at(
            s3d.material(s3d.cylinder("dreidel_handle_stem", 48, 60), *VELVET),
            z=330,
        )
        finial = s3d.at(
            s3d.material(s3d.sphere("dreidel_brass_finial", 30), *BRASS),
            z=390,
        )
        # Brass piped trim along top and bottom edges of cube body
        trim_bot = s3d.at(
            s3d.material(s3d.box("dreidel_brass_trim_bot", 344, 344, 14), *BRASS),
            z=110,
        )
        trim_top = s3d.at(
            s3d.material(s3d.box("dreidel_brass_trim_top", 344, 344, 14), *BRASS),
            z=316,
        )
        parts.extend([bottom_point, cube_body, stem, finial, trim_bot, trim_top])

    return s3d.assembly("xmas_hanukkah_dreidel_pillow", *parts)

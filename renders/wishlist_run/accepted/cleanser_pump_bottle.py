"""Matte sage facial cleanser bottle with lockable pump neck and curved spout."""
import sand3d as s3d

SAGE = ("plastic", "#8AA898")
WHITE = ("plastic", "#F2F4F6")


def build():
    with s3d.facets(20):
        body = s3d.at(
            s3d.material(s3d.cylinder("cleanser_body", 62, 118), *SAGE),
            z=0,
        )
        shoulder = s3d.at(
            s3d.material(s3d.cone("cleanser_shoulder", 62, 18, d2=34), *SAGE),
            z=118,
        )
        neck = s3d.at(
            s3d.material(s3d.cylinder("pump_neck", 34, 16), *WHITE),
            z=136,
        )
        pump_head = s3d.at(
            s3d.material(s3d.cylinder("pump_head", 30, 14), *WHITE),
            z=152,
        )
        spout = s3d.at(
            s3d.material(s3d.box("pump_spout", 22, 14, 10), *WHITE),
            x=20,
            z=158,
        )

    return s3d.assembly("cleanser_pump_bottle", body, shoulder, neck, pump_head, spout)

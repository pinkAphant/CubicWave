"""Bare rubber passenger-car street tire carcass with 3 circumferential tread grooves."""
import sand3d as s3d

RUBBER = ("rubber", "#1F2124")


def build():
    with s3d.facets(16):
        inner_carcass = s3d.at(
            s3d.material(s3d.tube("tire_inner_carcass", 616, 400, 210), *RUBBER),
            y=105, z=320, rx=90,
        )
        rib_1 = s3d.at(
            s3d.material(s3d.tube("tread_rib_1", 640, 580, 46), *RUBBER),
            y=-64, z=320, rx=90,
        )
        rib_2 = s3d.at(
            s3d.material(s3d.tube("tread_rib_2", 640, 580, 46), *RUBBER),
            y=-6, z=320, rx=90,
        )
        rib_3 = s3d.at(
            s3d.material(s3d.tube("tread_rib_3", 640, 580, 46), *RUBBER),
            y=52, z=320, rx=90,
        )
        rib_4 = s3d.at(
            s3d.material(s3d.tube("tread_rib_4", 640, 580, 46), *RUBBER),
            y=110, z=320, rx=90,
        )

    return s3d.assembly("garage_spare_tire_street", inner_carcass, rib_1, rib_2, rib_3, rib_4)

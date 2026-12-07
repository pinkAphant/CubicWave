"""Ribbed blue HDPE 200L plastic desert water/chemical barrel with twin bung caps (585x585x910 mm)."""
import sand3d as s3d

BLUE_HDPE = ("plastic", "#245C96")
WHITE_CAP = ("plastic", "#DCDAD2")


def build():
    parts = []
    with s3d.facets(24):
        parts.append(s3d.material(s3d.cylinder("body", 580, 880), *BLUE_HDPE))
        parts.append(s3d.at(s3d.material(s3d.torus("chime_b", 560, 36), *BLUE_HDPE), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("chime_t", 560, 36), *BLUE_HDPE), z=850))
        parts.append(s3d.at(s3d.material(s3d.torus("rib_1", 586, 26), *BLUE_HDPE), z=290))
        parts.append(s3d.at(s3d.material(s3d.torus("rib_2", 586, 26), *BLUE_HDPE), z=580))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap_1", 66, 28), *WHITE_CAP), x=-145, z=882))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap_2", 66, 28), *WHITE_CAP), x=145, z=882))
    asm = s3d.assembly("oil_drum_blue_plastic_200l", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm

"""Spring garden sundial pedestal with fluted concrete column, brass dial, and moss collar."""
import sand3d as s3d

CONCRETE = ("concrete", "#DCD6CA")
BRASS = ("brass", "#C99A3B")
MOSS = ("moss", "#4E7E36")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.at(s3d.cylinder("moss_collar", 460, 110), z=0), *MOSS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("plinth_cap", 320, 56), z=110), *CONCRETE))
        parts.append(s3d.material(s3d.at(s3d.cylinder("fluted_column", 210, 580), z=166), *CONCRETE))
        parts.append(s3d.material(s3d.at(s3d.cylinder("capital", 290, 48), z=746), *CONCRETE))
    dial = s3d.at(s3d.cylinder("brass_dial_plate", 340, 28), z=794)
    parts.append(s3d.material(dial, *BRASS))
    parts.append(s3d.material(s3d.at(s3d.wedge("gnomon_fin", 18, 120, 98, top=8), y=16, z=822), *BRASS))
    return s3d.assembly("sd_moss_stepping_stones_floral_sundial_pedestal", *parts)

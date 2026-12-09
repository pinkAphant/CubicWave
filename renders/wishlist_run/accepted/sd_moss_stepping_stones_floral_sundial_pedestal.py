"""Spring garden sundial pedestal with fluted concrete column, brass dial, and moss collar."""
import sand3d as s3d

CONCRETE = ("concrete", "#DCD6CA")
BRASS = ("brass", "#C99A3B")
MOSS = ("moss", "#4E7E36")


def build():
    parts = []
    with s3d.facets(10):
        # Stepped concrete base seated at z=0
        base_1 = s3d.at(s3d.material(s3d.cylinder("sundial_base_1", 460, 120), *CONCRETE), z=0)
        base_2 = s3d.at(s3d.material(s3d.cylinder("sundial_base_2", 340, 80), *CONCRETE), z=120)
        # Fluted concrete column
        column = s3d.at(s3d.material(s3d.cylinder("fluted_column", 220, 520), *CONCRETE), z=200)
        # Moss base collar
        moss_collar = s3d.at(s3d.material(s3d.cylinder("moss_collar", 260, 60), *MOSS), z=200)
        # Brass dial plate
        dial = s3d.at(s3d.material(s3d.cylinder("brass_dial_plate", 320, 36), *BRASS), z=720)
        # Angled gnomon fin
        gnomon = s3d.at(s3d.material(s3d.box("gnomon_fin", 24, 140, 164), *BRASS), z=756)
        parts.extend([base_1, base_2, column, moss_collar, dial, gnomon])
    return s3d.assembly("sd_moss_stepping_stones_floral_sundial_pedestal", *parts)

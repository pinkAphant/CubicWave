"""Carved walnut passive acoustic phone-amplifier block with flared oak horn."""
import sand3d as s3d

WALNUT = ("walnut", "#6B4628")
OAK = ("oak", "#9A6E40")
BRASS = ("brass", "#D6A84C")


def build():
    parts = []
    # Carved walnut amplifier block (118 x 108 x 118) with top phone slot
    block = s3d.at(s3d.material(s3d.box("walnut_amp_block", 118, 108, 118), *WALNUT), z=0)
    slot = s3d.at(s3d.box("phone_slot_cut", 24, 96, 24), x=-22, z=96)
    parts.append(s3d.cut(block, slot))

    # Flared oak gramophone-style sound horn on +X side (reaching x=+59 -> total X=118 mm)
    with s3d.facets(12):
        horn_base = s3d.at(s3d.material(s3d.cone("oak_horn_base", 36, 48, d2=64), *OAK), x=59, z=59, ry=90)
        horn_flare = s3d.at(s3d.material(s3d.cone("oak_horn_flare", 64, 42, d2=118), *OAK), x=107, z=59, ry=90)
        parts.extend([horn_base, horn_flare])

    # Brass acoustic collar ring
    with s3d.facets(8):
        collar = s3d.at(s3d.material(s3d.tube("brass_horn_collar", 68, 56, 12), *BRASS), x=101, z=59, ry=90)
        parts.append(collar)

    return s3d.assembly("phone_amp_horn_wood", *parts)

"""Chunky table butter knife lying flat at z=0, 28x210x16 mm."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
BRASS = ("brass", "#D4A647")
STEEL = ("brushed_steel", "#D3D8DE")


def build():
    # oak handle lying along +Y, 24 x 96 x 16 at z=0
    handle = s3d.material(s3d.box("butter_knife_handle", 24, 96, 16), *OAK)
    handle = s3d.at(handle, y=-52, z=0)
    # brass bolster collar overlapping handle end
    bolster = s3d.material(s3d.box("brass_bolster_collar", 26, 14, 16), *BRASS)
    bolster = s3d.at(bolster, y=2, z=0)
    # blunt rounded-tip blade 28 x 102 x 10, stepped up 3 mm for clean trim
    blade = s3d.material(s3d.box("blade", 28, 102, 10), *STEEL)
    blade = s3d.at(blade, y=57, z=3)
    return s3d.assembly("kit_knife_butter", handle, bolster, blade)

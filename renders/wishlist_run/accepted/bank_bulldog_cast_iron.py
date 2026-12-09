"""Vintage cast-iron sitting bulldog mechanical coin bank in painted_metal with brass studded collar and back coin slot."""
import sand3d as s3d

METAL = ("painted_metal", "#383C42")
BRASS = ("brass", "#D6B04A")
DARK = ("steel", "#22252A")


def build():
    parts = []
    # Four stubby paw pads seated flush at z=0
    with s3d.facets(6):
        for sx in (-34, 34):
            for sy in (-46, 46):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"paw_{sx}_{sy}", 34, 26), *METAL), x=sx, y=sy, z=0))

    # Chunky seated bulldog body
    parts.append(s3d.at(s3d.material(s3d.box("dog_body", 96, 136, 86), *METAL), z=22))
    # Broad square bulldog head
    parts.append(s3d.at(s3d.material(s3d.box("dog_head", 92, 76, 74), *METAL), y=-48, z=68))
    # Blunt muzzle & jowl
    parts.append(s3d.at(s3d.material(s3d.box("dog_muzzle", 56, 34, 34), *METAL), y=-88, z=74))
    # Folded triangular ears
    parts.append(s3d.at(s3d.material(s3d.wedge("ear_l", 22, 22, 28), *METAL), x=-32, y=-36, z=118))
    parts.append(s3d.at(s3d.material(s3d.wedge("ear_r", 22, 22, 28), *METAL), x=32, y=-36, z=118))
    # Curled stubby tail
    parts.append(s3d.at(s3d.material(s3d.box("dog_tail", 20, 24, 24), *METAL), y=70, z=68))

    # Brass studded collar band around neck
    parts.append(s3d.at(s3d.material(s3d.box("brass_collar", 96, 22, 18), *BRASS), y=-24, z=72))
    for sx in (-28, 0, 28):
        parts.append(s3d.at(s3d.material(s3d.box(f"collar_stud_{sx}", 12, 12, 12), *BRASS), x=sx, y=-34, z=75))

    # Back coin slot plate
    parts.append(s3d.at(s3d.material(s3d.box("coin_slot_plate", 36, 12, 22), *BRASS), y=68, z=76))
    parts.append(s3d.at(s3d.material(s3d.box("coin_slot_cut", 24, 14, 6), *DARK), y=68, z=84))

    return s3d.assembly("bank_bulldog_cast_iron", *parts)

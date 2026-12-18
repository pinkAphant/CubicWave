"""Stone Sarcophagus with Ajar Lid 1060x2140x880 mm seated at z=0: carved rock tomb box with skewed heavy stone lid revealing a skeleton ribcage and brass ring."""
import sand3d as s3d

ROCK = ("rock", "#787C80")
BONE = ("plastic", "#DFD8C8")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Hollowed tomb box (1060 x 2140 x 620)
    box_outer = s3d.at(s3d.material(s3d.box("sarc_box", 1060, 2140, 620), *ROCK), z=0)
    box_cav = s3d.at(s3d.box("sarc_cav", 920, 2000, 520), z=120)
    box = s3d.cut(box_outer, box_cav)
    parts.append(box)

    # Skeleton ribcage resting inside the open cavity
    with s3d.facets(8):
        spine = s3d.at(s3d.material(s3d.cylinder("skeleton_spine", 48, 1700), *BONE), y=850, z=140, rx=90)
        skull = s3d.at(s3d.material(s3d.sphere("skeleton_skull", 220), *BONE), y=-780, z=140)
        parts.extend([spine, skull])
    for i in range(6):
        rib = s3d.at(s3d.material(s3d.box(f"rib_{i}", 340, 36, 36), *BONE), y=-420 + i * 150, z=140)
        parts.append(rib)

    # Heavy stone lid skewed askew over the open end
    lid = s3d.at(s3d.material(s3d.box("sarc_lid", 1020, 1120, 140), *ROCK), x=20, y=-460, z=620, rz=6)
    lid_crest = s3d.at(s3d.material(s3d.box("lid_crest", 220, 960, 60), *ROCK), x=20, y=-460, z=760, rz=6)
    parts.extend([lid, lid_crest])

    # Brass ring on the lid face
    with s3d.facets(8):
        ring = s3d.at(s3d.material(s3d.torus("brass_ring", 160, 28), *BRASS), x=20, y=-460, z=760)
        parts.append(ring)

    return s3d.assembly("crypt_stone_sarcophagus_ajar", *parts)

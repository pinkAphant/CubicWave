"""Cast-iron miniature blacksmith anvil ashtray seated at z=0 with hollowed horn basin and brass plaque."""
import sand3d as s3d

IRON = ("steel", "#34383E")
BRASS = ("brass", "#C2983E")


def build():
    parts = []
    # Stepped cast-iron anvil base seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("anvil_foot", 96, 60, 14), *IRON), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("anvil_waist", 64, 40, 22), *IRON), z=14))

    # Hollowed anvil face with horn basin (168 x 96 x 74 mm)
    face = s3d.at(s3d.material(s3d.box("anvil_face", 168, 96, 38), *IRON), z=36)
    basin = s3d.at(s3d.box("ash_basin", 108, 56, 24), x=-14, z=54)
    parts.append(s3d.cut(face, basin))

    # Brass maker's plaque on front waist
    parts.append(s3d.at(s3d.material(s3d.box("brass_plaque", 42, 10, 16), *BRASS), y=-22, z=18))

    return s3d.assembly("ashtray_anvil_novelty", *parts)

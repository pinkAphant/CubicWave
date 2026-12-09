"""C12 toxic skin sheet metal door with welded cross-brace and lever handle."""
import sand3d as s3d

IRON = ("steel", "#4a4e52")
TOXIC = ("painted_metal", "#65c728")
DARK = ("steel", "#26282a")
BRASS = ("brass", "#c49a42")

W, T, H = 900, 100, 2000


def build():
    parts = []
    # Iron frame jambs and lintel (900 x 100 x 2000)
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 60, T, H), *IRON), x=-420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 60, T, H), *IRON), x=420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 780, T, 60), *IRON), z=1940))

    # Toxic green corrugated sheet metal door leaf (780 x 60 x 1940)
    leaf = s3d.at(s3d.material(s3d.box("door_leaf", 780, 60, 1940), *TOXIC), z=0)
    parts.append(leaf)

    # Welded iron cross-brace X on front face
    parts.append(s3d.at(s3d.material(s3d.box("brace_a", 860, 20, 44), *IRON), y=-38, z=970, ry=48))
    parts.append(s3d.at(s3d.material(s3d.box("brace_b", 860, 20, 44), *IRON), y=-38, z=970, ry=-48))

    # Heavy lever handle + lock plate
    parts.append(s3d.at(s3d.material(s3d.box("lock_plate", 90, 20, 180), *DARK), x=290, y=-38, z=960))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lever_stem", 34, 60), *BRASS), x=290, y=-46, z=1050, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("lever_bar", 140, 24, 24), *BRASS), x=230, y=-96, z=1050))

    return s3d.assembly("c12_toxic_sheet_metal_door", *parts)

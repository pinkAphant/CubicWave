"""Space-age rocket-launcher high striker tower with sliding puck and beacon."""
import sand3d as s3d

RED = ("painted_metal", "#C83228")
ALU = ("aluminium", "#C8D0D8")
BEACON = ("light", "#FFAA22")
DARK = ("painted_metal", "#22262C")

WIDTH = 1100
DEPTH = 1450
HEIGHT = 4100


def build():
    parts = []
    # Wide stepped base seated at z=0
    base_1 = s3d.at(s3d.material(s3d.box("tower_base_1", WIDTH, DEPTH, 220), *RED), z=0)
    base_2 = s3d.at(s3d.material(s3d.box("tower_base_2", 760, 820, 180), *DARK), z=220)
    parts.extend([base_1, base_2])

    # Central guide mast + 4 stabilizing tail fins (z=400..3400)
    mast = s3d.at(s3d.material(s3d.box("guide_mast", 160, 160, 3000), *DARK), z=400)
    parts.append(mast)

    with s3d.facets(8):
        for idx, (fx, fy, fw, fd) in enumerate([
            (0, -340, 60, 480),
            (0, 340, 60, 480),
            (-340, 0, 480, 60),
            (340, 0, 480, 60),
        ]):
            fin = s3d.at(
                s3d.material(s3d.box(f"tail_fin_{idx}", fw, fd, 1600), *RED),
                x=fx,
                y=fy,
                z=400,
            )
            parts.append(fin)

    # Sliding rocket puck + glowing nosecone beacon on top (z=3400..4100)
    puck = s3d.at(s3d.material(s3d.cylinder("rocket_puck", 420, 260), *ALU), z=3400)
    with s3d.facets(8):
        nosecone = s3d.at(s3d.material(s3d.cone("beacon_nosecone", 420, 440, d2=40), *BEACON), z=3660)
        parts.extend([puck, nosecone])

    return s3d.assembly("ev_high_striker_rocket_launcher_tower", *parts)

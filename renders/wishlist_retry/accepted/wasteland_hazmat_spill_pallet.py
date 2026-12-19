"""Yellow polyethylene 4-drum spill-containment pallet with forklift pockets and removable black grated top deck."""
import sand3d as s3d

YELLOW = ("plastic", "#D4A624")
BLACK = ("plastic", "#24262A")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    # Molded sump tub base (1300 x 1300 x 220) with 4 forklift pocket cutouts
    tub_outer = s3d.at(s3d.material(s3d.box("sump_tub", 1300, 1300, 220), *YELLOW), z=0)
    pocket_l = s3d.at(s3d.box("fork_pocket_l", 180, 1320, 120), x=-340, z=50)
    pocket_r = s3d.at(s3d.box("fork_pocket_r", 180, 1320, 120), x=340, z=50)
    sump_cav = s3d.at(s3d.box("sump_cavity", 1180, 1180, 160), z=60)
    tub = s3d.cut(tub_outer, pocket_l, pocket_r, sump_cav)
    parts.append(tub)

    # Removable black grated top deck at z=220..240
    deck_frame = s3d.at(s3d.material(s3d.box("deck_frame", 1300, 1300, 20), *BLACK), z=220)
    parts.append(deck_frame)

    # 4 drum retaining collars on top deck (z=240..340)
    with s3d.facets(8):
        for dx in (-300, 300):
            for dy in (-300, 300):
                collar = s3d.at(
                    s3d.material(s3d.tube(f"drum_collar_{dx}_{dy}", 260, 220, 100), *BLACK),
                    x=dx,
                    y=dy,
                    z=240,
                )
                parts.append(collar)

    return s3d.assembly("wasteland_hazmat_spill_pallet", *parts)

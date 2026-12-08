"""Yellow polyethylene 4-drum spill-containment pallet with forklift pockets and grated deck."""
import sand3d as s3d

YELLOW = ("plastic", "#D4A624")
BLACK = ("plastic", "#24262A")

W, D, H = 1300, 1300, 340


def build():
    parts = []
    # Molded sump tub base (z=0..220)
    tub = s3d.at(s3d.material(s3d.box("sump_tub", 1300, 1300, 220), *YELLOW), z=0)
    tub_cav = s3d.at(s3d.box("sump_cavity", 1180, 1180, 160), z=60)
    parts.append(s3d.cut(tub, tub_cav))

    # Forklift pockets on front and back (-Y / +Y)
    for side, py in [("front", -630), ("back", 630)]:
        pocket = s3d.at(s3d.material(s3d.box(f"fork_pocket_{side}", 1180, 40, 120), *BLACK), x=0, y=py, z=40)
        parts.append(pocket)

    # Removable black grated top deck (z=220..260)
    deck = s3d.at(s3d.material(s3d.box("grated_deck", 1300, 1300, 40), *BLACK), z=220)
    parts.append(deck)

    # 4 octagonal drum collars rising to z=340
    with s3d.facets(8):
        for i, (cx, cy) in enumerate([(-300, -300), (300, -300), (-300, 300), (300, 300)]):
            collar = s3d.at(s3d.material(s3d.tube(f"drum_collar_{i+1}", 260, 210, 80), *YELLOW), x=cx, y=cy, z=260)
            parts.append(collar)

    return s3d.assembly("wasteland_hazmat_spill_pallet", *parts)

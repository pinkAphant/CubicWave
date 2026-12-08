"""Open folding two-burner propane camp stove with windscreens and enamel coffee pot."""
import sand3d as s3d

GREEN = ("painted_metal", "#1E6B3A")
STEEL = ("steel", "#D0D6DC")
BRASS = ("brass", "#D8A84E")
CERAMIC = ("ceramic", "#2357A8")
BLACK = ("painted_metal", "#22252A")


def build():
    parts = []
    # Suitcase shell base (520 x 320 x 48) at z=0
    base = s3d.at(s3d.material(s3d.box("stove_base_shell", 520, 320, 48), *GREEN), z=0)
    parts.append(base)

    # Twin burner rings + steel grate bars at z=48..110
    with s3d.facets(8):
        for side, bx in [("left", -130), ("right", 130)]:
            ring = s3d.at(s3d.material(s3d.tube(f"burner_ring_{side}", 140, 96, 24), *BLACK), x=bx, z=48)
            parts.append(ring)
            grate = s3d.at(s3d.material(s3d.box(f"grate_bar_{side}", 180, 24, 16), *STEEL), x=bx, y=-90, z=76)
            parts.append(grate)
            grate_b = s3d.at(s3d.material(s3d.box(f"grate_bar_b_{side}", 180, 24, 16), *STEEL), x=bx, y=90, z=76)
            parts.append(grate_b)

    # Twin hinged windscreens folded open at rear (y=+140)
    for side, wx in [("left", -130), ("right", 130)]:
        screen = s3d.at(s3d.material(s3d.box(f"windscreen_{side}", 220, 12, 220), *STEEL), x=wx, y=150, z=48)
        parts.append(screen)

    # Speckled ceramic percolator on right burner
    with s3d.facets(8):
        pot = s3d.at(s3d.material(s3d.cylinder("percolator_pot", 110, 110), *CERAMIC), x=130, z=72)
        lid = s3d.at(s3d.material(s3d.cone("percolator_lid", 116, 36, d2=32), *STEEL), x=130, z=182)
        parts.extend([pot, lid])

    return s3d.assembly("hobby_camp_stove_2burner_fold", *parts)

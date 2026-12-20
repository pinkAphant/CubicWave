"""Open folding two-burner propane camp stove with windscreens and enamel coffee pot."""
import sand3d as s3d

GREEN = ("painted_metal", "#1E6B3A")
STEEL = ("steel", "#D0D6DC")
CERAMIC = ("ceramic", "#2357A8")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Suitcase shell base (520 x 320 x 120)
    base = s3d.at(s3d.material(s3d.box("stove_base_box", 520, 320, 120), *GREEN), z=0)
    parts.append(base)

    # Twin burner rings + steel grate bars on top
    with s3d.facets(8):
        for i, bx in enumerate((-140, 140)):
            ring = s3d.at(s3d.material(s3d.torus(f"burner_ring_{i}", 140, 18), *STEEL), x=bx, z=120)
            parts.append(ring)
    for i, gx in enumerate((-180, -60, 60, 180)):
        bar = s3d.at(s3d.material(s3d.box(f"grate_bar_{i}", 16, 240, 14), *STEEL), x=gx, z=128)
        parts.append(bar)

    # Rear windscreens (z = 120..340)
    for i, wx in enumerate((-252, 252)):
        wscr = s3d.at(s3d.material(s3d.box(f"windscreen_{i}", 16, 280, 220), *STEEL), x=wx, z=120)
        parts.append(wscr)
    back = s3d.at(s3d.material(s3d.box("windscreen_back", 520, 16, 220), *STEEL), y=152, z=120)
    parts.append(back)

    # Speckled ceramic percolator coffee pot on left burner
    with s3d.facets(8):
        pot = s3d.at(s3d.material(s3d.cylinder("percolator_pot", 110, 110), *CERAMIC), x=-140, z=142)
        lid = s3d.at(s3d.material(s3d.cone("percolator_lid", 116, 36, d2=32), *CERAMIC), x=-140, z=252)
        knob = s3d.at(s3d.material(s3d.sphere("percolator_knob", 22), *BRASS), x=-140, z=286)
        parts.extend([pot, lid, knob])

    return s3d.assembly("hobby_camp_stove_2burner_fold", *parts)

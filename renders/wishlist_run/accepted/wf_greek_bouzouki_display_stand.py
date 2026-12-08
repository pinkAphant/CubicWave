"""Pearl-inlaid Greek bouzouki lute on wooden stand seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#4E2F1D")
PEARL = ("ceramic", "#F4F0E6")
BRASS = ("brass", "#D8A84E")
STAND = ("oak", "#7A5230")


def build():
    parts = []
    with s3d.facets(12):
        # Wooden display stand seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("stand_base", 220, 24), *STAND), x=0, y=40, z=0)
        cradle = s3d.at(s3d.material(s3d.cylinder("stand_cradle", 120, 140), *STAND), x=0, y=40, z=24)
        parts.extend([base, cradle])

        # Tear-drop walnut bowl (z=120..420)
        bowl = s3d.at(s3d.material(s3d.sphere("bouzouki_bowl", 320), *WALNUT), x=0, y=40, z=120)
        bowl = s3d.cut(bowl, s3d.at(s3d.box("bowl_flat_cut", 400, 400, 120), x=0, y=40, z=0))
        parts.append(bowl)

        # Soundhole rosette + pearl inlay ring
        rosette = s3d.at(s3d.material(s3d.cylinder("soundhole_rosette", 110, 12), *PEARL), x=0, y=-116, z=270, rx=90)
        parts.append(rosette)

        # Ornate pickguard
        pickguard = s3d.at(s3d.material(s3d.box("ornate_pickguard", 140, 14, 180), *BRASS), x=0, y=-124, z=220)
        parts.append(pickguard)

        # Long fretted neck + headstock (top at z=1080)
        neck = s3d.at(s3d.material(s3d.box("bouzouki_neck", 56, 24, 520), *WALNUT), x=0, y=40, z=420)
        headstock = s3d.at(s3d.material(s3d.box("bouzouki_headstock", 96, 20, 140), *WALNUT), x=0, y=40, z=940)
        parts.extend([neck, headstock])

        # 4 tuning pegs
        for i in range(4):
            peg = s3d.at(s3d.material(s3d.cylinder(f"tuning_peg_{i}", 16, 48), *BRASS), x=-48, y=40, z=960 + i * 30, ry=90)
            parts.append(peg)

    return s3d.assembly("wf_greek_bouzouki_display_stand", *parts)

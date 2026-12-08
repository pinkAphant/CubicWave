"""Steel horseshoe pitching set in a wooden carry tote with 4 shoes and twin stakes."""
import sand3d as s3d

PINE = ("pine", "#b58352")
STEEL_RED = ("steel", "#d42626")
STEEL_BLUE = ("steel", "#2a68c8")
STAKE = ("steel", "#585e66")


def build():
    parts = []
    # Open-top wooden carry tote (420 x 260 x 140)
    tote_outer = s3d.at(s3d.material(s3d.box("tote_outer", 420, 260, 140), *PINE), z=0)
    tote_cut = s3d.at(s3d.box("tote_cut", 380, 220, 120), z=20)
    tote = s3d.cut(tote_outer, tote_cut)
    parts.append(tote)

    # 4 forged horseshoes resting inside the tote
    with s3d.facets(8):
        for i, mat in enumerate((STEEL_RED, STEEL_BLUE, STEEL_RED, STEEL_BLUE)):
            shoe = s3d.wire(
                f"shoe_{i}",
                [(-48, -48, 0), (-48, 24, 0), (-24, 48, 0), (24, 48, 0), (48, 24, 0), (48, -48, 0)],
                14,
            )
            shoe = s3d.material(shoe, *mat)
            sx = -120 + i * 80
            parts.append(s3d.at(shoe, x=sx, y=-20, z=20))

    # Twin target stakes standing upright at the back of the tote
    with s3d.facets(8):
        for i, sx in enumerate((-140, 140)):
            stake = s3d.material(s3d.cylinder(f"target_stake_{i}", 24, 340), *STAKE)
            parts.append(s3d.at(stake, x=sx, y=80, z=20))

    return s3d.assembly("hobby_horseshoe_pit_stake_set", *parts)

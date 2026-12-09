"""Vintage ceramic hen-on-nest egg dish with removable hen lid."""
import sand3d as s3d

CERAMIC = ("ceramic", "#D8C29C")
HEN_WHITE = ("ceramic", "#F6F2EC")
COMB_RED = ("plastic", "#D82824")


def build():
    parts = []
    with s3d.facets(10):
        # Woven-look ceramic basket bowl at z=0..110
        bowl_outer = s3d.at(
            s3d.material(s3d.cone("nest_bowl_outer", 180, 110, d2=260), *CERAMIC),
            z=0,
        )
        bowl_cut = s3d.at(
            s3d.cone("nest_bowl_cut", 140, 96, d2=220),
            z=16,
        )
        nest_bowl = s3d.cut(bowl_outer, bowl_cut)
        parts.append(nest_bowl)

        # Removable sitting hen lid at z=110..220
        hen_body = s3d.at(
            s3d.material(s3d.sphere("hen_body", 150), *HEN_WHITE),
            z=110,
        )
        hen_head = s3d.at(
            s3d.material(s3d.sphere("hen_head", 76), *HEN_WHITE),
            x=48,
            z=160,
        )
        hen_comb = s3d.at(
            s3d.material(s3d.box("hen_comb", 24, 24, 26), *COMB_RED),
            x=56,
            z=214,
        )
        hen_beak = s3d.at(
            s3d.material(s3d.cone("hen_beak", 20, 24, d2=4), *COMB_RED),
            x=82,
            z=190,
            ry=90,
        )
        hen_lid = s3d.group("hen_lid_group", hen_body, hen_head, hen_comb, hen_beak)
        s3d.joint(
            "hen_lid_lift",
            hen_lid,
            on=s3d.bbox(nest_bowl, "+Z"),
            kind="prismatic",
            axis="Z",
            range=(0, 120),
        )
        parts.append(hen_lid)

    return s3d.assembly("sd_chick_nest_decor_ceramic_hen_nest_box", *parts)

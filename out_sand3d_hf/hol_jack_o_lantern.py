"""Hollow carved jack-o-lantern with a lifting stem cap, 280 x 280 x 260 mm."""
import sand3d as s3d

ORANGE = ("painted_metal", "#E8752A")
BARK = ("bark", "#5C4126")
AMBER = ("light", "#FFA726")


def build():
    with s3d.facets(12):
        outer = s3d.loft(
            "twelve_rib_gourd",
            s3d.at(s3d.circle(112), z=0),
            s3d.at(s3d.circle(252), z=20),
            s3d.at(s3d.circle(280), z=92),
            s3d.at(s3d.circle(264), z=162),
            s3d.at(s3d.circle(196), z=211),
            s3d.at(s3d.circle(98), z=226),
        )
        inner = s3d.loft(
            "hollow_interior_cutter",
            s3d.at(s3d.circle(82), z=18),
            s3d.at(s3d.circle(216), z=38),
            s3d.at(s3d.circle(238), z=102),
            s3d.at(s3d.circle(214), z=167),
            s3d.at(s3d.circle(148), z=211),
            s3d.at(s3d.circle(74), z=245),
        )
        pumpkin = s3d.cut(outer, inner)
        cutters = []
        for side in (-1, 1):
            eye_profile = s3d.poly([(-29, 0), (29, 0), (0, 48)])
            cutters.append(s3d.at(s3d.extrude(f"triangular_eye_cutter_{side}", eye_profile, 100),
                                  x=side * 53, y=-170, z=137, rx=90))
        cutters.append(s3d.at(s3d.extrude("triangular_nose_cutter", s3d.poly([(-19, 0), (19, 0), (0, 34)]), 100),
                              y=-170, z=105, rx=90))
        grin = [(-91, 24), (-65, 24), (-65, 8), (-39, 8), (-39, 24), (-13, 24),
                (-13, 8), (13, 8), (13, 24), (39, 24), (39, 8), (65, 8),
                (65, 24), (91, 24), (76, -20), (52, -20), (52, -4), (26, -4),
                (26, -20), (0, -20), (0, -4), (-26, -4), (-26, -20), (-52, -20),
                (-52, -4), (-76, -4)]
        cutters.append(s3d.at(s3d.extrude("toothy_zigzag_grin_cutter", s3d.poly(grin), 100),
                              y=-170, z=66, rx=90))
        pumpkin = s3d.material(s3d.cut(pumpkin, *cutters), *ORANGE)
        candle = s3d.at(s3d.material(s3d.cylinder("amber_candle_core", 62, 78), *AMBER), z=18)
        flame = s3d.at(s3d.material(s3d.cone("candle_flame", 28, 42, d2=4), *AMBER), z=96)
        cap = s3d.loft(
            "separate_carved_cap",
            s3d.at(s3d.circle(102), z=218),
            s3d.at(s3d.circle(88), z=229),
            s3d.at(s3d.circle(42), z=235),
        )
        stalk = s3d.loft(
            "gnarly_bark_stalk",
            s3d.at(s3d.polygon(6, 34), z=231),
            s3d.at(s3d.polygon(6, 28), x=5, z=244),
            s3d.at(s3d.polygon(6, 20), x=11, y=3, z=260),
        )
        lid = s3d.group("stem_cap_lift_group", s3d.material(cap, *ORANGE), s3d.material(stalk, *BARK))
        s3d.joint("lid_lift", lid, on=s3d.bbox(pumpkin, "+Z"), kind="prismatic", axis="Z", range=(0, 90))
    return s3d.assembly("hol_jack_o_lantern", pumpkin, candle, flame, lid)

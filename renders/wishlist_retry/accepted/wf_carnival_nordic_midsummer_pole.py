"""Swedish midsommar flower-wrapped maypole with two suspended floral hoops and ribbons."""
import sand3d as s3d

LEAF = ("leaf", "#2F6E38")
LEAF_DARK = ("leaf", "#215228")
BIRCH = ("birch", "#E2C99E")
CRIMSON = ("fabric", "#C9243B")
GOLD = ("fabric", "#F2C14E")
BLUE = ("fabric", "#3A86C8")


def build():
    parts = []
    with s3d.facets(12):
        # Stone/moss base plinth seated at z=0
        plinth = s3d.at(s3d.material(s3d.cylinder("moss_plinth", 680, 120), *LEAF_DARK), z=0)
        parts.append(plinth)

        # Main leafy-wrapped maypole (z=120..2950)
        pole = s3d.at(s3d.material(s3d.cylinder("maypole_trunk", 110, 2760), *LEAF), z=120)
        parts.append(pole)

        # Crossbar arms at z=2150
        crossbar = s3d.at(s3d.material(s3d.box("maypole_crossbar", 620, 48, 48), *LEAF), z=2150)
        parts.append(crossbar)

        # Two suspended floral hoops (torus rings)
        for side, hx in [("left", -280), ("right", 280)]:
            hoop = s3d.at(
                s3d.material(s3d.torus(f"floral_hoop_{side}", 180, 24), *LEAF_DARK),
                x=hx, z=1780, rx=90,
            )
            parts.append(hoop)
            # Hanging ribbon from crossbar to hoop
            ribbon = s3d.at(
                s3d.material(s3d.box(f"ribbon_{side}", 18, 18, 320), *(CRIMSON if side == "left" else BLUE)),
                x=hx, z=1860,
            )
            parts.append(ribbon)

        # Crown flower cluster at top
        crown = s3d.at(s3d.material(s3d.sphere("crown_flower", 140), *GOLD), z=2810)
        parts.append(crown)

    return s3d.assembly("wf_carnival_nordic_midsummer_pole", *parts)

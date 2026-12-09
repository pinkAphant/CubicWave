"""Dragon-fin ceremonial lantern with brass dorsal fins and crimson tassel."""
import sand3d as s3d

FABRIC = ("fabric", "#C91D1D")
BRASS = ("brass", "#D6A84A")
CRIMSON = ("fabric", "#8C1414")

WIDTH = 480
DEPTH = 340
HEIGHT = 640


def build():
    parts = []
    with s3d.facets(12):
        # Elliptical drum body (z=120..480)
        drum = s3d.at(
            s3d.material(s3d.cylinder("lantern_drum", 340, 360), *FABRIC),
            x=0,
            y=0,
            z=120,
        )
        parts.append(drum)

        # Brass top and bottom rims
        top_rim = s3d.at(
            s3d.material(s3d.cylinder("top_rim", 356, 24), *BRASS),
            x=0,
            y=0,
            z=476,
        )
        bot_rim = s3d.at(
            s3d.material(s3d.cylinder("bottom_rim", 356, 24), *BRASS),
            x=0,
            y=0,
            z=100,
        )
        parts.extend([top_rim, bot_rim])

        # Brass finial crown reaching z=640
        finial_base = s3d.at(
            s3d.material(s3d.cylinder("finial_base", 120, 40), *BRASS),
            x=0,
            y=0,
            z=496,
        )
        finial_spire = s3d.at(
            s3d.material(s3d.cone("finial_spire", 80, 104, d2=16), *BRASS),
            x=0,
            y=0,
            z=536,
        )
        parts.extend([finial_base, finial_spire])

    # Sculpted brass dorsal fin crest on top (+Y)
    dorsal_fin = s3d.at(
        s3d.material(s3d.wedge("dorsal_fin_crest", 24, 120, 100, top=8), *BRASS),
        x=0,
        y=120,
        z=490,
    )
    parts.append(dorsal_fin)

    # Side cloud scrolls on -X and +X (spanning x=-240..+240 = 480 mm)
    for side, sx in [("left", -1), ("right", 1)]:
        scroll = s3d.at(
            s3d.material(s3d.box(f"cloud_scroll_{side}", 40, 140, 140), *BRASS),
            x=sx * 200,
            y=0,
            z=230,
        )
        parts.append(scroll)

    # Lower crimson tassel reaching z=0
    with s3d.facets(8):
        tassel_cord = s3d.at(
            s3d.material(s3d.cylinder("tassel_cord", 20, 60), *BRASS),
            x=0,
            y=0,
            z=44,
        )
        tassel_body = s3d.at(
            s3d.material(s3d.cone("tassel_skirt", 64, 80, d2=24), *CRIMSON),
            x=0,
            y=0,
            z=0,
        )
        parts.extend([tassel_cord, tassel_body])

    return s3d.assembly("wf_lny_lantern_dragon_fin", *parts)

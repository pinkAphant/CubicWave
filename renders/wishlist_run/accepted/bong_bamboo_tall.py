"""Segmented natural pine bamboo water pipe seated at z=0 with carved node rings, wrapped bark twine bands, and a brass downstem."""
import sand3d as s3d

PINE = ("pine", "#A8844C")
BARK = ("bark", "#6E5034")
BRASS = ("brass", "#C49C42")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "body",
    "mass_kg": {"body": 0.45},
    "root_extras": {"propRole": "bong", "socketType": "light", "lightColor": "#FFAA33"},
}


def build():
    with s3d.facets(12):
        # Lower bamboo chamber (z=0..220)
        lower = s3d.at(
            s3d.material(s3d.cylinder("body", 110, 220), *PINE),
            z=0,
        )
        # Upper bamboo chamber (z=220..420)
        upper = s3d.at(
            s3d.material(s3d.cylinder("upper_chamber", 104, 200), *PINE),
            z=220,
        )
        # Flared bamboo mouthpiece (z=420..440)
        mouth = s3d.at(
            s3d.material(s3d.cone("mouthpiece", 104, 20, d2=110), *PINE),
            z=420,
        )
        # Carved node rings (>=10 mm thick)
        node_low = s3d.at(
            s3d.material(s3d.cylinder("node_ring_low", 110, 12), *BARK),
            z=100,
        )
        node_high = s3d.at(
            s3d.material(s3d.cylinder("node_ring_high", 104, 12), *BARK),
            z=310,
        )
        # Wrapped bark twine bands
        twine_low = s3d.at(
            s3d.material(s3d.cylinder("twine_band_low", 110, 10), *BARK),
            z=180,
        )
        twine_high = s3d.at(
            s3d.material(s3d.cylinder("twine_band_high", 104, 10), *BARK),
            z=380,
        )
        # Brass downstem
        stem = s3d.at(
            s3d.material(s3d.cylinder("brass_downstem", 14, 120), *BRASS),
            x=28,
            z=10,
        )

    return s3d.assembly(
        "bong_bamboo_tall",
        lower,
        upper,
        mouth,
        node_low,
        node_high,
        twine_low,
        twine_high,
        stem,
    )

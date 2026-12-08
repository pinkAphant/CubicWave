"""Stylized low-poly film-reel cinema award statuette on walnut base."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
BRASS = ("brass", "#D4A83A")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Stepped walnut base seated at z=0
    base_1 = s3d.at(s3d.material(s3d.box("walnut_base_lower", 320, 260, 48), *WALNUT), z=0)
    base_2 = s3d.at(s3d.material(s3d.box("walnut_base_upper", 240, 200, 44), *WALNUT), z=48)
    parts.extend([base_1, base_2])

    with s3d.facets(12):
        # Twin spoked 35 mm cinema reels
        for side, rx in [("left", -76), ("right", 76)]:
            reel = s3d.at(
                s3d.material(s3d.cylinder(f"cinema_reel_{side}", 140, 36), *BRASS),
                x=rx,
                y=18,
                z=310,
                rx=90,
            )
            hub = s3d.at(
                s3d.material(s3d.cylinder(f"reel_hub_{side}", 44, 48), *STEEL),
                x=rx,
                y=24,
                z=310,
                rx=90,
            )
            parts.extend([reel, hub])

        # Central brass star crest & connecting stem
        stem = s3d.at(s3d.material(s3d.cylinder("crest_stem", 36, 120), *BRASS), z=92)
        star = s3d.at(s3d.material(s3d.extrude("star_crest", s3d.polygon(5, 110), 24), *BRASS), y=12, z=212, rx=90)
        parts.extend([stem, star])

    return s3d.assembly("ev_award_statuette_film_reel_cinema_award", *parts)

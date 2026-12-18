"""Weighted brass counter stand seated at z=0 holding a 300mm twisted-stem chrome bar spoon with teardrop end."""
import sand3d as s3d

BRASS = ("brass", "#C49C42")
CHROME = ("chrome", "#C4CCD4")


def build():
    parts = []
    with s3d.facets(8):
        # Weighted brass counter stand seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("spoon_stand_base", 88, 16), *BRASS), z=0)
        cup = s3d.at(s3d.material(s3d.cylinder("spoon_stand_cup", 42, 48), *BRASS), z=16)
        parts.extend([base, cup])

        # 300 mm twisted-stem chrome bar spoon with teardrop end
        with s3d.facets(6):
            stem = s3d.at(s3d.material(s3d.cylinder("spoon_stem", 10, 260), *CHROME), z=24)
            spoon_bowl = s3d.at(s3d.material(s3d.sphere("spoon_bowl", 24), *CHROME), z=284)
            parts.extend([stem, spoon_bowl])

    return s3d.assembly("bar_spoon_stand_spiral", *parts)

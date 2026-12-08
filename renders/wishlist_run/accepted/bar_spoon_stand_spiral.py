"""Weighted brass counter stand seated at z=0 holding a 300mm twisted-stem chrome bar spoon with teardrop end."""
import sand3d as s3d

BRASS = ("brass", "#C49C42")
CHROME = ("chrome", "#C4CCD4")


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("weighted_brass_base", 88, 18), *BRASS), z=0)
        parts.append(base)
        # Twisted-stem bar spoon (300 mm tall)
        stem = s3d.at(s3d.material(s3d.cylinder("twisted_chrome_stem", 10, 260), *CHROME), z=18)
        parts.append(stem)
        bowl = s3d.at(s3d.material(s3d.sphere("teardrop_spoon_bowl", 24), *CHROME), z=286)
        parts.append(bowl)
    return s3d.assembly("bar_spoon_stand_spiral", *parts)

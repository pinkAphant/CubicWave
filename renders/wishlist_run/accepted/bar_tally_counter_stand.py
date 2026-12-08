"""Mechanical `chrome` (#c4ccd4) 4-digit clicker tally counter mounted on a weighted `steel` (#383d43) desk base."""
import sand3d as s3d

STEEL = ("steel", "#383D43")
CHROME = ("chrome", "#C4CCD4")
DARK = ("plastic", "#1E2228")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("weighted_base", 78, 14), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_stem", 16, 34), *CHROME), z=14))
    parts.append(s3d.at(s3d.material(s3d.box("counter_body", 56, 44, 24), *CHROME), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("digit_window", 42, 10, 12), *DARK), y=-20, z=54))
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("clicker_button", 14, 10), *DARK), x=18, z=72))
    return s3d.assembly("bar_tally_counter_stand", *parts)

"""Polished brass single-faucet draft beer tower seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#c9a24b")
CHROME = ("chrome", "#c4ccd4")
WALNUT = ("walnut", "#6a482e")


def build():
    parts = []
    with s3d.facets(12):
        flange = s3d.at(s3d.material(s3d.cylinder("tap_flange", 118, 16), *BRASS), z=0)
        tower = s3d.at(s3d.material(s3d.cylinder("tap_tower", 64, 344), *BRASS), z=16)
        parts.extend([flange, tower])

    # Chrome spout projecting forward (-Y)
    spout = s3d.at(s3d.material(s3d.box("chrome_spout", 28, 104, 28), *CHROME), y=-56, z=110)
    parts.append(spout)

    # Turned walnut tap handle
    with s3d.facets(8):
        handle = s3d.at(s3d.material(s3d.cylinder("walnut_handle", 34, 110), *WALNUT), y=-42, z=250)
        parts.append(handle)

    return s3d.assembly("bar_tap_tower_single", *parts)

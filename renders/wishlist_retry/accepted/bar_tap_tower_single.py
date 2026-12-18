"""Polished brass single-faucet draft beer tower with chrome spout and walnut tap handle."""
import sand3d as s3d

BRASS = ("brass", "#c9a24b")
CHROME = ("chrome", "#c4ccd4")
WALNUT = ("walnut", "#6a482e")


def build():
    parts = []
    with s3d.facets(12):
        flange = s3d.at(s3d.material(s3d.cylinder("tap_base_flange", 118, 16), *BRASS), z=0)
        parts.append(flange)
        tower = s3d.at(s3d.material(s3d.cylinder("tap_tower_body", 76, 280), *BRASS), z=16)
        parts.append(tower)
        spout = s3d.at(s3d.material(s3d.cylinder("chrome_spout", 26, 110), *CHROME), y=-32, z=120, rx=90)
        parts.append(spout)
        handle = s3d.at(s3d.material(s3d.cylinder("walnut_tap_handle", 36, 110), *WALNUT), y=-32, z=250)
        parts.append(handle)
    return s3d.assembly("bar_tap_tower_single", *parts)

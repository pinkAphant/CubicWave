"""Backlit glass acrylic draft tap handle seated on chrome collar with glowing laser-etched core."""
import sand3d as s3d

CHROME = ("chrome", "#C0C8D0")
GLASS = ("glass", "#D8EEF4")
NEON = ("light", "#48E8FF")


def build():
    with s3d.facets(8):
        collar = s3d.at(s3d.material(s3d.cylinder("chrome_collar", 44, 24), *CHROME), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("chrome_stem", 16, 110), *CHROME), z=24)
        handle = s3d.at(s3d.material(s3d.cylinder("glass_handle", 52, 126), *GLASS), z=134)
        core = s3d.at(s3d.material(s3d.cylinder("neon_core", 24, 126), *NEON), z=134)

    return s3d.assembly("bar_tap_handle_neon", collar, stem, handle, core)

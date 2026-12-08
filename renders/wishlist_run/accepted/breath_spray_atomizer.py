"""Pocket breath-freshener mist spray pen with chrome clip and micro-nozzle."""
import sand3d as s3d

GREEN = ("glossy_plastic", "#2A8C6A")
CHROME = ("chrome", "#DCE2E8")


def build():
    with s3d.facets(12):
        body = s3d.at(s3d.material(s3d.cylinder("spray_pen_body", 18, 72), *GREEN), z=0)
        nozzle = s3d.at(s3d.material(s3d.cone("micro_nozzle_head", 14, 22, d2=8), *CHROME), z=72)
    clip = s3d.at(s3d.material(s3d.box("chrome_pocket_clip", 4, 6, 42), *CHROME), x=9, z=28)
    return s3d.assembly("breath_spray_atomizer", body, nozzle, clip)

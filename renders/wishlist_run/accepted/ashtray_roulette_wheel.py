"""Casino walnut roulette-wheel novelty ashtray with brass spinner turret."""
import sand3d as s3d

WALNUT = ("walnut", "#6E4A30")
BRASS = ("brass", "#C49C42")
RED = ("painted_metal", "#B83228")


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("walnut_wheel_base", 148, 22), *WALNUT), z=0)
        rim = s3d.at(s3d.material(s3d.tube("painted_metal_pocket_ring", 148, 124, 22), *RED), z=22)
        hub = s3d.at(s3d.material(s3d.cylinder("brass_spinner_turret", 44, 18), *BRASS), z=22)
        spindle = s3d.at(s3d.material(s3d.cone("brass_turret_spindle", 24, 12, d2=10), *BRASS), z=40)

    return s3d.assembly("ashtray_roulette_wheel", base, rim, hub, spindle)

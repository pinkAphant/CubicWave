"""C12 3000x6000x1950 mm flat-to-down kinked round skate rail over concrete bank seated at z=0: 200 mm slab rising to an upper platform via a wide concrete bank, crowned down x=0 by a 60 mm bright red round steel rail running flat for 1800 mm then kinking cleanly down the bank on four vertical stanchions."""
import sand3d as s3d

W, D = 3000, 6000
BASE_H = 200
PLATFORM_TOP = 1400
RAIL_Z = 1920      # flat rail centerline (tube top at envelope 1950)
RAIL_END_Z = 680   # down-rail centerline at the bank foot (tube bottom 650)
KINK_Y = 1200
CONC = ("concrete", "#d6d2c6")
RED = ("painted_metal", "#d9362b")


def _surface_z(y):
    if y >= -400:
        return PLATFORM_TOP
    return BASE_H + (PLATFORM_TOP - BASE_H) * (y + 3000) / 2600


def _rail_z(y):
    if y >= KINK_Y:
        return RAIL_Z
    return RAIL_Z - (RAIL_Z - RAIL_END_Z) * (KINK_Y - y) / (KINK_Y + 2970)


def build():
    slab = s3d.material(s3d.box("rail_base_slab", W, D, BASE_H), *CONC)
    bank = s3d.material(s3d.wedge("rail_bank", W, 2600, PLATFORM_TOP - BASE_H), *CONC)
    bank = s3d.at(bank, y=-1700, z=BASE_H)
    platform = s3d.material(s3d.box("rail_platform", W, 3400, PLATFORM_TOP - BASE_H), *CONC)
    platform = s3d.at(platform, y=1300, z=BASE_H)
    parts = [slab, bank, platform]
    with s3d.facets(10):
        rail = s3d.material(s3d.wire("kinked_rail", [
            (0, 2970, RAIL_Z),
            (0, KINK_Y, RAIL_Z),
            (0, -2970, RAIL_END_Z),
        ], 60), *RED)
        parts.append(rail)
        for i, sy in enumerate((2600, 1500, -1200, -2400)):
            z0 = int(_surface_z(sy))
            z1 = int(_rail_z(sy)) - 30
            post = s3d.material(
                s3d.at(s3d.cylinder("rail_stanchion_%d" % i, 40, z1 - z0), y=sy, z=z0),
                *RED)
            parts.append(post)
    return s3d.assembly("c12_skate_rail_flat_down_3x6", *parts)

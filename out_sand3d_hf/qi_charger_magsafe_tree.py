import sand3d as s3d

WIDTH = 110
DEPTH = 110
HEIGHT = 152
STEEL = ("steel", "#383C44")
CHROME = ("chrome", "#D6DCE2")
FABRIC = ("fabric", "#3E424A")


def build():
    parts = []
    with s3d.facets(20):
        base = s3d.at(s3d.material(
            s3d.cylinder("weighted_round_steel_base", 110, 10), *STEEL), z=0)
    parts.append(base)
    with s3d.facets(8):
        stem = s3d.material(s3d.wire("curved_chrome_main_stem", [
            (0, 15, 10), (0, 24, 67), (0, 5, 124)], 12), *CHROME)
        watch_arm = s3d.material(s3d.wire("side_chrome_watch_puck_arm", [
            (0, 20, 62), (31, 20, 68), (39, 12, 77)], 10), *CHROME)
    parts.extend([stem, watch_arm])
    with s3d.facets(12):
        phone = s3d.at(s3d.material(
            s3d.cylinder("tilted_magnetic_phone_puck", 58, 10), *STEEL), y=1, z=122, rx=65)
        watch = s3d.at(s3d.material(
            s3d.cylinder("side_watch_charging_puck", 32, 10), *STEEL), x=39, y=10, z=77, rx=65)
    parts.extend([phone, watch])
    earbuds = s3d.at(s3d.material(
        s3d.box("recessed_earbuds_charging_pad", 54, 40, 10), *FABRIC), y=-25, z=10)
    parts.append(earbuds)
    return s3d.assembly("qi_charger_magsafe_tree", *parts)

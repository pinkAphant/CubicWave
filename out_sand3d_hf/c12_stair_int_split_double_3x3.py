"""American split-level entry landing with opposed oak half-flights."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 3000, 3000, 3000
FLIGHT_W, GOING, RISE, COUNT = 1150, 200, 150, 10
OAK = ("oak", "#be8f58")
CERAMIC = ("ceramic", "#efece4")
WALNUT = ("walnut", "#5e3c24")


def _profile(name, yz, thickness):
    return s3d.extrude(name, s3d.poly([(-z, y) for y, z in yz]), thickness)


def build():
    parts = []
    parts.append(s3d.material(s3d.at(
        s3d.box("entry_landing_deck", WIDTH, 1000, 100), y=-1000, z=1400), *OAK))
    parts.append(s3d.material(s3d.at(
        s3d.box("landing_front_apron", WIDTH, 80, 180), y=-1460, z=1220), *CERAMIC))

    for k in range(COUNT):
        y = -500 + GOING * k + GOING // 2
        up_top = 1500 + RISE * (k + 1)
        down_top = 1500 - RISE * (k + 1)
        parts.append(s3d.material(s3d.at(
            s3d.box(f"main_floor_oak_step_{k + 1:02d}", FLIGHT_W, GOING, 60),
            x=-825, y=y, z=up_top - 60), *OAK))
        parts.append(s3d.material(s3d.at(
            s3d.box(f"basement_oak_step_{k + 1:02d}", FLIGHT_W, GOING, 60),
            x=825, y=y, z=max(0, down_top - 60)), *OAK))

    up_stringer = [(-500, 1400), (1500, 2900), (1500, 3000), (-500, 1500)]
    down_stringer = [(-500, 1400), (1500, 0), (1500, 100), (-500, 1500)]
    for tag, x, profile in (
        ("main", -1396, up_stringer), ("basement", 254, down_stringer),
        ("basement_outer", 1396, down_stringer),
    ):
        parts.append(s3d.material(s3d.at(
            _profile(f"{tag}_closed_stringer", profile, 50), ry=90, x=x), *CERAMIC))

    divider_profile = [(-500, 1400), (1500, 1400), (1500, 2940), (-500, 1440)]
    parts.append(s3d.material(s3d.at(
        _profile("shared_ceramic_divider_wall", divider_profile, 180), ry=90, x=-90), *CERAMIC))
    cap_profile = [(-500, 1440), (1500, 2940), (1500, 3000), (-500, 1500)]
    parts.append(s3d.material(s3d.at(
        _profile("continuous_walnut_divider_cap", cap_profile, 200), ry=90, x=-100), *WALNUT))

    for tag, x, z0 in (("main", -1380, 1500), ("basement", 1440, 0)):
        rail_top = 2960 if tag == "main" else z0 + 2450
        parts.append(s3d.material(s3d.wire(f"{tag}_outer_handrail", [
            (x, -450, z0 + 950), (x, 1450, rail_top),
        ], 60), *WALNUT))
        for j, y in enumerate((-400, 200, 800, 1400)):
            base = z0 + round((y + 500) * 1500 / 2000)
            top = rail_top - round((1450 - y) * (rail_top - z0 - 950) / 1900)
            if top - base >= 40:
                parts.append(s3d.material(s3d.at(
                    s3d.box(f"{tag}_rail_baluster_{j}", 40, 40, top - base),
                    x=x, y=y, z=base), *WALNUT))

    return s3d.assembly("c12_stair_int_split_double_3x3", *parts)

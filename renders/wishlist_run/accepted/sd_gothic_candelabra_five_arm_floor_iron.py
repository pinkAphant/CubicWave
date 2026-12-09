"""Five-arm wrought-iron floor candelabra with tripod feet, S-scroll arms, and five candles."""
import sand3d as s3d

IRON = ("steel", "#22252A")
CERAMIC = ("ceramic", "#EAE4D3")
FLAME = ("light", "#FF9A2E")


def build():
    parts = []
    with s3d.facets(8):
        # Three scrolled tripod feet at z=0..36
        for i in range(3):
            foot = s3d.at(s3d.material(s3d.box(f"tripod_foot_{i}", 42, 220, 36), *IRON), y=-110, z=0, rz=i * 120)
            parts.append(foot)

        # Fluted central stem (z=36..1180)
        stem = s3d.at(s3d.material(s3d.cylinder("candelabra_stem", 48, 1144), *IRON), z=36)
        parts.append(stem)

        # Central drip cup + ceramic candle + flame tip (z=1180..1380)
        cup_c = s3d.at(s3d.material(s3d.cylinder("center_drip_cup", 110, 24), *IRON), z=1180)
        candle_c = s3d.at(s3d.material(s3d.cylinder("center_candle", 36, 120), *CERAMIC), z=1204)
        flame_c = s3d.at(s3d.material(s3d.cone("center_flame", 24, 56, d2=4), *FLAME), z=1324)
        parts.extend([cup_c, candle_c, flame_c])

        # Four curved S-scroll arms + outer drip cups + candles + flames (spanning 460 mm wide)
        for i, (sx, sy, rx, ry) in enumerate([
            (1, 0, 0, 28),
            (-1, 0, 0, -28),
            (0, 1, -28, 0),
            (0, -1, 28, 0),
        ]):
            arm = s3d.at(s3d.material(s3d.box(f"s_scroll_arm_{i}", 220, 24, 24), *IRON), x=sx * 110, y=sy * 110, z=1020, rx=rx, ry=ry)
            cup = s3d.at(s3d.material(s3d.cylinder(f"outer_drip_cup_{i}", 96, 22), *IRON), x=sx * 182, y=sy * 182, z=1080)
            candle = s3d.at(s3d.material(s3d.cylinder(f"outer_candle_{i}", 34, 110), *CERAMIC), x=sx * 182, y=sy * 182, z=1102)
            flame = s3d.at(s3d.material(s3d.cone(f"outer_flame_{i}", 22, 52, d2=4), *FLAME), x=sx * 182, y=sy * 182, z=1212)
            parts.extend([arm, cup, candle, flame])

    return s3d.assembly("sd_gothic_candelabra_five_arm_floor_iron", *parts)

"""Heavy pneumatic tire mounting and demounting shop machine seated at z=0 (980x1060x1820 mm)."""
import sand3d as s3d

RED = ("painted_metal", "#C42B24")
STEEL = ("brushed_steel", "#B8C0C8")
BLACK = ("painted_metal", "#14161A")


def build():
    parts = []
    base = s3d.at(s3d.material(s3d.box("changer_base", 980, 980, 700), *RED), y=10, z=0)
    parts.append(base)
    # 3 front foot pedals (wedges butt the base front face at y=-480)
    for i, px in enumerate((-250, 0, 250)):
        ped = s3d.material(s3d.wedge("foot_pedal_%d" % i, 120, 80, 60, top=0), *STEEL)
        ped = s3d.at(ped, x=px, y=-520, z=0)
        parts.append(ped)
    # Turntable deck + 4 sliding rim-clamp jaws
    deck = s3d.at(s3d.material(s3d.cylinder("turntable", 520, 80), *STEEL), x=-60, y=-40, z=700)
    parts.append(deck)
    for i, (jx, jy) in enumerate(((-230, -210), (110, -210), (-230, 120), (110, 120))):
        jaw = s3d.at(s3d.material(s3d.box("clamp_jaw_%d" % i, 90, 140, 70), *STEEL), x=jx, y=jy, z=780)
        parts.append(jaw)
    # Rear vertical tower (reaches y=500) + tilting mount bar + duckhead
    tower = s3d.at(s3d.material(s3d.box("rear_tower", 220, 120, 1120), *RED), x=-60, y=440, z=700)
    bar = s3d.at(s3d.material(s3d.cylinder("mount_bar", 90, 240), *STEEL), rx=90, x=-60, y=380, z=1660)
    duck = s3d.at(s3d.material(s3d.wedge("duckhead", 140, 120, 100, top=40), *STEEL), x=-130, y=80, z=1560)
    parts += [tower, bar, duck]
    # Side inflator pressure gauge post + air chuck
    post = s3d.at(s3d.material(s3d.cylinder("gauge_post", 50, 560), *STEEL), x=380, y=300, z=700)
    with s3d.facets(12):
        gauge = s3d.material(s3d.cylinder("pressure_gauge", 110, 40), *STEEL)
        gauge = s3d.at(gauge, rx=90, x=380, y=275, z=1240)
    chuck = s3d.at(s3d.material(s3d.box("air_chuck", 60, 100, 60), *BLACK), x=380, y=250, z=1080)
    parts += [post, gauge, chuck]
    # Pneumatic bead-breaker shovel arm hinged on the right flank
    column = s3d.at(s3d.material(s3d.box("bead_breaker_column", 80, 180, 220), *RED), x=346, y=-26, z=700)
    arm = s3d.at(s3d.material(s3d.box("bead_breaker_arm", 150, 260, 100), *RED), x=415, y=10, z=880)
    shovel = s3d.at(s3d.material(s3d.wedge("bead_shovel", 100, 200, 120, top=40), *STEEL), x=415, y=-120, z=780)
    bb = s3d.group("bead_breaker_grp", arm, shovel)
    s3d.joint("bead_breaker_hinge", bb, on=s3d.bbox(column, "+X-Z"), kind="revolute", axis="Z", range=(0, 45))
    parts += [column, bb]
    return s3d.assembly("garage_tire_changer", *parts)

"""Commercial front-load coin-operated laundromat washing machine."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CCD2")
COBALT = ("painted_metal", "#2E5A88")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#D8E0E6")
GLASS = ("glass", "#DFF0F4")

WIDTH = 720
DEPTH = 820
HEIGHT = 1120


def build():
    parts = []
    # Brushed_steel & cobalt heavy bolted chassis (z=0..920) with deeply cut circular wash drum cavity
    chassis_outer = s3d.at(s3d.material(s3d.box("washer_chassis", WIDTH, DEPTH - 70, 920), *STEEL), y=35, z=0)
    with s3d.facets(16):
        drum_cut = s3d.at(s3d.cylinder("washer_drum_cut", 500, 460), y=-350, z=480, rx=-90)
    chassis = s3d.cut(chassis_outer, drum_cut)
    parts.append(chassis)

    # Top angled cobalt coin-slide meter box (z=920..1120) + soap-dispenser lid
    meter_box = s3d.at(s3d.material(s3d.box("washer_coin_meter_box", WIDTH, 260, 200), *COBALT), y=280, z=920)
    soap_lid = s3d.at(s3d.material(s3d.box("washer_soap_lid", 180, 160, 20), *COBALT), x=-200, y=-180, z=920)
    front_band = s3d.at(s3d.material(s3d.box("washer_cobalt_band", WIDTH - 20, 16, 120), *COBALT), y=-344, z=780)
    parts.extend([meter_box, soap_lid, front_band])

    # Dark rubber circular door boot
    with s3d.facets(16):
        boot = s3d.at(s3d.material(s3d.tube("washer_door_boot", 540, 490, 26), *RUBBER), y=-354, z=480, rx=90)
        parts.append(boot)

    # Hinged chrome porthole bezel with domed clear glass window and latch handle via washer_porthole_door
    with s3d.facets(16):
        bezel = s3d.at(s3d.material(s3d.tube("washer_porthole_bezel", 560, 430, 32), *CHROME), y=-362, z=480, rx=90)
        window = s3d.at(s3d.material(s3d.cylinder("washer_porthole_glass", 440, 16), *GLASS), y=-370, z=480, rx=90)
    latch = s3d.at(s3d.material(s3d.box("washer_door_latch", 36, 24, 110), *CHROME), x=255, y=-398, z=480)
    door_grp = s3d.group("washer_porthole_group", bezel, window, latch)
    door_joint = s3d.joint(
        "washer_porthole_door",
        door_grp,
        on=s3d.bbox(chassis, "-X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 125),
    )
    parts.append(door_joint)

    return s3d.assembly("laundry_coin_washer", *parts)

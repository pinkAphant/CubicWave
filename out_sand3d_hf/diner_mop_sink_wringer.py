"""Commercial janitorial floor mop-basin sink paired with rolling yellow wringer bucket."""
import sand3d as s3d

CERAMIC = ("ceramic", "#E8EAE4")
CHROME = ("chrome", "#D2D8DE")
YELLOW = ("glossy_plastic", "#F0C418")
BIRCH = ("birch", "#D6B07E")
MOP_HEAD = ("fabric", "#EAE6DC")


def build():
    parts = []
    # White ceramic curbed floor mop sink (640 x 656 x 260, hollowed basin, x=-490..+150)
    sink_host = s3d.at(s3d.material(s3d.box("mop_sink_basin", 640, 656, 260), *CERAMIC), x=-170, z=0)
    sink_cut = s3d.at(s3d.box("sink_cavity", 540, 540, 200), x=-170, y=-10, z=64)
    parts.append(s3d.cut(sink_host, sink_cut))

    # Rear wall-mount chrome utility faucet riser + spout (connected to sink rear)
    parts.append(s3d.at(s3d.material(s3d.box("faucet_riser", 24, 24, 360), *CHROME), x=-190, y=308, z=256))
    parts.append(s3d.at(s3d.material(s3d.box("faucet_plate", 180, 20, 100), *CHROME), x=-190, y=300, z=560))
    parts.append(s3d.at(s3d.material(s3d.box("faucet_spout", 24, 140, 24), *CHROME), x=-190, y=220, z=590))

    # Bright yellow castered mop bucket (x=310..490, total X = 980 mm, z=56..396)
    with s3d.facets(6):
        for sx in (180, 440):
            for sy in (-130, 130):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"bucket_wheel_{sx}_{sy}", 60, 24), *CHROME), x=sx, y=sy, z=30, rx=90))

    bucket_host = s3d.at(s3d.material(s3d.box("mop_bucket", 340, 360, 340), *YELLOW), x=320, z=56)
    bucket_cut = s3d.at(s3d.box("bucket_cavity", 290, 310, 300), x=320, z=100)
    parts.append(s3d.cut(bucket_host, bucket_cut))

    # Side press-wringer & lever (stepped inward from bucket Y=+-180)
    parts.append(s3d.at(s3d.material(s3d.box("press_wringer", 180, 220, 180), *YELLOW), x=320, y=40, z=376))
    parts.append(s3d.at(s3d.material(s3d.box("wringer_lever", 18, 18, 260), *CHROME), x=402, y=40, z=456, rx=-22))

    # Birch-handled mop leaning inside (max Z = 1020 mm)
    with s3d.facets(6):
        mop_head = s3d.material(s3d.box("mop_head", 120, 120, 70), *MOP_HEAD)
        mop_handle = s3d.material(s3d.cylinder("mop_handle", 26, 922), *BIRCH)
        parts.append(s3d.at(mop_head, x=320, y=-40, z=100))
        parts.append(s3d.at(mop_handle, x=320, y=-40, z=106, ry=8))

    return s3d.assembly("diner_mop_sink_wringer", *parts)

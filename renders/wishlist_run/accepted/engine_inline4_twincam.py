"""Twin-cam inline-4 tuner engine with DOHC cam cover, ITBs, and turbo manifold."""
import sand3d as s3d

ALU = ("aluminium", "#B8C0C8")
RED = ("painted_metal", "#C82824")
DARK = ("steel", "#2A2E34")
CHROME = ("chrome", "#D8DEE6")

W, D, H = 580, 680, 720


def build():
    parts = []
    # Oil pan seated at z=0
    oil_pan = s3d.at(s3d.material(s3d.box("oil_pan", 220, 560, 110), *DARK), z=0)
    parts.append(oil_pan)

    # Main aluminium engine block
    block = s3d.at(s3d.material(s3d.box("engine_block", 240, 620, 320), *ALU), z=110)
    parts.append(block)

    # Red DOHC cam cover (top at z=620)
    cam_cover = s3d.at(s3d.material(s3d.box("dohc_cam_cover", 260, 600, 110), *RED), z=430)
    parts.append(cam_cover)

    # 4 individual throttle bodies on intake plenum (top at z=720)
    with s3d.facets(12):
        for i in range(4):
            ty = -225 + i * 150
            tb = s3d.at(s3d.material(s3d.cylinder(f"throttle_body_{i}", 76, 100), *ALU), x=-40, y=ty, z=540)
            parts.append(tb)
        plenum = s3d.at(s3d.material(s3d.cylinder("intake_plenum", 90, 600), *ALU), x=-40, y=300, z=630, rx=90)
        parts.append(plenum)

        # Side turbo manifold + turbine housing on +X side (width 580 mm)
        turbo = s3d.at(s3d.material(s3d.cylinder("turbo_housing", 180, 160), *DARK), x=110, y=-180, z=260, ry=90)
        parts.append(turbo)
        downpipe = s3d.at(s3d.material(s3d.cylinder("exhaust_downpipe", 80, 260), *CHROME), x=220, y=-180, z=40)
        parts.append(downpipe)

    return s3d.assembly("engine_inline4_twincam", *parts)

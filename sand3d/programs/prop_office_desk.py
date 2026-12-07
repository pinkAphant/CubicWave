"""prop_office_desk: 1400 x 700 x 750 desk, 32 kg.

Top slab 1400 x 700 x 30 (z 720..750, y 0..700); two pedestals 380 x 620 x 690
(x -700..-320 / 320..700, y 40..660) leaving a 640 wide kneehole between them;
modesty panel 600 x 30 x 420 behind the kneehole. Left pedestal: two drawer
cavities cut into its front (real recesses) filled by static drawer boxes with
finger-pull slots; right pedestal: two recessed panels. ONE static `body`.
"""
import sand3d as s3d

W, D, H = 1400, 700, 750

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 32.0},
    "root_extras": {
        "propRole": "office_desk",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    body = s3d.chamfer(s3d.at(s3d.box("body", 1400, 700, 30), y=350, z=720),
                       6, "top")      # join keeps this name
    for sx, name in ((-1, "pedestal_l"), (1, "pedestal_r")):
        ped = s3d.chamfer(s3d.at(s3d.box(name, 380, 620, 690),
                                 x=510 * sx, y=350, z=0), 5, "side")
        body = s3d.join(body, ped)
    # left pedestal: two drawer cavities, each filled by a static drawer box
    for z0 in (380, 510):
        cav = s3d.at(s3d.box(f"drawer_cav_{z0}", 332, 150, 112),
                     x=-510, y=75, z=z0)
        body = s3d.cut(body, cav)
        drawer = s3d.chamfer(s3d.at(s3d.box(f"drawer_box_{z0}", 328, 96, 104),
                                    x=-510, y=118, z=z0 + 4), 3, "side")
        body = s3d.join(body, drawer)
        front = s3d.chamfer(s3d.at(s3d.box(f"drawer_front_{z0}", 328, 18, 108),
                                   x=-510, y=53, z=z0 + 2), 2, "side")
        body = s3d.join(body, front)
        pull = s3d.at(s3d.box(f"drawer_pull_{z0}", 130, 26, 30),
                      x=-510, y=50, z=z0 + 80)
        body = s3d.cut(body, pull)
    # right pedestal: two recessed panels
    for z0 in (150, 420):
        panel = s3d.at(s3d.box(f"recess_panel_{z0}", 300, 10, 380),
                       x=510, y=45, z=z0)
        body = s3d.cut(body, panel)
    modesty = s3d.chamfer(s3d.at(s3d.box("modesty_panel", 600, 30, 420),
                                 y=625, z=180), 3, "side")
    body = s3d.join(body, modesty)
    return s3d.assembly("prop_office_desk", body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_office_desk.glb")

"""400x520x860 mm Lunar New Year zodiac statue seated at z=0: 320x420x180 mm sandstone plinth topped by a bearded ceramic mountain ram with curled horns (s3d.facets(8))."""
import sand3d as s3d

SAND = ("sand", "#c9b896")
CERAMIC = ("ceramic", "#d8d0c0")
HORN = ("ceramic", "#8a6d4f")
EYE = ("glossy_plastic", "#1d1d20")


def build():
    parts = []
    plinth = s3d.chamfer(s3d.material(s3d.box("plinth", 320, 420, 180), *SAND), 12)
    parts.append(s3d.at(plinth, z=0))
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                leg = s3d.cylinder(f"ram_leg_{sx}_{sy}", 60, 220)
                parts.append(s3d.at(s3d.material(leg, *CERAMIC), x=sx * 90, y=120 if sy > 0 else -120, z=180))
        body = s3d.loft("ram_body",
                        s3d.at(s3d.ellipse(220, 320), z=300),
                        s3d.at(s3d.ellipse(260, 380), z=430),
                        s3d.at(s3d.ellipse(200, 300), z=560))
        parts.append(s3d.material(body, *CERAMIC))
        head = s3d.at(s3d.sphere("ram_head", 150), y=-200, z=560)
        parts.append(s3d.material(head, *CERAMIC))
        muzzle = s3d.at(s3d.box("ram_muzzle", 90, 70, 70), y=-280, z=580)
        parts.append(s3d.material(muzzle, *CERAMIC))
        beard = s3d.at(s3d.cone("ram_beard", 70, 130), y=-250, z=470)
        parts.append(s3d.material(beard, *CERAMIC))
        for sx in (-1, 1):
            horn = s3d.wire(f"ram_horn_{sx}", [(sx * 60, -180, 640), (sx * 110, -140, 700),
                                                (sx * 130, -60, 660), (sx * 100, -40, 590),
                                                (sx * 70, -80, 560)], 40)
            parts.append(s3d.material(horn, *HORN))
            eye = s3d.at(s3d.sphere(f"ram_eye_{sx}", 20), x=sx * 45, y=-260, z=630)
            parts.append(s3d.material(eye, *EYE))
        tail = s3d.at(s3d.sphere("ram_tail", 70), y=200, z=480)
        parts.append(s3d.material(tail, *CERAMIC))
    return s3d.assembly("wf_lny_zodiac_goat_plinth", *parts)

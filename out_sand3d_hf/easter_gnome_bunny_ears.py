import sand3d as s3d

W, D, H = 130, 130, 290
MINT = ("velvet", "#a7f3d0")
PINK = ("velvet", "#f472b6")
SNOW = ("snow", "#faf7f2")
SKIN = ("velvet", "#e9b99b")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("weighted_plush_body", 130, 128, d2=54), *MINT), z=0))
        beard = s3d.loft("fluffy_pointed_beard",
            s3d.at(s3d.ellipse(88, 42), y=-36, z=38),
            s3d.at(s3d.ellipse(104, 50), y=-38, z=82),
            s3d.at(s3d.ellipse(50, 38), y=-32, z=137))
        parts.append(s3d.material(beard, *SNOW))
        parts.append(s3d.at(s3d.material(s3d.sphere("round_plush_nose", 30), *SKIN), y=-50, z=124))
        hat = s3d.loft("tall_pastel_hat",
            s3d.at(s3d.circle(90), z=140),
            s3d.at(s3d.circle(66), x=4, z=185),
            s3d.at(s3d.circle(30), x=12, z=225))
        parts.append(s3d.material(hat, *PINK))
        for side in (-1, 1):
            ear = s3d.loft("floppy_bunny_ear_%d" % side,
                s3d.at(s3d.ellipse(32, 22), x=side * 19, z=208),
                s3d.at(s3d.ellipse(38, 24), x=side * 31, z=251),
                s3d.at(s3d.ellipse(22, 18), x=side * 39, z=284),
                s3d.at(s3d.ellipse(8, 12), x=side * 35, z=290))
            parts.append(s3d.material(ear, *PINK))
    return s3d.assembly("easter_gnome_bunny_ears", *parts)

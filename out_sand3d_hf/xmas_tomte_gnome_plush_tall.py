import sand3d as s3d

W, D, H = 210, 210, 540
GREY = ("velvet", "#6b7280")
RED = ("velvet", "#c92a2a")
SNOW = ("snow", "#faf7f2")
SKIN = ("ceramic", "#f2c6a0")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("weighted_velvet_body", 210, 280, d2=70), *GREY), z=0))
        beard = s3d.loft("long_faux_fur_beard", s3d.at(s3d.ellipse(150, 70), y=-65, z=105), s3d.at(s3d.ellipse(126, 66), y=-58, z=225), s3d.at(s3d.ellipse(54, 48), y=-48, z=315))
        parts.append(s3d.material(beard, *SNOW))
        parts.append(s3d.at(s3d.material(s3d.sphere("round_ceramic_nose", 62), *SKIN), y=-73, z=270))
        parts.append(s3d.at(s3d.material(s3d.cylinder("knitted_hat_band", 142, 42), *RED), z=288))
        hat = s3d.loft("drooping_pointed_knit_cap", s3d.at(s3d.circle(132), z=326), s3d.at(s3d.circle(94), x=8, z=405), s3d.at(s3d.circle(54), x=35, z=480), s3d.at(s3d.circle(18), x=70, z=505))
        parts.append(s3d.material(hat, *RED))
        parts.append(s3d.at(s3d.material(s3d.sphere("hat_pompom", 38), *RED), x=70, z=502))
    return s3d.assembly("xmas_tomte_gnome_plush_tall", *parts)

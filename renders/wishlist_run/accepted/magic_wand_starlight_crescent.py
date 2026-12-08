"""Starlight Crescent Wand: 110x80x440 mm, walnut handle, brass ferrule, crescent fork, glowing star gem."""
import sand3d as s3d

WALNUT = ("walnut", "#543422")
BRASS = ("brass", "#D8A84E")
STARLIGHT = ("light", "#FFE868")


def build():
    parts = []
    with s3d.facets(8):
        # Tapered walnut handle (z=0..240)
        grip = s3d.material(s3d.cone("wand_handle", 24, 240, d2=18), *WALNUT)
        grip = s3d.at(grip, z=0)
        parts.append(grip)

        # Brass ferrule (z=240..270)
        ferrule = s3d.material(s3d.cylinder("wand_ferrule", 26, 30), *BRASS)
        ferrule = s3d.at(ferrule, z=240)
        parts.append(ferrule)

        # Crescent moon fork (z=270..440)
        fork = s3d.material(s3d.box("crescent_fork", 18, 18, 170), *BRASS)
        fork = s3d.at(fork, z=270)
        parts.append(fork)

        cres_left = s3d.material(s3d.box("crescent_left", 18, 18, 110), *BRASS)
        cres_left = s3d.at(cres_left, x=-46, z=330)
        parts.append(cres_left)

        cres_top = s3d.material(s3d.box("crescent_top", 110, 18, 18), *BRASS)
        cres_top = s3d.at(cres_top, z=422)
        parts.append(cres_top)

        # Glowing star gem cradled in the fork
        gem = s3d.material(s3d.sphere("star_gem", 44), *STARLIGHT)
        gem = s3d.at(gem, z=320)
        parts.append(gem)

    return s3d.assembly("magic_wand_starlight_crescent", *parts)

"""Masquerade velvet cape & tricorn hat mannequin seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2B1A")
VELVET = ("velvet", "#8A1822")
GOLD = ("brass", "#D4A446")
LINEN = ("fabric", "#EAE4D8")


def build():
    parts = []
    # Turned walnut stand (460x460x120)
    with s3d.facets(8):
        base = s3d.at(s3d.cylinder("stand_base", 460, 60), z=0)
        col = s3d.at(s3d.cylinder("stand_column", 120, 100), z=60)
        cap = s3d.at(s3d.cylinder("stand_cap", 240, 30), z=160)
        parts.extend([s3d.material(base, *WALNUT), s3d.material(col, *WALNUT), s3d.material(cap, *WALNUT)])

    # Sweeping velvet cape cloak (360 wide, z=190..1280)
    with s3d.facets(8):
        cloak = s3d.at(s3d.cone("velvet_cloak", 360, 1090, d2=180), z=190)
        parts.append(s3d.material(cloak, *VELVET))

    # Gold brooch clasp at chest
    brooch = s3d.at(s3d.box("gold_brooch", 48, 24, 48), y=-95, z=1080)
    parts.append(s3d.material(brooch, *GOLD))

    # Linen head & gold-braided tricorn hat (z=1280..1480)
    with s3d.facets(8):
        head = s3d.at(s3d.cylinder("mannequin_head", 160, 130), z=1280)
        parts.append(s3d.material(head, *LINEN))
    hat_brim = s3d.at(s3d.box("tricorn_brim", 320, 320, 24), z=1400)
    hat_crown = s3d.at(s3d.wedge("tricorn_crown", 180, 180, 56, top=40), z=1424)
    parts.extend([s3d.material(hat_brim, *VELVET), s3d.material(hat_crown, *VELVET)])

    return s3d.assembly("wf_euro_velvet_cape_bust", *parts)

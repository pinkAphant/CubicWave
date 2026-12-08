"""Hollow hooded grim reaper tabletop bust with spectral lantern."""
import sand3d as s3d

VELVET = ("velvet", "#181A1E")
BONE = ("ceramic", "#E5E0D5")
VOID = ("velvet", "#040506")
GHOST = ("light", "#38BDF8")

WIDTH = 240
DEPTH = 210
HEIGHT = 380


def build():
    parts = []
    with s3d.facets(8):
        # Hollow draped cowl and shoulders seated at z=0
        robe = s3d.at(s3d.material(s3d.cone("reaper_robe", 240, 220, d2=150), *VELVET), z=0)
        robe = s3d.cut(robe, s3d.at(s3d.cylinder("robe_hollow_cut", 170, 120), z=110))
        parts.append(robe)

        # Hood outer shell with open front face cavity
        hood = s3d.at(s3d.material(s3d.sphere("reaper_hood", 150), *VELVET), z=230)
        hood = s3d.cut(hood, s3d.at(s3d.box("hood_face_cut", 104, 100, 110), y=-55, z=255))
        parts.append(hood)

        # Shadowy void face inside hood
        parts.append(s3d.at(s3d.material(s3d.box("void_face", 96, 16, 96), *VOID), y=-24, z=260))

        # Bony hand holding spectral lantern on +X side
        parts.append(s3d.at(s3d.material(s3d.box("bony_hand", 44, 44, 44), *BONE), x=98, z=150))
        parts.append(s3d.at(s3d.material(s3d.box("lantern_frame", 56, 56, 76), *BONE), x=98, z=194))
        parts.append(s3d.at(s3d.material(s3d.box("spectral_flame", 36, 36, 56), *GHOST), x=98, z=204))

    return s3d.assembly("hallow_grim_reaper_bust", *parts)

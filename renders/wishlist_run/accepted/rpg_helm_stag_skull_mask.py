"""Druid Stag-Skull Mask 380x300x460 mm seated at z=0: bleached skull faceplate crowned with branching bark antlers and moss tufts."""
import sand3d as s3d

BONE = ("plastic", "#DFD8C8")
BARK = ("bark", "#6E4E32")
MOSS = ("moss", "#4A7C3A")


def build():
    parts = []
    # Bleached elongated skull faceplate seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("skull_jaw", 150, 120, 110), *BONE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skull_face", 220, 140, 200), *BONE), z=110))
    parts.append(s3d.at(s3d.material(s3d.box("skull_brow", 250, 150, 70), *BONE), z=310))
    # Hollowed eye sockets
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"eye_socket_{sx}", 64, 30, 64), *BONE), x=sx * 58, y=-62, z=200))
    # Branching bark antlers rising to z=460
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"antler_main_{sx}", 34, 34, 180), *BARK), x=sx * 90, z=300, ry=sx * 18))
        parts.append(s3d.at(s3d.material(s3d.box(f"antler_tine_{sx}", 26, 26, 110), *BARK), x=sx * 150, z=350, ry=sx * 35))
        parts.append(s3d.at(s3d.material(s3d.box(f"antler_crown_{sx}", 26, 26, 90), *BARK), x=sx * 60, z=370, ry=-sx * 20))
    # Moss tufts along the crown
    for i, (mx, my) in enumerate(((-70, 40), (0, 55), (70, 40), (-40, -45), (40, -45))):
        parts.append(s3d.at(s3d.material(s3d.box(f"moss_tuft_{i}", 56, 46, 40), *MOSS), x=mx, y=my, z=380))
    return s3d.assembly("rpg_helm_stag_skull_mask", *parts)

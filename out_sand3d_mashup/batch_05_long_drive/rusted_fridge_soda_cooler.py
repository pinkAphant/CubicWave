"""Vintage red roadside gas-station glass-front soda cooler refrigerator with wire racks (760x680x1820 mm)."""
import sand3d as s3d

COLA_RED = ("painted_metal", "#9E2B24")
GLASS = ("glass", "#D2E4EA")
CHROME = ("chrome", "#CFD6DC")
DARK = ("steel", "#2A2D32")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("lower_comp", 760, 680, 340), *DARK))
    parts.append(s3d.at(s3d.material(s3d.box("cooler_cab", 760, 640, 1280), *COLA_RED), y=20, z=340))
    # Top marquee header box
    parts.append(s3d.at(s3d.material(s3d.box("header_box", 760, 680, 200), *COLA_RED), z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("header_sign", 680, 16, 130), *GLASS), y=-342, z=1655))
    # Framed glass display door
    frame = s3d.at(s3d.material(s3d.box("door_frame", 730, 56, 1250), *CHROME), y=-315, z=355)
    pane_cut = s3d.at(s3d.box("pane_cut", 590, 90, 1110), y=-315, z=425)
    parts.append(s3d.cut(frame, pane_cut))
    parts.append(s3d.at(s3d.material(s3d.box("door_glass", 596, 14, 1116), *GLASS), y=-315, z=425))
    asm = s3d.assembly("rusted_fridge_soda_cooler", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm

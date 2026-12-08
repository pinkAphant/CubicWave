"""Dreadnought acoustic guitar on wooden A-frame stand (400x310x1040 mm)."""
import sand3d as s3d

PINE = ("pine", "#d49b58")
WALNUT = ("walnut", "#4e301b")
OAK = ("oak", "#8c522b")
STAND = ("oak", "#6e4427")
STEEL = ("brushed_steel", "#b8bec4")


def build():
    parts = []
    # Wooden A-frame stand seated at z=0
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_{sx}", 24, 24, 220), *STAND), x=sx * 140, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_crossbar", 304, 24, 24), *STAND), x=0, y=0, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("stand_cradle", 220, 60, 30), *STAND), x=0, y=0, z=200))

    # Guitar body: oak back/sides + pine soundboard (lower bout at z=220)
    back = s3d.extrude("guitar_back", s3d.ellipse(380, 480), 90)
    back = s3d.at(back, rx=90, y=45, z=460)
    parts.append(s3d.material(back, *OAK))
    soundboard = s3d.extrude("guitar_soundboard", s3d.ellipse(380, 480), 14)
    soundboard = s3d.at(soundboard, rx=90, y=-45, z=460)
    parts.append(s3d.material(soundboard, *PINE))

    # Soundhole + rosette + bridge on the soundboard front face
    with s3d.facets(8):
        rosette = s3d.at(s3d.material(s3d.torus("soundhole_rosette", 110, 14), *WALNUT), rx=90, y=-59, z=560)
        hole = s3d.at(s3d.material(s3d.cylinder("soundhole", 96, 10), *WALNUT), rx=90, y=-52, z=560)
    parts.extend([rosette, hole])
    parts.append(s3d.at(s3d.material(s3d.box("guitar_bridge", 160, 16, 40), *WALNUT), x=0, y=-62, z=380))

    # Neck + headstock + fretboard + strings
    parts.append(s3d.at(s3d.material(s3d.box("guitar_neck", 50, 26, 380), *OAK), x=0, y=-52, z=660))
    parts.append(s3d.at(s3d.material(s3d.box("fretboard", 56, 12, 380), *WALNUT), x=0, y=-66, z=660))
    parts.append(s3d.at(s3d.material(s3d.box("headstock", 90, 20, 180), *WALNUT), x=0, y=-52, z=1000))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"string_{i}", 6, 6, 620), *STEEL), x=-18 + i * 12, y=-74, z=400))
    return s3d.assembly("hobby_acoustic_guitar_dreadnought", *parts)

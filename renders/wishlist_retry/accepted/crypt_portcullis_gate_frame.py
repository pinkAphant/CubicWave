"""Iron Portcullis Dungeon Gate 1860x480x2420 mm seated at z=0."""
import sand3d as s3d

ROCK_MAT = ('rock', '#5C6066')
IRON_MAT = ('steel', '#2E3238')


def build():
    parts = []
    # Stone archway jambs and lintel
    for sx in (-780, 780):
        parts.append(s3d.at(s3d.material(s3d.box(f"jamb_{sx}", 300, 480, 2160), *ROCK_MAT), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 1860, 480, 260), *ROCK_MAT), z=2160))

    # Raised iron portcullis grill with spiked bottom tines
    for bx in (-540, -270, 0, 270, 540):
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_{bx}", 36, 36, 2020), *IRON_MAT), x=bx, z=140))
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.cone(f"tine_{bx}", 44, 140, d2=8), *IRON_MAT), x=bx, z=0))
    for bz in (420, 920, 1420, 1920):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_{bz}", 1160, 28, 36), *IRON_MAT), z=bz))

    return s3d.assembly("crypt_portcullis_gate_frame", *parts)

"""Military MEP-style tactical quiet generator skid seated at z=0."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4C583E")
DARK = ("plastic", "#24262A")
STEEL = ("steel", "#363B40")


def build():
    parts = []
    # Boxy olive-drab enclosure (960 x 1520 x 1080)
    parts.append(s3d.at(s3d.material(s3d.box("gen_body", 960, 1520, 1080), *OLIVE), z=0))
    # Recessed dark control bay on front (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_bay", 420, 24, 360), *DARK), x=-140, y=-760, z=480))
    # Top lifting bale
    parts.append(s3d.at(s3d.material(s3d.box("bale_post_l", 36, 36, 100), *STEEL), x=-320, y=0, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("bale_post_r", 36, 36, 100), *STEEL), x=320, y=0, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("bale_bar", 676, 36, 36), *STEEL), x=0, y=0, z=1144))
    # Side NATO slave-plug receptacle (+X)
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("nato_plug", 110, 48), *DARK), x=480, y=-240, z=540, ry=90))
    return s3d.assembly("generator_military_mep", *parts)

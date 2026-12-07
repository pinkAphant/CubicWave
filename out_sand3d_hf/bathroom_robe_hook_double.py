"""bathroom_robe_hook_double — 100x75x90 mm wall-mounted double bathrobe hook, wall at +Y."""
import sand3d as s3d

STEEL = ("brushed_steel", "#A8B0B7")


def build():
    parts = []
    with s3d.facets(8):
        # disc axes along Y: local z 0..16 maps to y=t_y-16..t_y after rx=90
        backplate = s3d.at(s3d.material(
            s3d.cylinder("backplate", 66, 16), *STEEL), rx=90, y=16, z=42)
    parts.append(backplate)
    # twin angled upturned hook prongs projecting toward -Y
    with s3d.facets(6):
        for sx, tag in ((-1, "l"), (1, "r")):
            prong = s3d.wire(f"hook_prong_{tag}", [
                (sx * 38, 4, 40), (sx * 38, -30, 30),
                (sx * 38, -47, 77)], 14)
            parts.append(s3d.material(prong, *STEEL))
            tip = s3d.at(s3d.material(
                s3d.cone(f"tip_{tag}", 24, 26), *STEEL), x=sx * 38, y=-47, z=74)
            parts.append(tip)
    return s3d.assembly("bathroom_robe_hook_double", *parts)

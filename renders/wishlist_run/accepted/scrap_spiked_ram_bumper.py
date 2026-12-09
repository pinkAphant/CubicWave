"""Mad-Max spiked steel vehicle ram-bumper leaning on blocks seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
RUST = ("steel", "#5C4030")
SPIKE = ("brushed_steel", "#8C9298")


def build():
    parts = []
    # Support blocks at z=0
    for sx in (-720, 720):
        parts.append(s3d.at(s3d.material(s3d.box(f"support_block_{sx}", 180, 220, 120), *STEEL), x=sx, y=0, z=0))

    # Heavy channel-iron plow blade (1850 x 120 x 500 at z=120..620)
    parts.append(s3d.at(s3d.material(s3d.box("plow_blade", 1850, 120, 500), *STEEL), y=-120, z=120))
    # Welded rebar grill bars across front
    for bx in (-720, -360, 0, 360, 720):
        parts.append(s3d.at(s3d.material(s3d.box(f"rebar_bar_{bx}", 44, 44, 480), *RUST), x=bx, y=-190, z=130))

    # Nine forward-pointing sharpened spikes (3x3 grid)
    with s3d.facets(10):
        for row, sz in enumerate((220, 370, 520)):
            for col, sx in enumerate((-620, 0, 620)):
                parts.append(s3d.at(s3d.material(s3d.cone(f"spike_{row}_{col}", 64, 220, d2=12), *SPIKE), x=sx, y=-180, z=sz, rx=90))

    asm = s3d.assembly("scrap_spiked_ram_bumper", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm

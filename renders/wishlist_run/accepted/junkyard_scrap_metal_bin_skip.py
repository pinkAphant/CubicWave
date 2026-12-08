"""Open-top scrap metal salvage skip bin overflowing with jagged rusted plates."""
import sand3d as s3d

METAL = ("painted_metal", "#585E54")
RUST = ("steel", "#744A36")
DARK = ("steel", "#3A3E42")

W, D, H = 1840, 1280, 1120


def build():
    parts = []
    # Trapezoidal open-top steel skip bin (wider at top)
    bot = s3d.at(s3d.rect(1520, 960), z=0)
    top = s3d.at(s3d.rect(1840, 1280), z=1020)
    with s3d.facets(8):
        bin_shell = s3d.material(s3d.loft("skip_bin_shell", bot, top), *METAL)
        parts.append(bin_shell)

        # Side lifting skids / runners at z=0
        for sx in (-620, 620):
            skid = s3d.at(s3d.material(s3d.box(f"skid_{sx}", 120, 1360, 48), *DARK), x=sx, z=0)
            parts.append(skid)

        # Vertical reinforcing ribs on front & back
        for rx in (-620, -210, 210, 620):
            rib_f = s3d.at(s3d.material(s3d.box(f"rib_f_{rx}", 48, 36, 980), *DARK), x=rx, y=-560, z=40)
            rib_b = s3d.at(s3d.material(s3d.box(f"rib_b_{rx}", 48, 36, 980), *DARK), x=rx, y=560, z=40)
            parts.extend([rib_f, rib_b])

        # Overflowing jagged rusted steel plates & scrap blocks (top at z=1120)
        scrap_specs = [
            (-380, -120, 940, 420, 320, 180, 12),
            (260, 140, 960, 460, 340, 160, -18),
            (-140, 220, 980, 380, 280, 140, 24),
            (180, -220, 950, 340, 260, 170, -14),
            (0, 0, 1020, 480, 360, 100, 8),
        ]
        for idx, (sx, sy, sz, sw, sd, sh, rz) in enumerate(scrap_specs):
            plate = s3d.at(
                s3d.material(s3d.box(f"scrap_plate_{idx}", sw, sd, sh), *RUST),
                x=sx, y=sy, z=sz, rz=rz,
            )
            parts.append(plate)

    return s3d.assembly("junkyard_scrap_metal_bin_skip", *parts)

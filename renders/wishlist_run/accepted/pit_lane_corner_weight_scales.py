"""Stacked 4-pad race corner-weight scale set with digital readout box."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
DARK = ("painted_metal", "#22262C")
GREEN = ("light", "#48FF88")


def build():
    parts = []
    # Four billet load-cell pads (2x2 grid)
    with s3d.facets(8):
        for px in (-240, 240):
            for py in (-240, 240):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"load_pad_{px}_{py}", 220, 48), *ALU), x=px, y=py, z=0))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"pad_boss_{px}_{py}", 120, 24), *DARK), x=px, y=py, z=48))

    # Central wired digital readout box
    parts.append(s3d.at(s3d.material(s3d.box("readout_box", 220, 180, 132), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("readout_screen", 160, 24, 64), *GREEN), y=-92, z=48))
    return s3d.assembly("pit_lane_corner_weight_scales", *parts)

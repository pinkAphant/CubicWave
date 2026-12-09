"""Triple-faucet emerald clover pub beer tap tower seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
EMERALD = ("glass", "#1F8A4C")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Drip tray base at z=0..36
    tray = s3d.at(s3d.material(s3d.box("drip_tray", 340, 320, 36), *STEEL), z=0)
    parts.append(tray)

    # Central brass bridge column rising to z=540
    with s3d.facets(8):
        col = s3d.at(s3d.material(s3d.cylinder("tap_bridge_column", 48, 504), *BRASS), x=0, y=60, z=36)
        parts.append(col)

    # Three tap spouts + shamrock-crested handles
    for idx, tx in enumerate((-100, 0, 100)):
        with s3d.facets(8):
            spout = s3d.at(s3d.material(s3d.cylinder(f"tap_spout_{idx}", 28, 110), *BRASS), x=tx, y=60, z=220)
            parts.append(spout)
        handle = s3d.at(s3d.material(s3d.box(f"tap_handle_{idx}", 24, 24, 110), *EMERALD), x=tx, y=60, z=330)
        parts.append(handle)

    return s3d.assembly("wf_euro_stpat_clover_tap_tower", *parts)

"""Brushed chrome T-bridge triple-faucet draft beer tower seated at z=0."""
import sand3d as s3d

CHROME = ("chrome", "#C4CCD4")
RED = ("painted_metal", "#C43228")
BLACK = ("painted_metal", "#222428")


def build():
    parts = []
    # Brushed chrome drip grate base at z=0
    grate = s3d.at(s3d.material(s3d.box("drip_grate", 280, 178, 24), *CHROME), z=0)
    parts.append(grate)

    # Central brushed chrome tower column rising to z=380
    with s3d.facets(8):
        tower = s3d.at(s3d.material(s3d.cylinder("tower_column", 48, 356), *CHROME), z=24)
        parts.append(tower)

    # T-bridge crossbar at top (z=332..380)
    bridge = s3d.at(s3d.material(s3d.box("t_bridge_bar", 240, 44, 48), *CHROME), z=332)
    parts.append(bridge)

    # Three red tap handles + black faucet spouts
    for i, tx in enumerate((-96, 0, 96)):
        faucet = s3d.at(s3d.material(s3d.box(f"faucet_{i}", 28, 36, 64), *BLACK), x=tx, y=-18, z=268)
        handle = s3d.at(s3d.material(s3d.box(f"tap_handle_{i}", 22, 22, 72), *RED), x=tx, y=-24, z=204)
        parts.extend([faucet, handle])

    return s3d.assembly("bar_tap_tower_triple", *parts)

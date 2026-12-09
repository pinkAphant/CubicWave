"""Backyard A-frame pipe engine-pulling gantry with chain block."""
import sand3d as s3d

RUST = ("painted_metal", "#6E4A36")
STEEL = ("steel", "#383C42")
IRON = ("steel", "#2A2E34")


def build():
    parts = []
    # Welded steel A-frame legs (2480 x 1420 x 2740)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 120, 1420, 60), *RUST), x=sx * 1180, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_f_{sx}", 90, 90, 2680), *RUST), x=sx * 1180, y=-620, z=60, rx=-13))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_b_{sx}", 90, 90, 2680), *RUST), x=sx * 1180, y=620, z=60, rx=13))
        parts.append(s3d.at(s3d.material(s3d.box(f"tie_{sx}", 70, 1240, 70), *RUST), x=sx * 1180, z=1340))

    # Top I-beam crossbar
    parts.append(s3d.at(s3d.material(s3d.box("beam_web", 2480, 24, 220), *RUST), z=2520))
    parts.append(s3d.at(s3d.material(s3d.box("beam_flange_t", 2480, 160, 24), *RUST), z=2716))
    parts.append(s3d.at(s3d.material(s3d.box("beam_flange_b", 2480, 160, 24), *RUST), z=2496))

    # Manual steel chain block hoist
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("chain_rod", 24, 1100), *STEEL), z=1420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chain_block", 140, 220), *STEEL), z=1200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hook_ring", 90, 24), *IRON), z=1120))

    return s3d.assembly("junkyard_chain_hoist_aframe_gantry", *parts)

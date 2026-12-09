"""Nordic birch-branch festival archway with twin trunks and leafy crown."""
import sand3d as s3d

BIRCH = ("birch", "#E8E2D4")
BARK_FLECK = ("bark", "#2B2824")
LEAF = ("leaf", "#4EA64E")

WIDTH = 2100
DEPTH = 480
HEIGHT = 2350


def build():
    parts = []
    # Twin birch trunks at x = +/-880 (spanning 2100 mm total width)
    for side, sx in [("left", -880), ("right", 880)]:
        base = s3d.at(s3d.material(s3d.box(f"birch_base_{side}", 340, DEPTH, 120), *BIRCH), x=sx, z=0)
        trunk = s3d.at(s3d.material(s3d.box(f"birch_trunk_{side}", 220, 220, 1520), *BIRCH), x=sx, z=120)
        fleck = s3d.at(s3d.material(s3d.box(f"birch_fleck_{side}", 224, 60, 140), *BARK_FLECK), x=sx, y=-82, z=680)
        parts.extend([base, trunk, fleck])

    # Overhead arch beam at z=1640..1820
    arch_beam = s3d.at(s3d.material(s3d.box("birch_arch_beam", 1980, 200, 180), *BIRCH), z=1640)
    parts.append(arch_beam)

    # Leafy canopy crown reaching z=2350
    for i, (lx, ly, lw, ld, lh, lz) in enumerate([
        (0, 0, 1200, 420, 260, 1820),
        (-620, 0, 860, 360, 220, 1920),
        (620, 0, 860, 360, 220, 1920),
        (0, 0, 760, 320, 220, 2130),
    ]):
        leaf = s3d.at(s3d.material(s3d.box(f"leaf_canopy_{i}", lw, ld, lh), *LEAF), x=lx, y=ly, z=lz)
        parts.append(leaf)

    return s3d.assembly("wf_carnival_birch_gateway_arch", *parts)

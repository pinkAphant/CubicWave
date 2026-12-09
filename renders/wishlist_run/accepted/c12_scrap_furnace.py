"""Rust C12 scrap skin furnace seated at z=0: rusted sheet-metal (#7a4326) and welded rebar (#3d3f42) beehive smelting furnace with arched firebox, chimney flue, and stone base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

RUST = ("steel", "#7a4326")
REBAR = ("steel", "#3d3f42")
STONE = ("concrete", "#6d6b66")
EMBER = ("light", "#ff5a1f")

W, D, H = 900, 900, 1450


def build():
    parts = []
    # stone base slab
    parts.append(s3d.material(s3d.box("furnace_stone_base", W, D, 120), *STONE))
    # beehive body: revolved profile (r, z)
    with s3d.facets(8):
        prof = s3d.poly([(0, 0), (420, 0), (450, 250), (400, 600), (260, 850), (120, 950), (0, 960)])
        body = s3d.at(s3d.revolve("furnace_beehive_body", prof), z=120)
        parts.append(s3d.material(body, *RUST))
        # chimney flue
        flue = s3d.at(s3d.tube("furnace_chimney_flue", 220, 160, 420), z=1030)
        parts.append(s3d.material(flue, *REBAR))
        # welded rebar bands around the body
        for i, (rz, rd) in enumerate(((300, 880), (560, 800), (800, 620))):
            band = s3d.at(s3d.tube(f"furnace_rebar_band_{i}", rd, rd - 40, 30), z=rz)
            parts.append(s3d.material(band, *REBAR))
    # arched firebox mouth: dark opening + glowing embers, recessed from the front face
    mouth = s3d.at(s3d.box("furnace_firebox_mouth", 300, 120, 340), y=-390, z=120)
    parts.append(s3d.material(mouth, *REBAR))
    embers = s3d.at(s3d.box("furnace_embers", 220, 60, 200), y=-360, z=140)
    parts.append(s3d.material(embers, *EMBER))
    return s3d.assembly("c12_scrap_furnace", *parts)

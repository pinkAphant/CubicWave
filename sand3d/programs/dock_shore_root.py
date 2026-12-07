"""C12-exact 3 x 3 m shore abutment with a flush 200 mm deck datum."""
import sand3d as s3d

STONE = ("concrete", "#77776f")
TIMBER = ("pine", "#745538")
STEEL = ("brushed_steel", "#7f8c91")

PIECE_META = {"scene_extras": {"placementClass": "c12-hybrid", "rootOnlyC12": True, "deckTopMm": 200, "waterLayout": "SO(3)"}}

def build():
    abutment = s3d.material(s3d.box("shore_abutment", 3000, 3000, 120), *STONE)
    deck = s3d.material(s3d.at(s3d.box("shore_deck", 3000, 3000, 80), z=120), *TIMBER)
    anchors = [s3d.material(s3d.at(s3d.box(f"root_anchor_{i}", 160, 160, 200), x=x, y=-1350, z=0), *STEEL) for i, x in enumerate((-1200, 1200))]
    return s3d.assembly("dock_shore_root", abutment, deck, *anchors)

if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/dock_shore_root.glb")

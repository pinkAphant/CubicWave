"""C12 accessible 3 m deck bay at first-tier height with clear turning area."""
import sand3d as s3d
from c12_bleacher_kit import build_accessible_deck, meta

PIECE_META = meta(
    accessibleDeck=True,
    deckElevationMm=450,
    clearTurningAreaMm=[1500, 1500],
    accessibleRoute="external typed route required; this bay does not claim a ramp",
)
PIECE_META["no_collider"] = ["accessible_turning_marker"]


def build():
    return build_accessible_deck()


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_bleacher_accessible_deck_3x3.glb")

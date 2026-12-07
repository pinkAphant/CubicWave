"""Flush 3000 x 6000 mm rectangular dock deck bay."""
from dock_common import deck

def build():
    return deck("dock_deck_3x6", 3000, 6000)

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/dock_deck_3x6.glb")

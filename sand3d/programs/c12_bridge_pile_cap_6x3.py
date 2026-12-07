"""6 x 3 m pier pile cap with three declared bearing plates."""
from c12_bridge_common import pile_cap

def build():
    return pile_cap()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_bridge_pile_cap_6x3.glb")

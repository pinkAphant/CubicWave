"""Vertical rubber dock bumper with two galvanized retaining bands."""
from dock_common import bumper

def build():
    return bumper()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/dock_bumper.glb")

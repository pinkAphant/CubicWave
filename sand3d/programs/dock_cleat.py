"""Galvanized mooring cleat with a bolted base and two horns."""
from dock_common import cleat

def build():
    return cleat()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/dock_cleat.glb")

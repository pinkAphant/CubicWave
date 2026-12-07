"""Eight-rung dock ladder with hooks over a flush deck edge."""
from dock_common import ladder

def build():
    return ladder()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/dock_ladder.glb")

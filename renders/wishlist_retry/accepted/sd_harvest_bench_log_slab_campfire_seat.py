"""Split-log harvest bench seated at z=0: half-round oak slab on bark cross-log cradles."""
import sand3d as s3d

OAK = ("oak", "#7A5230")
BARK = ("bark", "#523824")


def build():
    parts = []
    # Two notched bark cross-log cradles at z=0
    for i, cx in enumerate((-560, 560)):
        cradle = s3d.at(s3d.material(s3d.box(f"cradle_log_{i}", 140, 440, 260), *BARK), x=cx, z=0)
        parts.append(cradle)

    # Half-round oak slab (1580 x 440 x 220) resting on cradles at z=260
    slab = s3d.at(s3d.material(s3d.box("oak_slab", 1580, 440, 220), *OAK), z=260)
    parts.append(slab)

    return s3d.assembly("sd_harvest_bench_log_slab_campfire_seat", *parts)

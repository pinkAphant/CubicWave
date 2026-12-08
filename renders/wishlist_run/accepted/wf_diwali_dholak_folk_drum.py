"""Double-headed wooden dholak folk drum with zig-zag rope lacing."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
PARCHMENT = ("fabric", "#E8DFD0")
ROPE = ("fabric", "#C8B898")

WIDTH = 520
DEPTH = 280
HEIGHT = 290


def build():
    with s3d.facets(12):
        # Barrel-shaped oak shell (d=280, z=10..280)
        shell = s3d.at(
            s3d.material(s3d.cylinder("dholak_barrel_shell", 280, 270), *OAK),
            x=-140,
            z=10,
            ry=90,
        )

        # Left & right parchment heads (d=290, z=0..290)
        head_l = s3d.at(
            s3d.material(s3d.cylinder("dholak_head_left", 290, 10), *PARCHMENT),
            x=-260,
            z=145,
            ry=90,
        )
        head_r = s3d.at(
            s3d.material(s3d.cylinder("dholak_head_right", 290, 10), *PARCHMENT),
            x=250,
            z=145,
            ry=90,
        )

    # Zig-zag rope lacing along the barrel (spans x=-250..+250, y=-140..+140)
    ropes = []
    with s3d.facets(4):
        for i in range(6):
            t = i / 5.0
            rx = -240 + t * 480
            rope_seg = s3d.at(
                s3d.material(s3d.cylinder(f"dholak_rope_{i}", 10, 290), *ROPE),
                x=rx,
                y=-145,
                z=145,
                rx=-90,
            )
            ropes.append(rope_seg)

    return s3d.assembly("wf_diwali_dholak_folk_drum", shell, head_l, head_r, *ropes)

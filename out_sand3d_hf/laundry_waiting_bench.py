"""3-seat bolted fiberglass laundromat and clinic waiting bench seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#2C3036")
ORANGE = ("glossy_plastic", "#E08E2B")


def build():
    parts = []
    # Twin inverted-T floor legs
    for sx in (-1, 1):
        foot = s3d.at(
            s3d.material(s3d.box(f"bench_foot_{sx}", 60, 500, 40), *STEEL),
            x=sx * 560,
            y=20,
            z=0,
        )
        post = s3d.at(
            s3d.material(s3d.box(f"bench_post_{sx}", 60, 60, 280), *STEEL),
            x=sx * 560,
            y=20,
            z=40,
        )
        parts.extend([foot, post])

    # Horizontal steel beam
    beam = s3d.at(
        s3d.material(s3d.box("bench_beam", 1540, 70, 70), *STEEL),
        y=20,
        z=320,
    )
    parts.append(beam)

    # 3 sculpted mustard-orange bucket shells separated by 60 mm gaps (520 * 3 + 120 = 1680 mm)
    for i in range(3):
        cx = -580 + i * 580
        seat = s3d.at(
            s3d.material(s3d.box(f"bucket_seat_{i}", 520, 420, 40), *ORANGE),
            x=cx,
            y=-50,
            z=390,
        )
        back = s3d.at(
            s3d.material(s3d.box(f"bucket_back_{i}", 520, 40, 366), *ORANGE),
            x=cx,
            y=180,
            z=418,
            rx=-12,
        )
        lip = s3d.at(
            s3d.material(s3d.box(f"bucket_front_lip_{i}", 512, 40, 40), *ORANGE),
            x=cx,
            y=-266,
            z=374,
        )
        parts.extend([seat, back, lip])

    return s3d.assembly("laundry_waiting_bench", *parts)

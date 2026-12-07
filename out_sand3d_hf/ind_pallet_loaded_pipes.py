"""Heavy pine warehouse skid loaded with bundled steel conduit pipes."""
import sand3d as s3d

PINE = ("pine", "#BD925B")
PIPE = ("brushed_steel", "#B4BCC4")
STRAP = ("steel", "#23262B")

W = 1800
D = 1000


def build():
    parts = []

    for sy in (-1, 0, 1):
        runner = s3d.at(
            s3d.material(s3d.box(f"skid_runner_{sy}", W, 110, 126), *PINE),
            x=0,
            y=sy * (D // 2 - 55),
            z=0,
        )
        parts.append(runner)

    for i, dx in enumerate((-800, -480, -160, 160, 480, 800)):
        slat = s3d.at(
            s3d.material(s3d.box(f"skid_slat_{i}", 140, D, 26), *PINE),
            x=dx,
            y=0,
            z=124,
        )
        parts.append(slat)

    # 4 upright corner chock stakes seated on +-480 slats and cradling outer pipes
    for sx in (-1, 1):
        for sy in (-1, 1):
            stake = s3d.at(
                s3d.material(s3d.box(f"chock_stake_{sx}_{sy}", 75, 75, 610), *PINE),
                x=sx * 480,
                y=sy * 255,
                z=130,
            )
            parts.append(stake)

    # Hexagonal bundle of 9 hollow galvanized steel pipes (spaced cleanly)
    pipe_centers = [
        (-168, 203),
        (-56, 203),
        (56, 203),
        (168, 203),
        (-112, 313),
        (0, 313),
        (112, 313),
        (-56, 423),
        (56, 423),
    ]
    with s3d.facets(10):
        for i, (py, pz) in enumerate(pipe_centers):
            pipe = s3d.at(
                s3d.material(s3d.tube(f"conduit_pipe_{i}", 110, 78, 1760), *PIPE),
                x=-880,
                y=py,
                z=pz,
                ry=90,
            )
            parts.append(pipe)

    # Twin dark-steel strapping bands tying all 9 pipes and skid together
    for bx in (-420, 420):
        strap_top = s3d.at(
            s3d.material(s3d.box(f"strap_top_{bx}", 22, 240, 16), *STRAP),
            x=bx,
            y=0,
            z=466,
        )
        strap_mid = s3d.at(
            s3d.material(s3d.box(f"strap_mid_{bx}", 22, 350, 16), *STRAP),
            x=bx,
            y=0,
            z=356,
        )
        strap_low = s3d.at(
            s3d.material(s3d.box(f"strap_low_{bx}", 22, 456, 16), *STRAP),
            x=bx,
            y=0,
            z=246,
        )
        parts.extend([strap_top, strap_mid, strap_low])
        for sy in (-1, 1):
            strap_side = s3d.at(
                s3d.material(s3d.box(f"strap_side_{bx}_{sy}", 22, 14, 330), *STRAP),
                x=bx,
                y=sy * 222,
                z=146,
            )
            parts.append(strap_side)

    return s3d.assembly("ind_pallet_loaded_pipes", *parts)

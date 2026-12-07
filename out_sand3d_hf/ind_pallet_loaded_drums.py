"""Heavy pine warehouse pallet carrying four strapped 55-gallon steel drums."""
import sand3d as s3d

PINE = ("pine", "#BD925B")
COBALT = ("painted_metal", "#22559C")
CRIMSON = ("painted_metal", "#B82C26")
OLIVE = ("painted_metal", "#4A5E36")
STRAP = ("steel", "#22252A")

PW = 1200
PD = 1200


def build():
    parts = []

    # Reinforced slatted pine pallet base (z = 0 .. 150)
    for sy in (-1, 0, 1):
        runner = s3d.at(
            s3d.material(s3d.box(f"pallet_runner_{sy}", PW, 110, 126), *PINE),
            x=0,
            y=sy * (PD // 2 - 55),
            z=0,
        )
        parts.append(runner)

    for i, dy in enumerate((-530, -320, -110, 110, 320, 530)):
        slat = s3d.at(
            s3d.material(s3d.box(f"pallet_slat_{i}", PW, 130, 26), *PINE),
            x=0,
            y=dy,
            z=124,
        )
        parts.append(slat)

    # 4 ribbed 55-gallon drums (d=560, h=880, facets(12))
    drum_specs = (
        (-285, -285, COBALT),
        (285, -285, CRIMSON),
        (-285, 285, OLIVE),
        (285, 285, COBALT),
    )
    with s3d.facets(12):
        for i, (dx, dy, mat) in enumerate(drum_specs):
            drum = s3d.at(
                s3d.material(s3d.cylinder(f"drum_{i}", 560, 880), *mat),
                x=dx,
                y=dy,
                z=148,
            )
            parts.append(drum)
            for rz in (430, 720):
                rib = s3d.at(
                    s3d.material(s3d.cylinder(f"drum_rib_{i}_{rz}", 572, 22), *mat),
                    x=dx,
                    y=dy,
                    z=rz,
                )
                parts.append(rib)

    with s3d.facets(6):
        for i, (dx, dy, _) in enumerate(drum_specs):
            bung = s3d.at(
                s3d.material(s3d.cylinder(f"bung_plug_{i}", 42, 16), *STRAP),
                x=dx + 140,
                y=dy,
                z=1024,
            )
            parts.append(bung)

    # Black steel tension bands lashing the 4 drums together
    for bz in (480, 760):
        for sy in (-1, 1):
            band_x = s3d.at(
                s3d.material(s3d.box(f"tension_band_x_{bz}_{sy}", 1150, 12, 24), *STRAP),
                x=0,
                y=sy * 566,
                z=bz,
            )
            parts.append(band_x)
        for sx in (-1, 1):
            band_y = s3d.at(
                s3d.material(s3d.box(f"tension_band_y_{bz}_{sx}", 12, 1144, 24), *STRAP),
                x=sx * 568,
                y=0,
                z=bz,
            )
            parts.append(band_y)

    return s3d.assembly("ind_pallet_loaded_drums", *parts)

"""Twin-turbocharger exhaust manifold assembly with twin snail-scroll housings."""
import sand3d as s3d

STEEL = ("steel", "#6E5848")
ALU = ("aluminium", "#C8D0D6")
BLUE = ("painted_metal", "#2E5896")


def build():
    parts = []
    # Central steel exhaust collector plenum at z=0
    parts.append(s3d.at(s3d.material(s3d.box("collector_plenum", 220, 220, 180), *STEEL), z=0))

    # 4 tubular steel headers feeding twin snail-scroll aluminium compressor housings
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"header_pipe_{sx}_{sy}", 48, 240), *STEEL),
                        x=sx * 100,
                        y=sy * 60,
                        z=90,
                        ry=sx * 68,
                    )
                )
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"snail_scroll_{sx}", 220, 140), *ALU),
                    x=sx * 240,
                    y=0,
                    z=120,
                    ry=90,
                )
            )
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"wastegate_{sx}", 110, 90), *BLUE),
                    x=sx * 260,
                    y=0,
                    z=280,
                )
            )

    return s3d.assembly("part_twin_turbo_kit_manifold", *parts)

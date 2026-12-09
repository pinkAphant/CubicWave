"""Cross-drilled ventilated brake rotor with 6-piston radial caliper."""
import sand3d as s3d

STEEL = ("steel", "#9AA2AA")
ALU = ("aluminium", "#32363C")
CALIPER = ("painted_metal", "#C82824")


def build():
    with s3d.facets(14):
        # Ventilated steel disc (d=380, inner/outer rings + 18 cooling vanes)
        inner_ring = s3d.at(
            s3d.material(s3d.tube("disc_inner_ring", 220, 120, 24), *STEEL),
            z=0,
        )
        outer_ring = s3d.at(
            s3d.material(s3d.tube("disc_outer_ring", 380, 320, 24), *STEEL),
            z=0,
        )
        parts = [inner_ring, outer_ring]
        for i in range(18):
            vane = s3d.at(
                s3d.material(s3d.box(f"cooling_vane_{i}", 12, 104, 20), *STEEL),
                x=0,
                y=134,
                z=2,
                rz=i * 20,
            )
            parts.append(vane)

        # Aluminium top hat + center bore
        hat = s3d.at(
            s3d.material(s3d.tube("alu_hat", 220, 120, 36), *ALU),
            z=24,
        )
        parts.append(hat)

        # 6-piston radial caliper straddling the outer edge (x=+140)
        caliper_body = s3d.at(
            s3d.material(s3d.box("caliper_body", 60, 140, 110), *CALIPER),
            x=110,
            z=12,
        )
        parts.append(caliper_body)
        for i, cy in enumerate((-48, 0, 48)):
            piston = s3d.at(
                s3d.material(s3d.cylinder(f"caliper_piston_{i}", 36, 24), *CALIPER),
                x=116,
                y=cy,
                z=67,
                ry=90,
            )
            parts.append(piston)

    return s3d.assembly("part_drilled_brake_rotor_caliper", *parts)

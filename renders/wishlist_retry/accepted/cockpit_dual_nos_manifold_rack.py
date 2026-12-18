"""Twin-bottle nitrous oxide trunk rack with braided steel Y-lines."""
import sand3d as s3d

BLUE = ("painted_metal", "#265896")
STEEL = ("steel", "#2C3034")
CHROME = ("chrome", "#D2D8DE")
BRASS = ("brass", "#C99A3B")


def build():
    parts = []
    # Steel cradle base seated at z=0
    base_plate = s3d.at(
        s3d.material(s3d.box("rack_base_plate", 440, 260, 16), *STEEL),
        z=0,
    )
    parts.append(base_plate)

    with s3d.facets(12):
        for side, bx in [("left", -110), ("right", 110)]:
            bottle = s3d.at(
                s3d.material(s3d.cylinder(f"nos_bottle_{side}", 140, 420), *BLUE),
                x=bx,
                y=0,
                z=16,
            )
            valve = s3d.at(
                s3d.material(s3d.cylinder(f"nos_valve_{side}", 44, 120), *BRASS),
                x=bx,
                y=0,
                z=436,
            )
            parts.extend([bottle, valve])

            # Steel cradle clamp band around each bottle
            clamp = s3d.at(
                s3d.material(s3d.box(f"clamp_{side}", 160, 160, 24), *STEEL),
                x=bx,
                y=0,
                z=220,
            )
            parts.append(clamp)

    # Braided steel Y-lines connecting both valves to center manifold
    with s3d.facets(8):
        for side, bx in [("left", -110), ("right", 110)]:
            line = s3d.wire(
                f"braided_yline_{side}",
                [(bx, 0, 520), (bx // 2, 0, 540), (0, 0, 550)],
                16,
            )
            parts.append(s3d.material(line, *CHROME))

    manifold = s3d.at(
        s3d.material(s3d.box("center_manifold", 56, 56, 40), *BRASS),
        x=0,
        y=0,
        z=540,
    )
    parts.append(manifold)

    return s3d.assembly("cockpit_dual_nos_manifold_rack", *parts)

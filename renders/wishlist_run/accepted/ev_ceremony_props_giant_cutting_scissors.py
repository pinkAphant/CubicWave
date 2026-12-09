"""Oversized 980 mm ceremonial ribbon-cutting scissors with brass blades and red looped handles."""
import sand3d as s3d

BRASS = ("brass", "#E8C038")
RED = ("painted_metal", "#C82820")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Twin crossed scissor blades seated at z=0
    with s3d.facets(8):
        for side, sx in [("left", -1), ("right", 1)]:
            blade = s3d.at(
                s3d.material(s3d.wedge(f"scissor_blade_{side}", 42, 14, 420, top=4), *BRASS),
                x=sx * 22,
                y=0,
                z=0,
                rz=sx * 4,
            )
            parts.append(blade)

            # Pivot rivet
            rivet = s3d.at(
                s3d.material(s3d.cylinder(f"scissor_rivet_{side}", 28, 24), *STEEL),
                x=sx * 18,
                y=-12,
                z=210,
                rx=90,
            )
            parts.append(rivet)

            # Sweeping looped handle arm rising to z=420
            arm = s3d.at(
                s3d.material(s3d.box(f"scissor_handle_arm_{side}", 22, 16, 190), *RED),
                x=sx * 48,
                y=0,
                z=230,
                ry=sx * 14,
            )
            parts.append(arm)

            # Loop handle ring at top (z=420)
            loop = s3d.at(
                s3d.material(s3d.torus(f"scissor_handle_loop_{side}", 110, 22), *RED),
                x=sx * 82,
                y=0,
                z=365,
                rx=90,
            )
            parts.append(loop)

    return s3d.assembly("ev_ceremony_props_giant_cutting_scissors", *parts)

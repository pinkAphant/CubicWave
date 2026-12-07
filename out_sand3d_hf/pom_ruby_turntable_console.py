"""Mid-century walnut and crimson-lacquer turntable console with recessed platter well, brass tonearm, and hinged acrylic dust cover."""
import sand3d as s3d

WALNUT = ("walnut", "#5C3721")
CRIMSON = ("painted_metal", "#8B1A2E")
BRASS = ("brass", "#D6A74A")
RUBBER = ("rubber", "#222428")
GLASS = ("glass", "#E2ECEF")

WIDTH = 620
DEPTH = 440
HEIGHT = 760


def build():
    parts = []
    # Four tapered mid-century walnut legs (46 x 46 x 460) at z=0..460
    with s3d.facets(8):
        for lx in (-260, 260):
            for ly in (-170, 170):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"console_leg_{lx}_{fy_tag(ly)}", 46, 460), *WALNUT),
                        x=lx,
                        y=ly,
                        z=0,
                    )
                )

    # Walnut plinth body at z=460..610
    plinth = s3d.at(
        s3d.material(s3d.box("turntable_plinth", WIDTH, DEPTH, 150), *WALNUT),
        z=460,
    )
    parts.append(plinth)

    # Crimson lacquer motor deck plate on top of plinth at z=610..626
    parts.append(
        s3d.at(
            s3d.material(s3d.box("crimson_deck_plate", WIDTH - 40, DEPTH - 40, 16), *CRIMSON),
            z=610,
        )
    )

    # Turntable platter, rubber mat, spindle, and brass tonearm
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("turntable_platter", 300, 24), *BRASS),
                x=-80,
                y=0,
                z=626,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("vinyl_mat", 284, 10), *RUBBER),
                x=-80,
                y=0,
                z=650,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("spindle_cap", 20, 22), *BRASS),
                x=-80,
                y=0,
                z=660,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("tonearm_gimbal", 54, 56), *BRASS),
                x=180,
                y=110,
                z=626,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.box("tonearm_wand", 14, 210, 14), *BRASS),
                x=180,
                y=15,
                z=660,
            )
        )

    # Hinged translucent dust cover lid at z=602..756
    lid_outer = s3d.at(
        s3d.material(s3d.box("dust_cover_glass", WIDTH - 16, DEPTH - 16, 154), *GLASS),
        z=602,
    )
    lid_cut = s3d.at(
        s3d.box("dust_cover_cavity", WIDTH - 36, DEPTH - 36, 146),
        z=592,
    )
    lid = s3d.cut(lid_outer, lid_cut)
    lid_trim = s3d.at(
        s3d.material(s3d.box("lid_brass_lip", 120, 16, 16), *BRASS),
        x=0,
        y=-((DEPTH - 16) // 2 + 8),
        z=648,
    )
    lid_grp = s3d.group("dust_cover_grp", lid, lid_trim)
    parts.append(
        s3d.joint(
            "dust_cover_hinge",
            lid_grp,
            on=s3d.bbox(plinth, "+Y+Z"),
            kind="revolute",
            axis="X",
            range=(0, 85),
        )
    )

    return s3d.assembly("pom_ruby_turntable_console", *parts)


def fy_tag(ly):
    return "n" if ly < 0 else "p"

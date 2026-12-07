"""3 m corporate boardroom conference table seated at z=0."""
import sand3d as s3d

STEEL = ("brushed_steel", "#4A5058")
WALNUT = ("walnut", "#5A3922")
HATCH = ("brushed_steel", "#A8B0B8")
SOCKET = ("plastic", "#23262A")


def build():
    # Twin recessed brushed_steel slab pedestals
    ped_l = s3d.at(
        s3d.material(s3d.box("pedestal_left", 160, 700, 712), *STEEL),
        x=-920,
        z=0,
    )
    ped_r = s3d.at(
        s3d.material(s3d.box("pedestal_right", 160, 700, 712), *STEEL),
        x=920,
        z=0,
    )

    # Concealed under-top modesty beam
    beam = s3d.at(
        s3d.material(s3d.box("modesty_beam", 1680, 60, 160), *STEEL),
        z=552,
    )

    # Thick chamfered walnut boat-shaped tabletop (3000 x 1200 x 44 at z=712..756) with central power/data well
    top_profile = s3d.rect(3000, 1200, chamfer=140)
    top_raw = s3d.at(
        s3d.material(s3d.extrude("walnut_tabletop", top_profile, 44), *WALNUT),
        z=712,
    )
    well_cut = s3d.at(
        s3d.box("power_well_cut", 600, 220, 34),
        z=724,
    )
    tabletop = s3d.cut(top_raw, well_cut)

    # Socket blocks rising cleanly inside power well (z=724..758)
    sockets = s3d.at(
        s3d.material(s3d.box("power_socket_strip", 540, 160, 34), *SOCKET),
        z=724,
    )

    # Hinged brushed_steel cable hatch (top at z=760)
    hatch = s3d.at(
        s3d.material(s3d.box("cable_hatch_lid", 592, 212, 12), *HATCH),
        z=748,
    )
    hinge = s3d.joint(
        "cable_hatch_hinge",
        hatch,
        on=s3d.bbox(tabletop, "+Y"),
        kind="revolute",
        axis="X",
        range=(0, 95),
    )

    return s3d.assembly(
        "office_conference_table",
        ped_l,
        ped_r,
        beam,
        tabletop,
        sockets,
        hinge,
    )

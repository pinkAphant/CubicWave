"""Corporate mailroom 16-cubby pigeonhole sorting counter seated at z=0."""
import sand3d as s3d

PUTTY = ("painted_metal", "#889098")
BIRCH = ("birch", "#D8BE94")
OAK = ("oak", "#B6864E")
STEEL = ("brushed_steel", "#C4C9CF")
MANILA = ("fabric", "#E2C98A")


def build():
    # Hollowed lower steel console (z=0..860)
    outer = s3d.at(
        s3d.material(s3d.box("lower_console", 1480, 620, 860), *PUTTY),
        y=18,
        z=0,
    )
    cavity = s3d.at(
        s3d.box("console_cavity", 1380, 540, 760),
        y=-32,
        z=50,
    )
    console = s3d.cut(outer, cavity)

    # Twin hinged doors
    dl_panel = s3d.at(s3d.material(s3d.box("mail_door_l_panel", 720, 20, 780), *PUTTY), x=-365, y=-302, z=40)
    dl_pull = s3d.at(s3d.material(s3d.box("mail_door_l_pull", 16, 20, 140), *STEEL), x=-45, y=-318, z=620)
    hinge_l = s3d.joint(
        "mail_door_l",
        s3d.group("mail_door_l_grp", dl_panel, dl_pull),
        on=s3d.bbox(console, "-X-Y-Z"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )

    dr_panel = s3d.at(s3d.material(s3d.box("mail_door_r_panel", 720, 20, 780), *PUTTY), x=365, y=-302, z=40)
    dr_pull = s3d.at(s3d.material(s3d.box("mail_door_r_pull", 16, 20, 140), *STEEL), x=45, y=-318, z=620)
    hinge_r = s3d.joint(
        "mail_door_r",
        s3d.group("mail_door_r_grp", dr_panel, dr_pull),
        on=s3d.bbox(console, "+X-Y-Z"),
        kind="revolute",
        axis="Z",
        range=(0, 105),
    )

    # Birch worktop ledge (1500 x 660 x 40 at z=860..900)
    worktop = s3d.at(
        s3d.material(s3d.box("birch_worktop", 1500, 660, 40), *BIRCH),
        z=860,
    )

    # 4x4 open oak pigeonhole sorter hutch (z=900..1680)
    hutch_parts = []
    # Back panel
    hutch_parts.append(s3d.at(s3d.material(s3d.box("hutch_back", 1480, 20, 780), *OAK), y=310, z=900))
    # 5 vertical dividers (2 outer + 3 inner)
    for i in range(5):
        vx = -730 + i * 365
        hutch_parts.append(s3d.at(s3d.material(s3d.box(f"hutch_vert_{i}", 20, 340, 780), *OAK), x=vx, y=130, z=900))
    # 5 horizontal shelves (bottom + 3 inner + top)
    for j in range(5):
        sz = 900 + j * 190
        hutch_parts.append(s3d.at(s3d.material(s3d.box(f"hutch_shelf_{j}", 1440, 340, 20), *OAK), y=130, z=sz))

    # Manila envelope & parcel bundles stocked inside cubbies
    for i, cx in enumerate((-548, -182, 182, 548)):
        for j, cz in enumerate((920, 1110, 1300, 1490)):
            if (i + j) % 2 == 0:
                hutch_parts.append(
                    s3d.at(
                        s3d.material(s3d.box(f"mail_bundle_{i}_{j}", 220, 220, 56), *MANILA),
                        x=cx,
                        y=120,
                        z=cz,
                    )
                )

    return s3d.assembly(
        "office_mail_sorter_table",
        console,
        hinge_l,
        hinge_r,
        worktop,
        *hutch_parts,
    )

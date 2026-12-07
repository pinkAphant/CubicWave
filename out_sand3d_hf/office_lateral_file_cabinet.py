"""Wide 3-drawer putty-grey steel lateral office file cabinet seated at z=0."""
import sand3d as s3d

PUTTY = ("painted_metal", "#B4B8B0")
PULL = ("plastic", "#2B2E33")
BRASS = ("brass", "#D8A84E")
INNER = ("steel", "#525860")


def _drawer(prefix, z_bot, parent_carcass, joint_name):
    box = s3d.at(
        s3d.material(s3d.box(f"{prefix}_box", 810, 380, 240), *INNER),
        y=10,
        z=z_bot + 16,
    )
    front = s3d.at(
        s3d.material(s3d.box(f"{prefix}_front", 870, 20, 286), *PUTTY),
        y=-224,
        z=z_bot,
    )
    pull = s3d.at(
        s3d.material(s3d.box(f"{prefix}_pull", 680, 14, 28), *PULL),
        y=-232,
        z=z_bot + 236,
    )
    label = s3d.at(
        s3d.material(s3d.box(f"{prefix}_label", 110, 12, 42), *BRASS),
        y=-234,
        z=z_bot + 150,
    )
    grp = s3d.group(f"{prefix}_group", box, front, pull, label)
    return s3d.joint(
        joint_name,
        grp,
        on=s3d.bbox(parent_carcass, "-Y-Z"),
        kind="prismatic",
        axis="-Y",
        range=(0, 340),
    )


def build():
    # Outer steel carcass (920 x 460 x 1040) hollowed from front
    outer = s3d.at(
        s3d.material(s3d.box("file_cabinet_carcass", 920, 460, 1040), *PUTTY),
        y=10,
        z=0,
    )
    cavity = s3d.at(
        s3d.box("cabinet_cavity", 840, 400, 940),
        y=-30,
        z=50,
    )
    carcass = s3d.cut(outer, cavity)

    d_bot = _drawer("drawer_bot", 60, carcass, "lat_drawer_bot")
    d_mid = _drawer("drawer_mid", 364, carcass, "lat_drawer_mid")
    d_top = _drawer("drawer_top", 668, carcass, "lat_drawer_top")

    return s3d.assembly(
        "office_lateral_file_cabinet",
        carcass,
        d_bot,
        d_mid,
        d_top,
    )

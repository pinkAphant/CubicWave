"""Stylized nautical/wasteland pneumatic harpoon launcher game prop with rope winch."""
import sand3d as s3d

WALNUT = ("walnut", "#6E4326")
BRASS = ("brass", "#C99A3B")
STEEL = ("steel", "#343B42")
CHROME = ("chrome", "#BCC6D0")
ROPE = ("fabric", "#C9B382")
RUBBER = ("rubber", "#1E2226")


def build():
    parts = []

    # Stock buttpad + walnut stock & pistol grip seated squarely at z=0
    buttpad = s3d.at(
        s3d.material(s3d.box("harpoon_buttpad", 40, 22, 114), *RUBBER),
        y=340,
        z=0,
    )
    stock = s3d.at(
        s3d.material(s3d.box("harpoon_stock", 38, 210, 82), *WALNUT),
        y=226,
        z=20,
        rx=6,
    )
    grip_base = s3d.at(
        s3d.material(s3d.box("harpoon_grip_base", 32, 42, 12), *BRASS),
        y=82,
        z=0,
    )
    grip = s3d.at(
        s3d.material(s3d.box("harpoon_grip", 30, 38, 92), *WALNUT),
        y=78,
        z=10,
        rx=-14,
    )
    trigger = s3d.at(
        s3d.material(s3d.box("harpoon_trigger", 8, 12, 22), *BRASS),
        y=42,
        z=76,
        rx=16,
    )
    parts.extend([buttpad, stock, grip_base, grip, trigger])

    # Weathered brass & steel receiver + long slotted harpoon guide rail barrel
    receiver = s3d.at(
        s3d.material(s3d.box("harpoon_receiver", 48, 168, 56), *BRASS),
        y=24,
        z=96,
    )
    guide_rail = s3d.at(
        s3d.material(s3d.box("harpoon_guide_rail", 38, 430, 36), *STEEL),
        y=-268,
        z=108,
    )
    muzzle_fork = s3d.at(
        s3d.material(s3d.box("harpoon_muzzle_fork", 88, 34, 46), *BRASS),
        y=-468,
        z=104,
    )
    # Twin tension band pegs on sides of muzzle fork
    for side, sx in (("l", -54), ("r", 54)):
        peg = s3d.at(
            s3d.material(s3d.box(f"harpoon_band_peg_{side}", 24, 18, 18), *RUBBER),
            x=sx,
            y=-468,
            z=120,
        )
        parts.append(peg)
    parts.extend([receiver, guide_rail, muzzle_fork])

    # Underside coiled-rope winch drum on revolute joint
    winch_bracket = s3d.at(
        s3d.material(s3d.box("harpoon_winch_bracket", 74, 62, 44), *BRASS),
        y=-220,
        z=66,
    )
    with s3d.facets(10):
        winch_spool = s3d.at(
            s3d.material(s3d.cylinder("harpoon_rope_spool", 64, 54), *ROPE),
            x=-27,
            y=-220,
            z=68,
            ry=90,
        )
        winch_flange_l = s3d.at(
            s3d.material(s3d.cylinder("harpoon_winch_flange_l", 78, 8), *STEEL),
            x=-33,
            y=-220,
            z=68,
            ry=90,
        )
        winch_flange_r = s3d.at(
            s3d.material(s3d.cylinder("harpoon_winch_flange_r", 78, 8), *STEEL),
            x=25,
            y=-220,
            z=68,
            ry=90,
        )
    winch_group = s3d.group("harpoon_winch_group", winch_spool, winch_flange_l, winch_flange_r)
    parts.append(winch_bracket)
    parts.append(
        s3d.joint(
            "winch_spin",
            winch_group,
            on=s3d.bbox(winch_bracket, "-Z"),
            kind="revolute",
            axis="+X",
            range=(0, 360),
        )
    )

    # Barbed chrome steel harpoon spear loaded along guide rail on prismatic joint
    with s3d.facets(8):
        shaft = s3d.at(
            s3d.material(s3d.cylinder("harpoon_spear_shaft", 16, 470), *CHROME),
            y=-160,
            z=148,
            rx=90,
        )
        head = s3d.at(
            s3d.material(s3d.cone("harpoon_spear_tip", 28, 76, d2=4), *CHROME),
            y=-628,
            z=148,
            rx=90,
        )
    barb_l = s3d.at(
        s3d.material(s3d.wedge("harpoon_barb_l", 10, 44, 24), *STEEL),
        x=-16,
        y=-608,
        z=136,
        rz=-16,
    )
    barb_r = s3d.at(
        s3d.material(s3d.wedge("harpoon_barb_r", 10, 44, 24), *STEEL),
        x=16,
        y=-608,
        z=136,
        rz=16,
    )
    spear_group = s3d.group("harpoon_spear_group", shaft, head, barb_l, barb_r)
    parts.append(
        s3d.joint(
            "spear_slide",
            spear_group,
            on=s3d.bbox(muzzle_fork, "-Y"),
            kind="prismatic",
            axis="-Y",
            range=(0, 180),
        )
    )

    return s3d.assembly("armory_harpoon_launcher", *parts)

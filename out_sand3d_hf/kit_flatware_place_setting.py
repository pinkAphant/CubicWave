"""Complete single-seat dining place setting cluster (440x310x38mm)."""
import sand3d as s3d

PLACEMAT_MAT = ("fabric", "#C8B79E")
PLATE_MAT = ("ceramic", "#F5F1E8")
STEEL_MAT = ("brushed_steel", "#D0D5DB")
NAVY_MAT = ("fabric", "#2C4364")


def build():
    placemat = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("woven_placemat", 440, 310, 10), 2), *PLACEMAT_MAT),
        x=0,
        y=0,
        z=0,
    )

    # Centered 260mm cream ceramic dinner plate seated at z=10, top z=38
    with s3d.facets(16):
        plate_outer = s3d.cone("dinner_plate_outer", 180, 28, d2=260)
        plate_cut = s3d.at(s3d.cone("dinner_plate_cut", 150, 18, d2=232), x=0, y=0, z=12)
        plate = s3d.at(s3d.material(s3d.cut(plate_outer, plate_cut), *PLATE_MAT), x=0, y=0, z=10)

    # Folded navy napkin tucked beside the fork on the left
    napkin = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("folded_napkin", 56, 210, 14), 3), *NAVY_MAT),
        x=-185,
        y=0,
        z=10,
    )

    # Chunky brushed_steel fork on the left (x=-145)
    fork_handle = s3d.at(
        s3d.material(s3d.box("fork_handle", 14, 120, 10), *STEEL_MAT),
        x=-145,
        y=-35,
        z=10,
    )
    fork_head = s3d.at(
        s3d.material(s3d.box("fork_head", 22, 56, 10), *STEEL_MAT),
        x=-145,
        y=50,
        z=10,
    )

    # Butter knife on the right (x=+152)
    knife_handle = s3d.at(
        s3d.material(s3d.box("knife_handle", 14, 100, 10), *STEEL_MAT),
        x=152,
        y=-45,
        z=10,
    )
    knife_blade = s3d.at(
        s3d.material(s3d.box("knife_blade", 18, 95, 10), *STEEL_MAT),
        x=152,
        y=50,
        z=10,
    )

    # Soup spoon on the far right (x=+188)
    spoon_handle = s3d.at(
        s3d.material(s3d.box("spoon_handle", 14, 125, 10), *STEEL_MAT),
        x=188,
        y=-30,
        z=10,
    )
    with s3d.facets(10):
        spoon_bowl = s3d.at(
            s3d.material(s3d.cylinder("spoon_bowl", 34, 10), *STEEL_MAT),
            x=188,
            y=50,
            z=10,
        )

    return s3d.assembly(
        "kit_flatware_place_setting",
        placemat,
        plate,
        napkin,
        fork_handle,
        fork_head,
        knife_handle,
        knife_blade,
        spoon_handle,
        spoon_bowl,
    )

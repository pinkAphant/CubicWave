"""blind_roman_pleated_1200 — soft-fold pleated fabric Roman shade.

1200x75x1440mm, window back at +Y, front at -Y. Top fabric-wrapped mounting bar
(1200x55x50mm at z=1390..1440, fabric #C7B9A5); moving cascaded Roman shade body built from 7
overlapping horizontal gently-bellied pleated fabric folds (1200x40x200mm per tier, 14mm
thickness, fabric #D6C9B5) raising vertically via s3d.joint('shade_raise', roman_folds,
kind='prismatic', axis='Z', range=(0, 1120)).
"""
import sand3d as s3d

W, T, H = 1200, 75, 1440
MOUNT = ("fabric", "#C7B9A5")
FABRIC = ("fabric", "#D6C9B5")

PIECE_META = {
    "mass_kg": {"shade_raise": 11.0},
}


def build():
    mount = s3d.material(
        s3d.at(s3d.box("mount_bar", W, 55, 50), y=+10, z=H - 50), *MOUNT
    )

    folds = []
    for i in range(7):
        z0 = i * 200
        fold = s3d.material(
            s3d.at(s3d.box("pleated_fold", W - 20, 40, 170), y=-8, z=z0 + 30),
            *FABRIC,
        )
        fold = s3d.chamfer(fold, 5, edges="all")
        header = s3d.material(
            s3d.at(s3d.box("fold_skirt", W - 20, 14, 40), y=-30, z=z0),
            *FABRIC,
        )
        folds.extend([fold, header])
    roman_folds = s3d.group("roman_folds", *folds)
    s3d.joint(
        "shade_raise",
        roman_folds,
        on=s3d.bbox(mount, "-Z"),
        kind="prismatic",
        axis="Z",
        range=(0, 1120),
    )

    return s3d.assembly("blind_roman_pleated_1200", mount, roman_folds)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/blind_roman_pleated_1200.glb")

"""Low-profile thick-foam resort pool deck mat-lounger (820x1980x580mm)."""
import sand3d as s3d

FRAME = ("aluminium", "#48CAE4")
PAD = ("fabric", "#FFFFFF")
ACC = ("painted_metal", "#FF6B6B")
RUBBER = ("rubber", "#22262C")


def build():
    parts = []
    # Thick-foam low-profile resort pool mat-lounger with wedge backrest
    parts.append(s3d.material(s3d.box("base_pad_1", 820, 1980, 180), *FRAME))
    parts.append(s3d.at(s3d.material(s3d.box("back_wedge_2", 800, 620, 160), *FRAME), y=620, z=260, rx=-34))
    parts.append(s3d.at(s3d.material(s3d.box("headrest_3", 520, 180, 90), *ACC), y=780, z=480, rx=-34))
    return s3d.assembly("pool_lounger_foam_mat", *parts)

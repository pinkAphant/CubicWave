"""Traditional tea-house bench draped in scarlet felt seated at z=0: pine slatted bench covered by a tailored mosen cloth."""
import sand3d as s3d

PINE = ("pine", "#A67646")
SCARLET = ("fabric", "#C91D1D")
GOLD = ("fabric", "#E0B43E")


def build():
    parts = []
    # Four pine legs (1450 x 480 x 440)
    for sx in (-665, 665):
        for sy in (-180, 180):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 340), *PINE), x=sx, y=sy, z=0))
    # Pine slatted seat frame
    parts.append(s3d.at(s3d.material(s3d.box("seat_frame", 1450, 480, 44), *PINE), z=340))
    # Tailored scarlet mosen cloth drape over seat
    parts.append(s3d.at(s3d.material(s3d.box("scarlet_drape", 1430, 460, 56), *SCARLET), z=384))
    # Gold hem trim along front edge
    parts.append(s3d.at(s3d.material(s3d.box("gold_hem", 1430, 16, 24), *GOLD), y=-232, z=384))
    return s3d.assembly("wf_jp_ochaya_red_bench", *parts)

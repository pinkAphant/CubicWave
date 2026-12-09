"""1980s hi-fi dual cassette tape deck with twin glass wells and VU meter."""
import sand3d as s3d

STEEL = ("brushed_steel", "#2C3036")
GLASS = ("glass", "#DCEEF4")
VU = ("light", "#38E89E")
KEY = ("plastic", "#1E2024")
CHROME = ("chrome", "#D0D6DC")

W, D, H = 430, 280, 135


def build():
    parts = []
    # Main brushed steel chassis (430 x 280 x 135)
    chassis = s3d.at(s3d.material(s3d.box("deck_chassis", W, D, H), *STEEL), z=0)
    parts.append(chassis)

    # Twin recessed glass cassette wells on front face (y = -140)
    for side, wx in [("left", -105), ("right", 105)]:
        well_frame = s3d.at(
            s3d.material(s3d.box(f"cassette_well_frame_{side}", 160, 14, 104), *KEY),
            x=wx,
            y=-142,
            z=18,
        )
        well_glass = s3d.at(
            s3d.material(s3d.box(f"cassette_well_glass_{side}", 144, 10, 88), *GLASS),
            x=wx,
            y=-146,
            z=26,
        )
        parts.extend([well_frame, well_glass])

    # Center peak VU meter bar + transport keys
    vu_bar = s3d.at(
        s3d.material(s3d.box("peak_vu_meter", 44, 12, 22), *VU),
        x=0,
        y=-144,
        z=96,
    )
    parts.append(vu_bar)

    for i in range(4):
        key = s3d.at(
            s3d.material(s3d.box(f"transport_key_{i}", 22, 12, 16), *CHROME),
            x=-36 + i * 24,
            y=-144,
            z=24,
        )
        parts.append(key)

    return s3d.assembly("hobby_cassette_deck_dual_hifi", *parts)

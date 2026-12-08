"""Retro red enameled stovetop whistling tea kettle with chrome spout and arched handle."""
import sand3d as s3d

CERAMIC_RED = ("ceramic", "#C92424")
CHROME = ("chrome", "#DCE2E8")
HANDLE_BLK = ("plastic", "#1E2024")


def build():
    parts = []
    with s3d.facets(12):
        # Flared ceramic foot ring seated at z=0
        foot = s3d.at(
            s3d.material(s3d.cone("kettle_foot_ring", 148, 24, d2=176), *CERAMIC_RED),
            z=0,
        )
        # Bulbous domed enameled kettle body
        body = s3d.at(
            s3d.material(s3d.sphere("kettle_body", 204), *CERAMIC_RED),
            z=18,
        )
        # Chrome flip-up spout whistle on +X
        spout = s3d.at(
            s3d.material(s3d.cone("chrome_spout", 44, 96, d2=22), *CHROME),
            x=82,
            z=108,
            ry=42,
        )
        whistle = s3d.at(
            s3d.material(s3d.box("spout_whistle", 26, 26, 26), *CHROME),
            x=148,
            z=168,
        )
        # Arched black plastic carry handle on top
        handle = s3d.at(
            s3d.material(s3d.box("carry_handle", 156, 22, 22), *HANDLE_BLK),
            z=208,
        )
        parts.extend([foot, body, spout, whistle, handle])

        # Handle side posts connecting body to arched handle
        for side, sx in [("left", -68), ("right", 68)]:
            post = s3d.at(
                s3d.material(s3d.box(f"handle_post_{side}", 20, 22, 48), *HANDLE_BLK),
                x=sx,
                z=168,
            )
            parts.append(post)

    return s3d.assembly("food_tea_kettle_whistling_enamel", *parts)

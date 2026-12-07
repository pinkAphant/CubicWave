"""bathroom_scale_analog_dial — 310x310x56 mm retro mechanical dial scale, dial at top."""
import sand3d as s3d

BODY = ("painted_metal", "#E7E5DE")
PAD = ("rubber", "#363A40")
CHROME = ("chrome", "#CFD6DD")
GLASS = ("glass", "#DCE8EE")
WHITE = ("plastic", "#F4F4F0")
RED = ("painted_metal", "#C23B2E")


def build():
    parts = []
    # four 10 mm rubber feet
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.material(
                s3d.at(s3d.box("rubber_foot", 44, 44, 10), x=sx * 128, y=sy * 128, z=0), *PAD))
    # beveled painted-metal body casing
    body = s3d.at(s3d.material(
        s3d.box("scale_body", 310, 310, 40), *BODY), z=10)
    parts.append(body)
    # twin ribbed charcoal non-slip foot pads on the deck
    for sy, tag in ((-1, "f"), (1, "b")):
        pad = s3d.at(s3d.material(
            s3d.box(f"deck_pad_{tag}", 130, 96, 10), *PAD), y=sy * 88, z=42)
        parts.append(pad)

    # recessed chrome-bezel magnifying dial lens toward +Y
    with s3d.facets(8):
        bezel = s3d.at(s3d.material(
            s3d.tube("chrome_bezel", 120, 104, 12), *CHROME), y=52, z=44)
        dial = s3d.at(s3d.material(
            s3d.tube("dial_ring", 100, 24, 8), *WHITE), y=52, z=46)
        needle = s3d.at(s3d.material(
            s3d.box("needle_blade", 6, 80, 4), *RED), y=32, z=50)
        hub = s3d.at(s3d.material(
            s3d.cylinder("needle_hub", 20, 8), *CHROME), y=52, z=45)
        lens = s3d.at(s3d.material(
            s3d.cylinder("dial_glass", 96, 4), *GLASS, opacity=0.6), y=52, z=51)
    parts += [bezel, dial, needle, hub, lens]
    return s3d.assembly("bathroom_scale_analog_dial", *parts)

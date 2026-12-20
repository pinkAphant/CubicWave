"""Golden phoenix canopy parade float with swept brass tail-feather arches."""
import sand3d as s3d

SCARLET = ("painted_metal", "#B81D24")
BRASS = ("brass", "#E2B43B")
GLOW = ("light", "#FFAA3B")
DARK = ("steel", "#2A2D32")

W, D, H = 2600, 1150, 2100


def build():
    parts = []
    # Tiered scarlet platform at z=0
    base_1 = s3d.at(s3d.material(s3d.box("float_base_1", W, D, 180), *SCARLET), z=0)
    base_2 = s3d.at(s3d.material(s3d.box("float_base_2", W - 240, D - 160, 160), *BRASS), z=180)
    parts.extend([base_1, base_2])

    # Central phoenix body pedestal & glowing lotus lanterns
    with s3d.facets(8):
        for lx in (-780, 0, 780):
            lantern = s3d.at(s3d.material(s3d.cylinder(f"lotus_lantern_{lx}", 220, 320), *GLOW), x=lx, z=340)
            parts.append(lantern)

    # Swept brass tail-feather arches rising to z=2100
    for i, fx in enumerate((-960, -480, 0, 480, 960)):
        arch_h = H - (i % 2) * 180 - 340
        feather = s3d.at(
            s3d.material(s3d.box(f"tail_feather_{i}", 140, 90, arch_h), *BRASS),
            x=fx,
            y=260,
            z=340,
            rx=-12,
        )
        parts.append(feather)

    # Front crest arch
    crest = s3d.at(s3d.material(s3d.box("phoenix_crest", 420, 120, 680), *SCARLET), y=-320, z=340)
    parts.append(crest)

    return s3d.assembly("wf_lny_phoenix_canopy_float", *parts)

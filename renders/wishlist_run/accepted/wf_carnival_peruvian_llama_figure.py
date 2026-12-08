"""Woven festival llama statue with colorful saddle blanket seated at z=0."""
import sand3d as s3d

CREAM = ("fabric", "#E8E0D0")
PINK = ("fabric", "#E0287A")
TEAL = ("fabric", "#18A89B")
GOLD = ("fabric", "#F2B705")
BLACK = ("plastic", "#1E2025")


def build():
    parts = []
    # Four seated folded legs at z=0
    for sx in (-105, 105):
        for sy in (-140, 140):
            parts.append(s3d.at(s3d.material(s3d.box(f"folded_leg_{sx}_{sy}", 68, 76, 110), *CREAM), x=sx, y=sy, z=0))

    # Plump rounded llama body
    with s3d.facets(10):
        body = s3d.material(s3d.sphere("llama_body", 320), *CREAM)
        parts.append(s3d.at(body, y=10, z=90))

    # Colorful woven aguayo saddle blanket draped over back
    parts.append(s3d.at(s3d.material(s3d.box("aguayo_blanket", 340, 220, 24), *PINK), y=10, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("aguayo_stripe_teal", 344, 60, 14), *TEAL), y=10, z=352))
    parts.append(s3d.at(s3d.material(s3d.box("aguayo_stripe_gold", 344, 36, 14), *GOLD), y=10, z=352))

    # Upright arched neck + head + snout + ears + ear tassels
    parts.append(s3d.at(s3d.material(s3d.box("llama_neck", 110, 110, 260), *CREAM), y=-110, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("llama_head", 118, 140, 108), *CREAM), y=-150, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("llama_snout", 84, 76, 64), *CREAM), y=-242, z=530))
    parts.append(s3d.at(s3d.material(s3d.box("llama_nose", 44, 18, 24), *BLACK), y=-280, z=560))
    for sx in (-36, 36):
        parts.append(s3d.at(s3d.material(s3d.box(f"llama_ear_{sx}", 28, 32, 76), *CREAM), x=sx, y=-110, z=610))
        parts.append(s3d.at(s3d.material(s3d.box(f"ear_tassel_{sx}", 22, 22, 54), *PINK), x=sx, y=-110, z=686))

    # Curled tail nub
    with s3d.facets(8):
        tail = s3d.material(s3d.sphere("llama_tail", 64), *CREAM)
        parts.append(s3d.at(tail, y=170, z=220))

    return s3d.assembly("wf_carnival_peruvian_llama_figure", *parts)

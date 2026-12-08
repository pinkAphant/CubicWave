"""Walnut pocket dispenser with twin sliding toothpick and mint windows."""
import sand3d as s3d

WIDTH = 64
DEPTH = 34
HEIGHT = 20
WALNUT = ("walnut", "#6B482C")
BRASS = ("brass", "#C99A3E")
MINT = ("painted_metal", "#D7E5D2")


def build():
    outer = s3d.box("walnut_dispenser_body", 64, 34, 12)
    cavity = s3d.at(s3d.box("dispenser_inner_cavity", 44, 14, 8), z=8)
    body = s3d.at(s3d.material(s3d.cut(outer, cavity), *WALNUT), z=0)
    toothpick_slide = s3d.at(s3d.material(s3d.box("toothpick_sliding_window", 27, 34, 8), *BRASS), x=-18, z=12)
    mint_slide = s3d.at(s3d.material(s3d.box("peppermint_sliding_window", 27, 34, 8), *MINT), x=18, z=12)
    return s3d.assembly("toothpick_mint_combo", body, toothpick_slide, mint_slide)

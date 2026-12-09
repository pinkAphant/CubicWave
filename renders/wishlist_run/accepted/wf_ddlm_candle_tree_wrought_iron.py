"""Wrought-iron spiral candle tree with 11 tiered glass cups and warm flames."""
import math
import sand3d as s3d

STEEL = ("steel", "#22252A")
GLASS = ("glass", "#F0F8FA")
FLAME = ("light", "#FFAA33")

WIDTH = 640
DEPTH = 640
HEIGHT = 1480


def build():
    parts = []
    # 3-leg wrought-iron tripod stand (z=0..120)
    with s3d.facets(6):
        for i in range(3):
            ang = i * 120
            rad = math.radians(ang)
            lx = int(round(280 * math.cos(rad)))
            ly = int(round(280 * math.sin(rad)))
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_foot_{i}", 48, 24), *STEEL),
                x=lx,
                y=ly,
                z=0,
            )
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{i}", 24, 110), *STEEL),
                x=lx,
                y=ly,
                z=20,
                rx=-14 if lx > 0 else 14,
                ry=14 if lx < 0 else -14,
            )
            parts.extend([foot, leg])

        # Central wrought-iron column (z=100..1420)
        col = s3d.at(
            s3d.material(s3d.cylinder("iron_column", 44, 1320), *STEEL),
            z=100,
        )
        parts.append(col)

        # 11 tiered glass candle cups with warm flames
        for i in range(11):
            t = i / 10.0
            z_cup = 220 + int(t * 1080)
            r_off = 140 + int(t * 140)
            ang = i * 137.5
            rad = math.radians(ang)
            cx = int(round(r_off * math.cos(rad)))
            cy = int(round(r_off * math.sin(rad)))

            # Short iron arm connecting column to cup
            arm_len = r_off - 10
            arm = s3d.at(
                s3d.material(s3d.box(f"cup_arm_{i}", arm_len, 16, 16), *STEEL),
                x=int(round((r_off // 2 + 10) * math.cos(rad))),
                y=int(round((r_off // 2 + 10) * math.sin(rad))),
                z=z_cup - 8,
                rz=ang,
            )
            # Glass candle cup
            cup = s3d.at(
                s3d.material(s3d.cylinder(f"candle_cup_{i}", 56, 64), *GLASS),
                x=cx,
                y=cy,
                z=z_cup,
            )
            # Warm flame
            flame = s3d.at(
                s3d.material(s3d.cone(f"candle_flame_{i}", 24, 48), *FLAME),
                x=cx,
                y=cy,
                z=z_cup + 64,
            )
            parts.extend([arm, cup, flame])

        # Top finial flame at z=1480
        top_flame = s3d.at(
            s3d.material(s3d.cone("top_candle_flame", 36, 60), *FLAME),
            z=1420,
        )
        parts.append(top_flame)

    return s3d.assembly("wf_ddlm_candle_tree_wrought_iron", *parts)

"""Export veh_crown_vic_98 as split visual meshes (CrownVicBody + CrownVicWheel) for ecctrl 2.0.2.

Coordinate contract for EcctrlVehicle + ShapeCastWheel:
- glTF +Y up, +Z forward (Crown Vic nose), +-X lateral width.
- CrownVicBody origin (0, 0, 0) is placed at the wheelbase midpoint (y_s3d = -25 mm)
  and wheel axle height (z_s3d = 340 mm), so mounting CrownVicBody at [0, -suspensionToi, 0]
  in EcctrlVehicle aligns all four wheel wells dead-on with the resting wheels.
- CrownVicWheel origin (0, 0, 0) is the wheel center (radius 0.34 m, width 0.23 m),
  with the outer steelie dish + chrome dog-dish hubcap facing +X.
"""
from pathlib import Path
import bpy
import sand3d as s3d
from sand3d import _core, materials as M

import sys
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sand3d" / "programs"))
import veh_crown_vic_98 as cv  # noqa: E402


def _build_split_glb(out_path: Path) -> None:
    s3d.empty_scene()
    assy = cv.build()

    # Collect all mesh objects in the scene; separate wheel_fl/fr/rl/rr from body parts.
    wheel_prefixes = ("wheel_fl_", "wheel_fr_", "wheel_rl_", "wheel_rr_")
    body_objs = []
    fl_wheel_objs = []
    other_wheel_objs = []

    for obj in list(bpy.data.objects):
        if obj.type != "MESH":
            continue
        if obj.name.startswith("wheel_fl_"):
            fl_wheel_objs.append(obj)
        elif obj.name.startswith(wheel_prefixes):
            other_wheel_objs.append(obj)
        else:
            body_objs.append(obj)

    # Remove the other 3 static wheels; ShapeCastWheel instances the single wheel 4x.
    for obj in other_wheel_objs:
        bpy.data.objects.remove(obj, do_unlink=True)

    # Ensure materials are resolved on all remaining meshes, then tune PBR factors for
    # ecctrl's non-IBL directional + hemisphere lighting (preventing metallic=0.9 Vantablack
    # crushed side panels and over-blown emissive taillamps).
    M.resolve(body_objs + fl_wheel_objs)
    ecctrl_tuning = {
        "painted_metal #171a1f": ((0.032, 0.038, 0.048, 1.0), 0.18, 0.38, None),
        "painted_metal #121418": ((0.020, 0.024, 0.030, 1.0), 0.22, 0.45, None),
        "glass #2a3d4f":         ((0.085, 0.165, 0.255, 1.0), 0.10, 0.18, None),
        "chrome #cfd5dd":        ((0.78,  0.82,  0.87,  1.0), 0.35, 0.25, None),
        "plastic #252930":       ((0.055, 0.062, 0.075, 1.0), 0.05, 0.65, None),
        "plastic #0e1013":       ((0.010, 0.012, 0.015, 1.0), 0.0,  0.85, None),
        "rubber #1d2024":        ((0.024, 0.027, 0.033, 1.0), 0.0,  0.78, None),
        "light #edf3fa":         ((0.92,  0.95,  1.00,  1.0), 0.0,  0.20, (0.25, 0.27, 0.30)),
        "light #e88b1c":         ((0.90,  0.36,  0.03,  1.0), 0.0,  0.25, (0.22, 0.08, 0.005)),
        "light #bd2020":         ((0.68,  0.03,  0.03,  1.0), 0.0,  0.25, (0.20, 0.01, 0.01)),
    }
    for mat in bpy.data.materials:
        key = mat.name.lower()
        for prefix, (rgba, met, rough, emis) in ecctrl_tuning.items():
            if key.startswith(prefix) and mat.node_tree:
                bsdf = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
                if bsdf:
                    bsdf.inputs["Base Color"].default_value = rgba
                    bsdf.inputs["Metallic"].default_value = met
                    bsdf.inputs["Roughness"].default_value = rough
                    if "Emission Strength" in bsdf.inputs:
                        if emis is not None:
                            bsdf.inputs["Emission Color"].default_value = (*emis, 1.0)
                            bsdf.inputs["Emission Strength"].default_value = 0.6
                        else:
                            bsdf.inputs["Emission Strength"].default_value = 0.0

    # Bake each mesh into world mm first, then shift:
    # - Body shifted by (0, +25, -340) mm so (0, -25, 340) -> (0, 0, 0)
    # - Wheel (fl at x=+810, y=-1480, z=340) shifted by (-810, +1480, -340) mm -> (0, 0, 0)
    # Then convert mm -> m (scale 0.001); Blender's glTF exporter applies Z-up -> Y-up
    # (x, y, z)_blend -> (x, z, -y)_gltf, which maps nose (-Y in sand3d) -> +Z in glTF!
    from mathutils import Matrix, Vector

    def bake_and_join(objs, shift_mm: Vector, target_name: str):
        bpy.ops.object.select_all(action="DESELECT")
        for o in objs:
            o.parent = None
            mw = o.matrix_world.copy()
            o.data = o.data.copy()
            o.data.transform(mw)
            o.matrix_world = Matrix.Identity(4)
            # Shift in mm and convert to SI metres
            S = Matrix.Scale(0.001, 4) @ Matrix.Translation(shift_mm)
            o.data.transform(S)
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[0]
        if len(objs) > 1:
            bpy.ops.object.join()
        joined = bpy.context.view_layer.objects.active
        joined.name = target_name
        joined.data.name = target_name
        return joined

    body_mesh = bake_and_join(body_objs, Vector((0.0, 25.0, -340.0)), "CrownVicBody")
    wheel_mesh = bake_and_join(fl_wheel_objs, Vector((-810.0, 1480.0, -340.0)), "CrownVicWheel")

    # Clean orphan empties/parents so the GLB has only CrownVicBody and CrownVicWheel
    for obj in list(bpy.data.objects):
        if obj not in (body_mesh, wheel_mesh):
            bpy.data.objects.remove(obj, do_unlink=True)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.export_scene.gltf(
        filepath=str(out_path),
        export_format="GLB",
        export_yup=True,
        export_apply=True,
        export_materials="EXPORT",
    )
    print(f"Exported {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    _build_split_glb(ROOT.parent / "ecctrl" / "public" / "crown_vic_98.glb")

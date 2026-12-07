# Kolmo • Character basemesh pair

Two adult body archetypes in an aligned T-pose. Both are skin-weighted and UV-mapped. The main shells share the same 13,380 source vertices, 13,378 quads and 26,756 triangles; the native Blender files retain quad connectivity. Separate simple eyes are included. Nothing was simplified to an arbitrary polygon cap.

| Body | Height | Format |
| --- | ---: | --- |
| Female | 1.704 m | Rigged GLB and editable .blend |
| Male | 1.826 m | Rigged GLB and editable .blend |

GLBs use **meters, +Y up, +Z forward, soles at Y = 0**. The 53-bone rigs have horizontal upper arms and forearms in their rest pose, with named finger bones. The GLBs embed nearest-filtered 512 × 512 albedo atlases. Each atlas is also supplied as a PNG. Diffuse albedo contains static ordered RGB dither and material-local wear; the studio lights are only in the renders. The dark exercise garments are painted atlas regions, not separate cloth geometry.

The reference images are transparent PNGs rendered directly from the supplied geometry: front, rear, side, three-quarter, and material detail. Captions are supplied beside the frames for reuse. These ten frames represent just two bodies. Use them as a small evaluation/reference set or a minority of a diverse training mix, not the whole LoRA or both train and validation.

## Sources

- [MakeHuman base OBJ and adult macro targets](https://github.com/makehumancommunity/makehuman/tree/a8bc2d54ff0ac92e78ff71431b1023eda42bf482/makehuman/data), explicitly CC0. Copyright holders at CC0 release: Data Collection AB, Joel Palmius and Jonas Hauquier.
- [MPFB game-engine rig, weights, and T-pose data](https://github.com/makehumancommunity/mpfb2/tree/3dd4b202ab5c2f1ac47e391d89302e0258ca3803/src/mpfb/data). [Licensing for MPFB assets](https://github.com/makehumancommunity/mpfb2/blob/3dd4b202ab5c2f1ac47e391d89302e0258ca3803/LICENSE.md).
- Kolmo edits: combined adult macro morphs, aligned T-pose, baked rest geometry, 512 px albedos, and reference renders.

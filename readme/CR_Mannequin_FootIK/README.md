# CR_Mannequin_FootIK Export Guide

This README is generated for AI-assisted Blueprint to C++ conversion.

## Recommended Reading Order
1. `variables/*.yaml` to understand class-level members, initialization defaults, assets, enums, and structs.
2. `txt/structured/{Blueprint}.txt` for blueprint summary and function signatures.
3. Graph-level `mmid` files for flow and node-level `cpp_hint`.
4. Use `mappings/BpToCppMap.yaml` as the canonical BP->C++ mapping table.
5. Check `mappings/ProjectInputMappings.yaml` when Blueprint logic depends on project input setup or Enhanced Input contexts.

## Key Files
- Variables: `variables/CR_Mannequin_FootIK.yaml`
- Structured Blueprint: `txt/structured/CR_Mannequin_FootIK.txt`
- Global Mapping: `mappings/BpToCppMap.yaml`
- Project Input: `mappings/ProjectInputMappings.yaml`

## Graph Files
- `FootTrace_SubGraph`: raw=`CR_Mannequin_FootIK/Function_FootTrace_SubGraph.txt`, structured=`CR_Mannequin_FootIK/Function_FootTrace_SubGraph.txt`, dot=`CR_Mannequin_FootIK/Function_FootTrace_SubGraph.dot`, mmid=`CR_Mannequin_FootIK/Function_FootTrace_SubGraph.mmid`
- `Rig`: raw=`CR_Mannequin_FootIK/Ubergraph_Rig.txt`, structured=`CR_Mannequin_FootIK/Ubergraph_Rig.txt`, dot=`CR_Mannequin_FootIK/Ubergraph_Rig.dot`, mmid=`CR_Mannequin_FootIK/Ubergraph_Rig.mmid`

## AI Conversion Notes
- Prefer `cpp_hint` on nodes when present.
- Keep Blueprint control-flow ordering identical in C++.
- Read `initialization_defaults` first to preserve constructor/CDO default behavior.
- `initialization_defaults` now includes class, component, inheritable override, timeline, and function-local defaults.
- For montage/input/collision/audio nodes, apply patterns from `BpToCppMap.yaml`.
- For input setup and bindings, cross-check `ProjectInputMappings.yaml` before inferring missing contexts or keys.

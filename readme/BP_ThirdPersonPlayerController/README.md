# BP_ThirdPersonPlayerController Export Guide

This README is generated for AI-assisted Blueprint to C++ conversion.

## Recommended Reading Order
1. `variables/*.yaml` to understand class-level members, initialization defaults, assets, enums, and structs.
2. `txt/structured/{Blueprint}.txt` for blueprint summary and function signatures.
3. Graph-level `mmid` files for flow and node-level `cpp_hint`.
4. Use `mappings/BpToCppMap.yaml` as the canonical BP->C++ mapping table.
5. Check `mappings/ProjectInputMappings.yaml` when Blueprint logic depends on project input setup or Enhanced Input contexts.

## Key Files
- Variables: `variables/BP_ThirdPersonPlayerController.yaml`
- Structured Blueprint: `txt/structured/BP_ThirdPersonPlayerController.txt`
- Global Mapping: `mappings/BpToCppMap.yaml`
- Project Input: `mappings/ProjectInputMappings.yaml`

## Graph Files
- `EventGraph`: raw=`BP_ThirdPersonPlayerController/Ubergraph_EventGraph.txt`, structured=`BP_ThirdPersonPlayerController/Ubergraph_EventGraph.txt`, dot=`BP_ThirdPersonPlayerController/Ubergraph_EventGraph.dot`, mmid=`BP_ThirdPersonPlayerController/Ubergraph_EventGraph.mmid`
- `Should Use Touch Controls`: raw=`BP_ThirdPersonPlayerController/Function_Should Use Touch Controls.txt`, structured=`BP_ThirdPersonPlayerController/Function_Should Use Touch Controls.txt`, dot=`BP_ThirdPersonPlayerController/Function_Should Use Touch Controls.dot`, mmid=`BP_ThirdPersonPlayerController/Function_Should Use Touch Controls.mmid`
- `UserConstructionScript`: raw=`BP_ThirdPersonPlayerController/Function_UserConstructionScript.txt`, structured=`BP_ThirdPersonPlayerController/Function_UserConstructionScript.txt`, dot=`BP_ThirdPersonPlayerController/Function_UserConstructionScript.dot`, mmid=`BP_ThirdPersonPlayerController/Function_UserConstructionScript.mmid`

## AI Conversion Notes
- Prefer `cpp_hint` on nodes when present.
- Keep Blueprint control-flow ordering identical in C++.
- Read `initialization_defaults` first to preserve constructor/CDO default behavior.
- `initialization_defaults` now includes class, component, inheritable override, timeline, and function-local defaults.
- For montage/input/collision/audio nodes, apply patterns from `BpToCppMap.yaml`.
- For input setup and bindings, cross-check `ProjectInputMappings.yaml` before inferring missing contexts or keys.

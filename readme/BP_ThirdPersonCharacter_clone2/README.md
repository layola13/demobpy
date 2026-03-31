# BP_ThirdPersonCharacter_clone2 Export Guide

This README is generated for AI-assisted Blueprint to C++ conversion.

## Recommended Reading Order
1. `variables/*.yaml` to understand class-level members, initialization defaults, assets, enums, and structs.
2. `txt/structured/{Blueprint}.txt` for blueprint summary and function signatures.
3. Graph-level `mmid` files for flow and node-level `cpp_hint`.
4. Use `mappings/BpToCppMap.yaml` as the canonical BP->C++ mapping table.
5. Check `mappings/ProjectInputMappings.yaml` when Blueprint logic depends on project input setup or Enhanced Input contexts.

## Key Files
- Variables: `variables/BP_ThirdPersonCharacter_clone2.yaml`
- Structured Blueprint: `txt/structured/BP_ThirdPersonCharacter_clone2.txt`
- Global Mapping: `mappings/BpToCppMap.yaml`
- Project Input: `mappings/ProjectInputMappings.yaml`

## Graph Files
- `Aim`: raw=`BP_ThirdPersonCharacter_clone2/Function_Aim.txt`, structured=`BP_ThirdPersonCharacter_clone2/Function_Aim.txt`, dot=`BP_ThirdPersonCharacter_clone2/Function_Aim.dot`, mmid=`BP_ThirdPersonCharacter_clone2/Function_Aim.mmid`
- `EventGraph`: raw=`BP_ThirdPersonCharacter_clone2/Ubergraph_EventGraph.txt`, structured=`BP_ThirdPersonCharacter_clone2/Ubergraph_EventGraph.txt`, dot=`BP_ThirdPersonCharacter_clone2/Ubergraph_EventGraph.dot`, mmid=`BP_ThirdPersonCharacter_clone2/Ubergraph_EventGraph.mmid`
- `Move`: raw=`BP_ThirdPersonCharacter_clone2/Function_Move.txt`, structured=`BP_ThirdPersonCharacter_clone2/Function_Move.txt`, dot=`BP_ThirdPersonCharacter_clone2/Function_Move.dot`, mmid=`BP_ThirdPersonCharacter_clone2/Function_Move.mmid`
- `UserConstructionScript`: raw=`BP_ThirdPersonCharacter_clone2/Function_UserConstructionScript.txt`, structured=`BP_ThirdPersonCharacter_clone2/Function_UserConstructionScript.txt`, dot=`BP_ThirdPersonCharacter_clone2/Function_UserConstructionScript.dot`, mmid=`BP_ThirdPersonCharacter_clone2/Function_UserConstructionScript.mmid`

## AI Conversion Notes
- Prefer `cpp_hint` on nodes when present.
- Keep Blueprint control-flow ordering identical in C++.
- Read `initialization_defaults` first to preserve constructor/CDO default behavior.
- `initialization_defaults` now includes class, component, inheritable override, timeline, and function-local defaults.
- For montage/input/collision/audio nodes, apply patterns from `BpToCppMap.yaml`.
- For input setup and bindings, cross-check `ProjectInputMappings.yaml` before inferring missing contexts or keys.

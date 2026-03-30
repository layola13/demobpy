# UI_Thumbstick Export Guide

This README is generated for AI-assisted Blueprint to C++ conversion.

## Recommended Reading Order
1. `variables/*.yaml` to understand class-level members, initialization defaults, assets, enums, and structs.
2. `txt/structured/{Blueprint}.txt` for blueprint summary and function signatures.
3. Graph-level `mmid` files for flow and node-level `cpp_hint`.
4. Use `mappings/BpToCppMap.yaml` as the canonical BP->C++ mapping table.
5. Check `mappings/ProjectInputMappings.yaml` when Blueprint logic depends on project input setup or Enhanced Input contexts.

## Key Files
- Variables: `variables/UI_Thumbstick.yaml`
- Structured Blueprint: `txt/structured/UI_Thumbstick.txt`
- Global Mapping: `mappings/BpToCppMap.yaml`
- Project Input: `mappings/ProjectInputMappings.yaml`

## Graph Files
- `EventGraph`: raw=`UI_Thumbstick/Ubergraph_EventGraph.txt`, structured=`UI_Thumbstick/Ubergraph_EventGraph.txt`, dot=`UI_Thumbstick/Ubergraph_EventGraph.dot`, mmid=`UI_Thumbstick/Ubergraph_EventGraph.mmid`
- `Stick Input`: raw=`UI_Thumbstick/DelegateSignature_Stick Input.txt`, structured=`UI_Thumbstick/DelegateSignature_Stick Input.txt`, dot=`UI_Thumbstick/DelegateSignature_Stick Input.dot`, mmid=`UI_Thumbstick/DelegateSignature_Stick Input.mmid`
- `Touch Input Check`: raw=`UI_Thumbstick/Function_Touch Input Check.txt`, structured=`UI_Thumbstick/Function_Touch Input Check.txt`, dot=`UI_Thumbstick/Function_Touch Input Check.dot`, mmid=`UI_Thumbstick/Function_Touch Input Check.mmid`

## AI Conversion Notes
- Prefer `cpp_hint` on nodes when present.
- Keep Blueprint control-flow ordering identical in C++.
- Read `initialization_defaults` first to preserve constructor/CDO default behavior.
- `initialization_defaults` now includes class, component, inheritable override, timeline, and function-local defaults.
- For montage/input/collision/audio nodes, apply patterns from `BpToCppMap.yaml`.
- For input setup and bindings, cross-check `ProjectInputMappings.yaml` before inferring missing contexts or keys.

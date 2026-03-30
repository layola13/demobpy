# BPI_TouchInterface Export Guide

This README is generated for AI-assisted Blueprint to C++ conversion.

## Recommended Reading Order
1. `variables/*.yaml` to understand class-level members, initialization defaults, assets, enums, and structs.
2. `txt/structured/{Blueprint}.txt` for blueprint summary and function signatures.
3. Graph-level `mmid` files for flow and node-level `cpp_hint`.
4. Use `mappings/BpToCppMap.yaml` as the canonical BP->C++ mapping table.
5. Check `mappings/ProjectInputMappings.yaml` when Blueprint logic depends on project input setup or Enhanced Input contexts.

## Key Files
- Variables: `variables/BPI_TouchInterface.yaml`
- Structured Blueprint: `txt/structured/BPI_TouchInterface.txt`
- Global Mapping: `mappings/BpToCppMap.yaml`
- Project Input: `mappings/ProjectInputMappings.yaml`

## Graph Files
- `Primary Thumbstick`: raw=`BPI_TouchInterface/Function_Primary Thumbstick.txt`, structured=`BPI_TouchInterface/Function_Primary Thumbstick.txt`, dot=`BPI_TouchInterface/Function_Primary Thumbstick.dot`, mmid=`BPI_TouchInterface/Function_Primary Thumbstick.mmid`
- `Secondary Thumbstick`: raw=`BPI_TouchInterface/Function_Secondary Thumbstick.txt`, structured=`BPI_TouchInterface/Function_Secondary Thumbstick.txt`, dot=`BPI_TouchInterface/Function_Secondary Thumbstick.dot`, mmid=`BPI_TouchInterface/Function_Secondary Thumbstick.mmid`
- `Touch Jump End`: raw=`BPI_TouchInterface/Function_Touch Jump End.txt`, structured=`BPI_TouchInterface/Function_Touch Jump End.txt`, dot=`BPI_TouchInterface/Function_Touch Jump End.dot`, mmid=`BPI_TouchInterface/Function_Touch Jump End.mmid`
- `Touch Jump Start`: raw=`BPI_TouchInterface/Function_Touch Jump Start.txt`, structured=`BPI_TouchInterface/Function_Touch Jump Start.txt`, dot=`BPI_TouchInterface/Function_Touch Jump Start.dot`, mmid=`BPI_TouchInterface/Function_Touch Jump Start.mmid`

## AI Conversion Notes
- Prefer `cpp_hint` on nodes when present.
- Keep Blueprint control-flow ordering identical in C++.
- Read `initialization_defaults` first to preserve constructor/CDO default behavior.
- `initialization_defaults` now includes class, component, inheritable override, timeline, and function-local defaults.
- For montage/input/collision/audio nodes, apply patterns from `BpToCppMap.yaml`.
- For input setup and bindings, cross-check `ProjectInputMappings.yaml` before inferring missing contexts or keys.

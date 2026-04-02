# ABP_Unarmed_clone Export Guide

This README is generated for AI-assisted Blueprint to C++ conversion.

## Recommended Reading Order
1. `variables/*.yaml` to understand class-level members, initialization defaults, assets, enums, and structs.
2. `txt/structured/{Blueprint}.txt` for blueprint summary and function signatures.
3. Graph-level `mmid` files for flow and node-level `cpp_hint`.
4. Use `mappings/BpToCppMap.yaml` as the canonical BP->C++ mapping table.
5. Check `mappings/ProjectInputMappings.yaml` when Blueprint logic depends on project input setup or Enhanced Input contexts.

## Key Files
- Variables: `variables/ABP_Unarmed_clone.yaml`
- Structured Blueprint: `txt/structured/ABP_Unarmed_clone.txt`
- Global Mapping: `mappings/BpToCppMap.yaml`
- Project Input: `mappings/ProjectInputMappings.yaml`

## Graph Files
- `AnimGraph`: raw=`ABP_Unarmed_clone/Function_AnimGraph.txt`, structured=`ABP_Unarmed_clone/Function_AnimGraph.txt`, dot=`ABP_Unarmed_clone/Function_AnimGraph.dot`, mmid=`ABP_Unarmed_clone/Function_AnimGraph.mmid`
- `EventGraph`: raw=`ABP_Unarmed_clone/Ubergraph_EventGraph.txt`, structured=`ABP_Unarmed_clone/Ubergraph_EventGraph.txt`, dot=`ABP_Unarmed_clone/Ubergraph_EventGraph.dot`, mmid=`ABP_Unarmed_clone/Ubergraph_EventGraph.mmid`
- `New State Machine`: raw=`ABP_Unarmed_clone/AnimStateMachine_New State Machine.txt`, structured=`ABP_Unarmed_clone/AnimStateMachine_New State Machine.txt`, dot=`ABP_Unarmed_clone/AnimStateMachine_New State Machine.dot`, mmid=`ABP_Unarmed_clone/AnimStateMachine_New State Machine.mmid`
- `New State Machine_1`: raw=`ABP_Unarmed_clone/AnimStateMachine_New State Machine_1.txt`, structured=`ABP_Unarmed_clone/AnimStateMachine_New State Machine_1.txt`, dot=`ABP_Unarmed_clone/AnimStateMachine_New State Machine_1.dot`, mmid=`ABP_Unarmed_clone/AnimStateMachine_New State Machine_1.mmid`

## AI Conversion Notes
- Prefer `cpp_hint` on nodes when present.
- Keep Blueprint control-flow ordering identical in C++.
- Read `initialization_defaults` first to preserve constructor/CDO default behavior.
- `initialization_defaults` now includes class, component, inheritable override, timeline, and function-local defaults.
- For montage/input/collision/audio nodes, apply patterns from `BpToCppMap.yaml`.
- For input setup and bindings, cross-check `ProjectInputMappings.yaml` before inferring missing contexts or keys.

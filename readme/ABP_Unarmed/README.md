# ABP_Unarmed Export Guide

This README is generated for AI-assisted Blueprint to C++ conversion.

## Recommended Reading Order
1. `variables/*.yaml` to understand class-level members, initialization defaults, assets, enums, and structs.
2. `txt/structured/{Blueprint}.txt` for blueprint summary and function signatures.
3. Graph-level `mmid` files for flow and node-level `cpp_hint`.
4. Use `mappings/BpToCppMap.yaml` as the canonical BP->C++ mapping table.
5. Check `mappings/ProjectInputMappings.yaml` when Blueprint logic depends on project input setup or Enhanced Input contexts.

## Key Files
- Variables: `variables/ABP_Unarmed.yaml`
- Structured Blueprint: `txt/structured/ABP_Unarmed.txt`
- Global Mapping: `mappings/BpToCppMap.yaml`
- Project Input: `mappings/ProjectInputMappings.yaml`

## Graph Files
- `AnimationBlendStackGraph_0`: raw=`ABP_Unarmed/Other_AnimationBlendStackGraph_0.txt`, structured=`ABP_Unarmed/Other_AnimationBlendStackGraph_0.txt`, dot=`ABP_Unarmed/Other_AnimationBlendStackGraph_0.dot`, mmid=`ABP_Unarmed/Other_AnimationBlendStackGraph_0.mmid`
- `AnimationTransitionGraph_0`: raw=`ABP_Unarmed/AnimTransition_AnimationTransitionGraph_0.txt`, structured=`ABP_Unarmed/AnimTransition_AnimationTransitionGraph_0.txt`, dot=`ABP_Unarmed/AnimTransition_AnimationTransitionGraph_0.dot`, mmid=`ABP_Unarmed/AnimTransition_AnimationTransitionGraph_0.mmid`
- `AnimGraph`: raw=`ABP_Unarmed/Function_AnimGraph.txt`, structured=`ABP_Unarmed/Function_AnimGraph.txt`, dot=`ABP_Unarmed/Function_AnimGraph.dot`, mmid=`ABP_Unarmed/Function_AnimGraph.mmid`
- `EventGraph`: raw=`ABP_Unarmed/Ubergraph_EventGraph.txt`, structured=`ABP_Unarmed/Ubergraph_EventGraph.txt`, dot=`ABP_Unarmed/Ubergraph_EventGraph.dot`, mmid=`ABP_Unarmed/Ubergraph_EventGraph.mmid`
- `Fall Loop`: raw=`ABP_Unarmed/AnimState_Fall Loop.txt`, structured=`ABP_Unarmed/AnimState_Fall Loop.txt`, dot=`ABP_Unarmed/AnimState_Fall Loop.dot`, mmid=`ABP_Unarmed/AnimState_Fall Loop.mmid`
- `Idle`: raw=`ABP_Unarmed/AnimState_Idle.txt`, structured=`ABP_Unarmed/AnimState_Idle.txt`, dot=`ABP_Unarmed/AnimState_Idle.dot`, mmid=`ABP_Unarmed/AnimState_Idle.mmid`
- `Jump`: raw=`ABP_Unarmed/AnimState_Jump.txt`, structured=`ABP_Unarmed/AnimState_Jump.txt`, dot=`ABP_Unarmed/AnimState_Jump.dot`, mmid=`ABP_Unarmed/AnimState_Jump.mmid`
- `Land`: raw=`ABP_Unarmed/AnimState_Land.txt`, structured=`ABP_Unarmed/AnimState_Land.txt`, dot=`ABP_Unarmed/AnimState_Land.dot`, mmid=`ABP_Unarmed/AnimState_Land.mmid`
- `Locomotion`: raw=`ABP_Unarmed/AnimState_Locomotion.txt`, structured=`ABP_Unarmed/AnimState_Locomotion.txt`, dot=`ABP_Unarmed/AnimState_Locomotion.dot`, mmid=`ABP_Unarmed/AnimState_Locomotion.mmid`
- `Main States`: raw=`ABP_Unarmed/AnimStateMachine_Main States.txt`, structured=`ABP_Unarmed/AnimStateMachine_Main States.txt`, dot=`ABP_Unarmed/AnimStateMachine_Main States.dot`, mmid=`ABP_Unarmed/AnimStateMachine_Main States.mmid`
- `Walk / Run`: raw=`ABP_Unarmed/AnimState_Walk _ Run.txt`, structured=`ABP_Unarmed/AnimState_Walk _ Run.txt`, dot=`ABP_Unarmed/AnimState_Walk _ Run.dot`, mmid=`ABP_Unarmed/AnimState_Walk _ Run.mmid`

## AI Conversion Notes
- Prefer `cpp_hint` on nodes when present.
- Keep Blueprint control-flow ordering identical in C++.
- Read `initialization_defaults` first to preserve constructor/CDO default behavior.
- `initialization_defaults` now includes class, component, inheritable override, timeline, and function-local defaults.
- For montage/input/collision/audio nodes, apply patterns from `BpToCppMap.yaml`.
- For input setup and bindings, cross-check `ProjectInputMappings.yaml` before inferring missing contexts or keys.

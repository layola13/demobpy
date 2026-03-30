# CR_Mannequin_Body Export Guide

This README is generated for AI-assisted Blueprint to C++ conversion.

## Recommended Reading Order
1. `variables/*.yaml` to understand class-level members, initialization defaults, assets, enums, and structs.
2. `txt/structured/{Blueprint}.txt` for blueprint summary and function signatures.
3. Graph-level `mmid` files for flow and node-level `cpp_hint`.
4. Use `mappings/BpToCppMap.yaml` as the canonical BP->C++ mapping table.
5. Check `mappings/ProjectInputMappings.yaml` when Blueprint logic depends on project input setup or Enhanced Input contexts.

## Key Files
- Variables: `variables/CR_Mannequin_Body.yaml`
- Structured Blueprint: `txt/structured/CR_Mannequin_Body.txt`
- Global Mapping: `mappings/BpToCppMap.yaml`
- Project Input: `mappings/ProjectInputMappings.yaml`

## Graph Files
- `At and Next_SubGraph`: raw=`CR_Mannequin_Body/Other_At and Next_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_At and Next_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_At and Next_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_At and Next_SubGraph.mmid`
- `b0t1_SubGraph`: raw=`CR_Mannequin_Body/Other_b0t1_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_b0t1_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_b0t1_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_b0t1_SubGraph.mmid`
- `b0t2_SubGraph`: raw=`CR_Mannequin_Body/Other_b0t2_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_b0t2_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_b0t2_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_b0t2_SubGraph.mmid`
- `b1t1_SubGraph`: raw=`CR_Mannequin_Body/Other_b1t1_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_b1t1_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_b1t1_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_b1t1_SubGraph.mmid`
- `b1t2_SubGraph`: raw=`CR_Mannequin_Body/Other_b1t2_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_b1t2_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_b1t2_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_b1t2_SubGraph.mmid`
- `b2t1_SubGraph`: raw=`CR_Mannequin_Body/Other_b2t1_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_b2t1_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_b2t1_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_b2t1_SubGraph.mmid`
- `b2t2_SubGraph`: raw=`CR_Mannequin_Body/Other_b2t2_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_b2t2_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_b2t2_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_b2t2_SubGraph.mmid`
- `b3t1_SubGraph`: raw=`CR_Mannequin_Body/Other_b3t1_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_b3t1_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_b3t1_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_b3t1_SubGraph.mmid`
- `b3t2_SubGraph`: raw=`CR_Mannequin_Body/Other_b3t2_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_b3t2_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_b3t2_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_b3t2_SubGraph.mmid`
- `Backward Arm`: raw=`CR_Mannequin_Body/Function_Backward Arm.txt`, structured=`CR_Mannequin_Body/Function_Backward Arm.txt`, dot=`CR_Mannequin_Body/Function_Backward Arm.dot`, mmid=`CR_Mannequin_Body/Function_Backward Arm.mmid`
- `Backward Clavicle`: raw=`CR_Mannequin_Body/Function_Backward Clavicle.txt`, structured=`CR_Mannequin_Body/Function_Backward Clavicle.txt`, dot=`CR_Mannequin_Body/Function_Backward Clavicle.dot`, mmid=`CR_Mannequin_Body/Function_Backward Clavicle.mmid`
- `Backward Fingers`: raw=`CR_Mannequin_Body/Function_Backward Fingers.txt`, structured=`CR_Mannequin_Body/Function_Backward Fingers.txt`, dot=`CR_Mannequin_Body/Function_Backward Fingers.dot`, mmid=`CR_Mannequin_Body/Function_Backward Fingers.mmid`
- `Backward Foot`: raw=`CR_Mannequin_Body/Function_Backward Foot.txt`, structured=`CR_Mannequin_Body/Function_Backward Foot.txt`, dot=`CR_Mannequin_Body/Function_Backward Foot.dot`, mmid=`CR_Mannequin_Body/Function_Backward Foot.mmid`
- `Backward Leg`: raw=`CR_Mannequin_Body/Function_Backward Leg.txt`, structured=`CR_Mannequin_Body/Function_Backward Leg.txt`, dot=`CR_Mannequin_Body/Function_Backward Leg.dot`, mmid=`CR_Mannequin_Body/Function_Backward Leg.mmid`
- `Backward Neck`: raw=`CR_Mannequin_Body/Function_Backward Neck.txt`, structured=`CR_Mannequin_Body/Function_Backward Neck.txt`, dot=`CR_Mannequin_Body/Function_Backward Neck.dot`, mmid=`CR_Mannequin_Body/Function_Backward Neck.mmid`
- `Backward Spine`: raw=`CR_Mannequin_Body/Function_Backward Spine.txt`, structured=`CR_Mannequin_Body/Function_Backward Spine.txt`, dot=`CR_Mannequin_Body/Function_Backward Spine.dot`, mmid=`CR_Mannequin_Body/Function_Backward Spine.mmid`
- `BSpline Passing thru 4 Points`: raw=`CR_Mannequin_Body/Function_BSpline Passing thru 4 Points.txt`, structured=`CR_Mannequin_Body/Function_BSpline Passing thru 4 Points.txt`, dot=`CR_Mannequin_Body/Function_BSpline Passing thru 4 Points.dot`, mmid=`CR_Mannequin_Body/Function_BSpline Passing thru 4 Points.mmid`
- `Compute Pole Vector Parent`: raw=`CR_Mannequin_Body/Function_Compute Pole Vector Parent.txt`, structured=`CR_Mannequin_Body/Function_Compute Pole Vector Parent.txt`, dot=`CR_Mannequin_Body/Function_Compute Pole Vector Parent.dot`, mmid=`CR_Mannequin_Body/Function_Compute Pole Vector Parent.mmid`
- `Exponential Softness_SubGraph`: raw=`CR_Mannequin_Body/Other_Exponential Softness_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_Exponential Softness_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_Exponential Softness_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_Exponential Softness_SubGraph.mmid`
- `Find Finger Controls`: raw=`CR_Mannequin_Body/Function_Find Finger Controls.txt`, structured=`CR_Mannequin_Body/Function_Find Finger Controls.txt`, dot=`CR_Mannequin_Body/Function_Find Finger Controls.dot`, mmid=`CR_Mannequin_Body/Function_Find Finger Controls.mmid`
- `First Last Rotation_SubGraph`: raw=`CR_Mannequin_Body/Other_First Last Rotation_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_First Last Rotation_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_First Last Rotation_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_First Last Rotation_SubGraph.mmid`
- `FK Point At`: raw=`CR_Mannequin_Body/Function_FK Point At.txt`, structured=`CR_Mannequin_Body/Function_FK Point At.txt`, dot=`CR_Mannequin_Body/Function_FK Point At.dot`, mmid=`CR_Mannequin_Body/Function_FK Point At.mmid`
- `Forward Arm`: raw=`CR_Mannequin_Body/Function_Forward Arm.txt`, structured=`CR_Mannequin_Body/Function_Forward Arm.txt`, dot=`CR_Mannequin_Body/Function_Forward Arm.dot`, mmid=`CR_Mannequin_Body/Function_Forward Arm.mmid`
- `Forward Clavicle`: raw=`CR_Mannequin_Body/Function_Forward Clavicle.txt`, structured=`CR_Mannequin_Body/Function_Forward Clavicle.txt`, dot=`CR_Mannequin_Body/Function_Forward Clavicle.dot`, mmid=`CR_Mannequin_Body/Function_Forward Clavicle.mmid`
- `Forward Fingers`: raw=`CR_Mannequin_Body/Function_Forward Fingers.txt`, structured=`CR_Mannequin_Body/Function_Forward Fingers.txt`, dot=`CR_Mannequin_Body/Function_Forward Fingers.dot`, mmid=`CR_Mannequin_Body/Function_Forward Fingers.mmid`
- `Forward Foot`: raw=`CR_Mannequin_Body/Function_Forward Foot.txt`, structured=`CR_Mannequin_Body/Function_Forward Foot.txt`, dot=`CR_Mannequin_Body/Function_Forward Foot.dot`, mmid=`CR_Mannequin_Body/Function_Forward Foot.mmid`
- `Forward Leg`: raw=`CR_Mannequin_Body/Function_Forward Leg.txt`, structured=`CR_Mannequin_Body/Function_Forward Leg.txt`, dot=`CR_Mannequin_Body/Function_Forward Leg.dot`, mmid=`CR_Mannequin_Body/Function_Forward Leg.mmid`
- `Forward Neck`: raw=`CR_Mannequin_Body/Function_Forward Neck.txt`, structured=`CR_Mannequin_Body/Function_Forward Neck.txt`, dot=`CR_Mannequin_Body/Function_Forward Neck.dot`, mmid=`CR_Mannequin_Body/Function_Forward Neck.mmid`
- `Forward Reverse Foot`: raw=`CR_Mannequin_Body/Function_Forward Reverse Foot.txt`, structured=`CR_Mannequin_Body/Function_Forward Reverse Foot.txt`, dot=`CR_Mannequin_Body/Function_Forward Reverse Foot.dot`, mmid=`CR_Mannequin_Body/Function_Forward Reverse Foot.mmid`
- `Forward Spine`: raw=`CR_Mannequin_Body/Function_Forward Spine.txt`, structured=`CR_Mannequin_Body/Function_Forward Spine.txt`, dot=`CR_Mannequin_Body/Function_Forward Spine.dot`, mmid=`CR_Mannequin_Body/Function_Forward Spine.mmid`
- `Get Negative Transform`: raw=`CR_Mannequin_Body/Function_Get Negative Transform.txt`, structured=`CR_Mannequin_Body/Function_Get Negative Transform.txt`, dot=`CR_Mannequin_Body/Function_Get Negative Transform.dot`, mmid=`CR_Mannequin_Body/Function_Get Negative Transform.mmid`
- `Get Points on Spline_SubGraph`: raw=`CR_Mannequin_Body/Other_Get Points on Spline_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_Get Points on Spline_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_Get Points on Spline_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_Get Points on Spline_SubGraph.mmid`
- `IK 2 Bones`: raw=`CR_Mannequin_Body/Function_IK 2 Bones.txt`, structured=`CR_Mannequin_Body/Function_IK 2 Bones.txt`, dot=`CR_Mannequin_Body/Function_IK 2 Bones.dot`, mmid=`CR_Mannequin_Body/Function_IK 2 Bones.mmid`
- `Interpolate Interacting Controls`: raw=`CR_Mannequin_Body/Function_Interpolate Interacting Controls.txt`, structured=`CR_Mannequin_Body/Function_Interpolate Interacting Controls.txt`, dot=`CR_Mannequin_Body/Function_Interpolate Interacting Controls.dot`, mmid=`CR_Mannequin_Body/Function_Interpolate Interacting Controls.mmid`
- `Is First or Last_SubGraph`: raw=`CR_Mannequin_Body/Other_Is First or Last_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_Is First or Last_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_Is First or Last_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_Is First or Last_SubGraph.mmid`
- `Is Last_SubGraph`: raw=`CR_Mannequin_Body/Other_Is Last_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_Is Last_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_Is Last_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_Is Last_SubGraph.mmid`
- `Match 2 Bones IK onto FK`: raw=`CR_Mannequin_Body/Function_Match 2 Bones IK onto FK.txt`, structured=`CR_Mannequin_Body/Function_Match 2 Bones IK onto FK.txt`, dot=`CR_Mannequin_Body/Function_Match 2 Bones IK onto FK.dot`, mmid=`CR_Mannequin_Body/Function_Match 2 Bones IK onto FK.mmid`
- `MathBoolAnd_SubGraph`: raw=`CR_Mannequin_Body/Other_MathBoolAnd_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_MathBoolAnd_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_MathBoolAnd_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_MathBoolAnd_SubGraph.mmid`
- `Neck IK Neck_SubGraph`: raw=`CR_Mannequin_Body/Other_Neck IK Neck_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_Neck IK Neck_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_Neck IK Neck_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_Neck IK Neck_SubGraph.mmid`
- `Project to New Parents`: raw=`CR_Mannequin_Body/Function_Project to New Parents.txt`, structured=`CR_Mannequin_Body/Function_Project to New Parents.txt`, dot=`CR_Mannequin_Body/Function_Project to New Parents.dot`, mmid=`CR_Mannequin_Body/Function_Project to New Parents.mmid`
- `Rig Graph`: raw=`CR_Mannequin_Body/Ubergraph_Rig Graph.txt`, structured=`CR_Mannequin_Body/Ubergraph_Rig Graph.txt`, dot=`CR_Mannequin_Body/Ubergraph_Rig Graph.dot`, mmid=`CR_Mannequin_Body/Ubergraph_Rig Graph.mmid`
- `SequenceAggregate_3_SubGraph`: raw=`CR_Mannequin_Body/Other_SequenceAggregate_3_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_SequenceAggregate_3_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_SequenceAggregate_3_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_SequenceAggregate_3_SubGraph.mmid`
- `SequenceAggregate_SubGraph`: raw=`CR_Mannequin_Body/Other_SequenceAggregate_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_SequenceAggregate_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_SequenceAggregate_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_SequenceAggregate_SubGraph.mmid`
- `SequenceExecution_1_SubGraph`: raw=`CR_Mannequin_Body/Other_SequenceExecution_1_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_SequenceExecution_1_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_SequenceExecution_1_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_SequenceExecution_1_SubGraph.mmid`
- `SequenceExecution_3_SubGraph`: raw=`CR_Mannequin_Body/Other_SequenceExecution_3_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_SequenceExecution_3_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_SequenceExecution_3_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_SequenceExecution_3_SubGraph.mmid`
- `SequenceExecution_SubGraph`: raw=`CR_Mannequin_Body/Other_SequenceExecution_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_SequenceExecution_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_SequenceExecution_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_SequenceExecution_SubGraph.mmid`
- `Set IKFK Keys`: raw=`CR_Mannequin_Body/Function_Set IKFK Keys.txt`, structured=`CR_Mannequin_Body/Function_Set IKFK Keys.txt`, dot=`CR_Mannequin_Body/Function_Set IKFK Keys.dot`, mmid=`CR_Mannequin_Body/Function_Set IKFK Keys.mmid`
- `Set IKFK Visibility`: raw=`CR_Mannequin_Body/Function_Set IKFK Visibility.txt`, structured=`CR_Mannequin_Body/Function_Set IKFK Visibility.txt`, dot=`CR_Mannequin_Body/Function_Set IKFK Visibility.dot`, mmid=`CR_Mannequin_Body/Function_Set IKFK Visibility.mmid`
- `Setup Arm`: raw=`CR_Mannequin_Body/Function_Setup Arm.txt`, structured=`CR_Mannequin_Body/Function_Setup Arm.txt`, dot=`CR_Mannequin_Body/Function_Setup Arm.dot`, mmid=`CR_Mannequin_Body/Function_Setup Arm.mmid`
- `Setup Clavicle`: raw=`CR_Mannequin_Body/Function_Setup Clavicle.txt`, structured=`CR_Mannequin_Body/Function_Setup Clavicle.txt`, dot=`CR_Mannequin_Body/Function_Setup Clavicle.dot`, mmid=`CR_Mannequin_Body/Function_Setup Clavicle.mmid`
- `Setup Fingers`: raw=`CR_Mannequin_Body/Function_Setup Fingers.txt`, structured=`CR_Mannequin_Body/Function_Setup Fingers.txt`, dot=`CR_Mannequin_Body/Function_Setup Fingers.dot`, mmid=`CR_Mannequin_Body/Function_Setup Fingers.mmid`
- `Setup Foot`: raw=`CR_Mannequin_Body/Function_Setup Foot.txt`, structured=`CR_Mannequin_Body/Function_Setup Foot.txt`, dot=`CR_Mannequin_Body/Function_Setup Foot.dot`, mmid=`CR_Mannequin_Body/Function_Setup Foot.mmid`
- `Setup Leg`: raw=`CR_Mannequin_Body/Function_Setup Leg.txt`, structured=`CR_Mannequin_Body/Function_Setup Leg.txt`, dot=`CR_Mannequin_Body/Function_Setup Leg.dot`, mmid=`CR_Mannequin_Body/Function_Setup Leg.mmid`
- `Setup Neck`: raw=`CR_Mannequin_Body/Function_Setup Neck.txt`, structured=`CR_Mannequin_Body/Function_Setup Neck.txt`, dot=`CR_Mannequin_Body/Function_Setup Neck.dot`, mmid=`CR_Mannequin_Body/Function_Setup Neck.mmid`
- `Setup Reverse Foot`: raw=`CR_Mannequin_Body/Function_Setup Reverse Foot.txt`, structured=`CR_Mannequin_Body/Function_Setup Reverse Foot.txt`, dot=`CR_Mannequin_Body/Function_Setup Reverse Foot.dot`, mmid=`CR_Mannequin_Body/Function_Setup Reverse Foot.mmid`
- `Setup Spine`: raw=`CR_Mannequin_Body/Function_Setup Spine.txt`, structured=`CR_Mannequin_Body/Function_Setup Spine.txt`, dot=`CR_Mannequin_Body/Function_Setup Spine.dot`, mmid=`CR_Mannequin_Body/Function_Setup Spine.mmid`
- `Softness_SubGraph`: raw=`CR_Mannequin_Body/Other_Softness_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_Softness_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_Softness_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_Softness_SubGraph.mmid`
- `Solve_SubGraph`: raw=`CR_Mannequin_Body/Other_Solve_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_Solve_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_Solve_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_Solve_SubGraph.mmid`
- `Spine IK Solve_SubGraph`: raw=`CR_Mannequin_Body/Other_Spine IK Solve_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_Spine IK Solve_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_Spine IK Solve_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_Spine IK Solve_SubGraph.mmid`
- `Spine Match IK onto FK`: raw=`CR_Mannequin_Body/Function_Spine Match IK onto FK.txt`, structured=`CR_Mannequin_Body/Function_Spine Match IK onto FK.txt`, dot=`CR_Mannequin_Body/Function_Spine Match IK onto FK.dot`, mmid=`CR_Mannequin_Body/Function_Spine Match IK onto FK.mmid`
- `Spline From Element Setup_SubGraph`: raw=`CR_Mannequin_Body/Other_Spline From Element Setup_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_Spline From Element Setup_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_Spline From Element Setup_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_Spline From Element Setup_SubGraph.mmid`
- `Spline From Element_SubGraph`: raw=`CR_Mannequin_Body/Other_Spline From Element_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_Spline From Element_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_Spline From Element_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_Spline From Element_SubGraph.mmid`
- `UpVector_SubGraph`: raw=`CR_Mannequin_Body/Other_UpVector_SubGraph.txt`, structured=`CR_Mannequin_Body/Other_UpVector_SubGraph.txt`, dot=`CR_Mannequin_Body/Other_UpVector_SubGraph.dot`, mmid=`CR_Mannequin_Body/Other_UpVector_SubGraph.mmid`

## AI Conversion Notes
- Prefer `cpp_hint` on nodes when present.
- Keep Blueprint control-flow ordering identical in C++.
- Read `initialization_defaults` first to preserve constructor/CDO default behavior.
- `initialization_defaults` now includes class, component, inheritable override, timeline, and function-local defaults.
- For montage/input/collision/audio nodes, apply patterns from `BpToCppMap.yaml`.
- For input setup and bindings, cross-check `ProjectInputMappings.yaml` before inferring missing contexts or keys.

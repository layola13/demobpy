# -*- coding: utf-8 -*-
"""
UE Blueprint Export
path:    /Game/LevelPrototyping/Interactable/Target/BP_WobbleTarget.BP_WobbleTarget
Parent:  /Script/Engine.Actor
Type:    Normal
Schema:  1
"""
import json

# bp contains the full Blueprint structure in a single LLM-readable Python file.
bp = json.loads(r'''{
	"path": "/Game/LevelPrototyping/Interactable/Target/BP_WobbleTarget.BP_WobbleTarget",
	"parent": "/Script/Engine.Actor",
	"bp_type": "Normal",
	"name": "BP_WobbleTarget",
	"interfaces": [],
	"variables": [],
	"dispatchers": [],
	"components": [
		{
			"name": "DefaultSceneRoot",
			"class_name": "SceneComponent",
			"parent": "",
			"properties":
			{
				"Mobility": "Static"
			}
		},
		{
			"name": "Dummy",
			"class_name": "StaticMeshComponent",
			"parent": "DefaultSceneRoot",
			"properties":
			{
				"StaticMesh": "/Game/LevelPrototyping/Interactable/Target/Assets/SM_TargetBaseMesh.SM_TargetBaseMesh",
				"BodyInstance": "(ObjectType=ECC_PhysicsBody,CollisionProfileName=\"PhysicsActor\",bSimulatePhysics=True)",
				"RelativeLocation": "(X=-0.000000,Y=0.000000,Z=13.692373)"
			}
		},
		{
			"name": "PhysicsConstraint",
			"class_name": "PhysicsConstraintComponent",
			"parent": "DefaultSceneRoot",
			"properties":
			{
				"ConstraintInstance": "(ProfileInstance=(ConeLimit=(Swing1Motion=ACM_Limited,Swing2Motion=ACM_Limited),TwistLimit=(TwistMotion=ACM_Limited),AngularDrive=(TwistDrive=(Stiffness=100.000000),SwingDrive=(Stiffness=100.000000),SlerpDrive=(Stiffness=100.000000,bEnablePositionDrive=True))))"
			}
		},
		{
			"name": "BasePlate",
			"class_name": "StaticMeshComponent",
			"parent": "DefaultSceneRoot",
			"properties":
			{
				"StaticMesh": "/Game/LevelPrototyping/Meshes/SM_Cylinder.SM_Cylinder",
				"BodyInstance": "(LinearDamping=16.000000,AngularDamping=1.000000)",
				"RelativeLocation": "(X=-0.000001,Y=0.000000,Z=0.000000)",
				"RelativeScale3D": "(X=1.000000,Y=1.000000,Z=0.100000)"
			}
		}
	],
	"graphs": [
		{
			"name": "UserConstructionScript",
			"graph_type": "function",
			"inputs": [],
			"outputs": [],
			"is_pure": false,
			"category": "",
			"nodes": [
				{
					"uid": "95A1F90544E56BEC306FC2A18C41DE27",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "95A1F90544E56BEC306FC2A18C41DE27",
					"member_name": "None",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"then": "B30742084C67512D913430BF2BDA5CD2"
					}
				},
				{
					"uid": "6CA54FAE40882C8333CB33A51919B92A",
					"node_class": "K2Node_VariableGet",
					"pos_x": 16,
					"pos_y": 80,
					"node_guid": "6CA54FAE40882C8333CB33A51919B92A",
					"member_name": "PhysicsConstraint",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableType": "object/PhysicsConstraintComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"PhysicsConstraint": "CE8F60AF4FD99EE777D655A3EC5C62B1",
						"self": "726F937C4BE846A7819364B2BAEA723F"
					}
				},
				{
					"uid": "A5BC458E4F4A9D043FFA09A3F0F626A4",
					"node_class": "K2Node_CallFunction",
					"pos_x": 240,
					"pos_y": -16,
					"node_guid": "A5BC458E4F4A9D043FFA09A3F0F626A4",
					"member_name": "",
					"function_ref": "/Script/Engine.PhysicsConstraintComponent::SetConstrainedComponents",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"BoneName1": "None",
						"BoneName2": "None"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.PhysicsConstraintComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "79F1D03B4DA6163CB64F7AA22A495F15",
						"then": "B25A0EAB49C756BDF88D5BA075A0EE09",
						"self": "A8B641824BE2002E77B5429C33D92D48",
						"Component1": "4392C6B245266F93B0426D8020014970",
						"BoneName1": "0212C0804337CA7AEC318BBB08431A49",
						"Component2": "265D0E264AC51DC7AAB547BADED2B09E",
						"BoneName2": "69FA71D4454923C17F6586A41AE65505"
					}
				},
				{
					"uid": "647A016A4862BBA362C534B6FAC83940",
					"node_class": "K2Node_VariableGet",
					"pos_x": 32,
					"pos_y": 128,
					"node_guid": "647A016A4862BBA362C534B6FAC83940",
					"member_name": "BasePlate",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableType": "object/StaticMeshComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"BasePlate": "1266376D4CD6456E3F5C199B4DCBB853",
						"self": "A1E710B44A931323CCC81AA814EA1328"
					}
				},
				{
					"uid": "53550C8443C01473912B2BA419758EB7",
					"node_class": "K2Node_VariableGet",
					"pos_x": 48,
					"pos_y": 192,
					"node_guid": "53550C8443C01473912B2BA419758EB7",
					"member_name": "Dummy",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableType": "object/StaticMeshComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Dummy": "3C04E87B432EDFEE06FCEAB66B775026",
						"self": "1D5D4BAF4BAA4CD083EE108DFBE7356B"
					}
				}
			],
			"connections": [
				{
					"src_node": "95A1F90544E56BEC306FC2A18C41DE27",
					"src_pin": "then",
					"dst_node": "A5BC458E4F4A9D043FFA09A3F0F626A4",
					"dst_pin": "execute"
				},
				{
					"src_node": "6CA54FAE40882C8333CB33A51919B92A",
					"src_pin": "PhysicsConstraint",
					"dst_node": "A5BC458E4F4A9D043FFA09A3F0F626A4",
					"dst_pin": "self"
				},
				{
					"src_node": "647A016A4862BBA362C534B6FAC83940",
					"src_pin": "BasePlate",
					"dst_node": "A5BC458E4F4A9D043FFA09A3F0F626A4",
					"dst_pin": "Component1"
				},
				{
					"src_node": "53550C8443C01473912B2BA419758EB7",
					"src_pin": "Dummy",
					"dst_node": "A5BC458E4F4A9D043FFA09A3F0F626A4",
					"dst_pin": "Component2"
				}
			]
		},
		{
			"name": "EventGraph",
			"graph_type": "event_graph",
			"inputs": [],
			"outputs": [],
			"is_pure": false,
			"category": "",
			"nodes": [
				{
					"uid": "03B3991F4DBFF51C3FEE919F07834E04",
					"node_class": "K2Node_Event",
					"pos_x": 224,
					"pos_y": 464,
					"node_guid": "03B3991F4DBFF51C3FEE919F07834E04",
					"member_name": "ReceiveActorBeginOverlap",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"OutputDelegate": "633B2BEB4CB2FE33431AEC8CE4E6B039",
						"then": "3DDB8573461C5D849F9F34B2AC0860BC",
						"OtherActor": "5288CE1A4E264A2F4DC6F399B54CB5FC"
					}
				},
				{
					"uid": "ADB4FDDA4A0D81FEFB9DDB933153C90E",
					"node_class": "K2Node_Event",
					"pos_x": 224,
					"pos_y": 672,
					"node_guid": "ADB4FDDA4A0D81FEFB9DDB933153C90E",
					"member_name": "ReceiveTick",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"OutputDelegate": "CAA390AC488EC94856D5A6AB7CB2E32C",
						"then": "DA8BD3FD4C9042A51EE3EE91FE01839C",
						"DeltaSeconds": "200E00B446B3925EB903C68961FF6B85"
					}
				}
			],
			"connections": []
		}
	],
	"timelines": []
}''')

def get_blueprint_data():
    return json.loads(json.dumps(bp))

if __name__ == "__main__":
    print(json.dumps(bp, ensure_ascii=False, indent=2))
# -*- coding: utf-8 -*-
"""
UE Blueprint Export
path:    /Game/LevelPrototyping/Interactable/JumpPad/BP_JumpPad.BP_JumpPad
Parent:  /Script/Engine.Actor
Type:    Normal
Schema:  1
"""
import json

# bp contains the full Blueprint structure in a single LLM-readable Python file.
bp = json.loads(r'''{
	"path": "/Game/LevelPrototyping/Interactable/JumpPad/BP_JumpPad.BP_JumpPad",
	"parent": "/Script/Engine.Actor",
	"bp_type": "Normal",
	"name": "BP_JumpPad",
	"interfaces": [],
	"variables": [
		{
			"name": "Velocity",
			"type": "struct/Vector",
			"container": "single",
			"default": "0.000000,0.000000,800.000000",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Color Target",
			"type": "struct/LinearColor",
			"container": "single",
			"default": "(R=1.000000,G=1.000000,B=1.000000,A=1.000000)",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Exclusion Tag",
			"type": "name",
			"container": "single",
			"default": "Dead",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		}
	],
	"dispatchers": [],
	"components": [
		{
			"name": "DefaultSceneRoot",
			"class_name": "SceneComponent",
			"parent": "",
			"properties":
			{
			}
		},
		{
			"name": "Cylinder",
			"class_name": "StaticMeshComponent",
			"parent": "DefaultSceneRoot",
			"properties":
			{
				"StaticMesh": "/Game/LevelPrototyping/Meshes/SM_Cylinder.SM_Cylinder",
				"RelativeScale3D": "(X=1.755000,Y=1.755000,Z=0.025000)"
			}
		},
		{
			"name": "Sphere",
			"class_name": "SphereComponent",
			"parent": "DefaultSceneRoot",
			"properties":
			{
				"SphereRadius": "77.437134"
			}
		},
		{
			"name": "NS_JumpDemo",
			"class_name": "NiagaraComponent",
			"parent": "DefaultSceneRoot",
			"properties":
			{
				"Asset": "/Game/LevelPrototyping/Interactable/JumpPad/Assets/NS_JumpPad.NS_JumpPad",
				"OverrideParameters": "(UserParameterRedirects=(((Name=\"Color\",TypeDefHandle=(RegisteredTypeIndex=102)), (Name=\"User.Color\",TypeDefHandle=(RegisteredTypeIndex=102)))),SortedParameterOffsets=((Offset=0,Name=\"User.Color\",TypeDefHandle=(RegisteredTypeIndex=102))),ParameterData=(0,0,0,0,206,197,191,61,176,170,30,63,0,0,0,64))",
				"RelativeLocation": "(X=0.000000,Y=0.000000,Z=6.492067)"
			}
		},
		{
			"name": "PointLight",
			"class_name": "PointLightComponent",
			"parent": "DefaultSceneRoot",
			"properties":
			{
				"SourceRadius": "72.000000",
				"AttenuationRadius": "322.276154",
				"Intensity": "300.000000",
				"CastShadows": "False",
				"RelativeLocation": "(X=0.000000,Y=-0.000000,Z=44.909447)"
			}
		},
		{
			"name": "Cylinder1",
			"class_name": "StaticMeshComponent",
			"parent": "DefaultSceneRoot",
			"properties":
			{
				"StaticMesh": "/Game/LevelPrototyping/Meshes/SM_Cylinder.SM_Cylinder",
				"RelativeLocation": "(X=0.000001,Y=0.000000,Z=-0.757644)",
				"RelativeScale3D": "(X=1.300000,Y=1.300000,Z=0.064667)"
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
					"uid": "4DD5D2434EBA56AA0E628B9A25870266",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 25,
					"pos_y": -1,
					"node_guid": "4DD5D2434EBA56AA0E628B9A25870266",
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
						"then": "60CDB50F4BF06B78A2BBD7AD3B96D4B6"
					}
				},
				{
					"uid": "4EC0FF074BACA6E63AA76383FD49D599",
					"node_class": "K2Node_VariableGet",
					"pos_x": 64,
					"pos_y": 54,
					"node_guid": "4EC0FF074BACA6E63AA76383FD49D599",
					"member_name": "NS_JumpDemo",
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
						"VariableType": "object/NiagaraComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"NS_JumpDemo": "EBAE593744F19E4BD346A590F07FBF1F",
						"self": "4025C73B4814159AF716A0983785D88B"
					}
				},
				{
					"uid": "37113C514AEFB0CAA1679C8EEDC7289D",
					"node_class": "K2Node_CallFunction",
					"pos_x": 256,
					"pos_y": -16,
					"node_guid": "37113C514AEFB0CAA1679C8EEDC7289D",
					"member_name": "",
					"function_ref": "/Script/Niagara.NiagaraComponent::SetVariableLinearColor",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"InVariableName": "Color"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Niagara.NiagaraComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "2DD1835149D5F4D8CB8FA399067D3AF6",
						"then": "35DFE9904B9C8C7D0D612E969A81A9AB",
						"self": "EBB971854954CB280BF869AE8FBFBAF6",
						"InVariableName": "4D25DBD148711AAA774EC4BA3102A8B8",
						"InValue": "3BCB26324960AF253C52078B956E3A75"
					}
				},
				{
					"uid": "F5635B5245BC8B4E25E9798681ACB2D7",
					"node_class": "K2Node_VariableGet",
					"pos_x": 71,
					"pos_y": 119,
					"node_guid": "F5635B5245BC8B4E25E9798681ACB2D7",
					"member_name": "Color Target",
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
						"VariableGuid": "1A09BC084B33F4232A6D9E9324F6DB08",
						"VariableType": "struct/LinearColor",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Color Target": "664303EF4D0957E14F939F9CC3B05A12",
						"self": "D1D3D75D45702A297034AF824125E8D3"
					}
				},
				{
					"uid": "0A8BB2FD40D016B9CD208A98890B9195",
					"node_class": "K2Node_VariableGet",
					"pos_x": 656,
					"pos_y": 176,
					"node_guid": "0A8BB2FD40D016B9CD208A98890B9195",
					"member_name": "PointLight",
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
						"VariableType": "object/PointLightComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"PointLight": "E004F762455883850BC5E9B6331D840B",
						"self": "A6A44B6E4D69323011338B8F45A66B8B"
					}
				},
				{
					"uid": "CB43E010495232E290FAEBAFB182A5A6",
					"node_class": "K2Node_CallFunction",
					"pos_x": 656,
					"pos_y": -16,
					"node_guid": "CB43E010495232E290FAEBAFB182A5A6",
					"member_name": "",
					"function_ref": "/Script/Engine.LightComponent::SetLightColor",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"bSRGB": "true"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.LightComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "7537D0F04C0A1B6EC2488BB2EF856D97",
						"then": "461BB58847C88BBF057C12BDABA88116",
						"self": "AE7DF5C145DF1916F46E65B5DAA1660A",
						"NewLightColor": "24CFDCA54CBA1A3D4F0CA498EA1CB7D4",
						"bSRGB": "72DA3C7342E0EC92B2DF2E8CE20D8344"
					}
				},
				{
					"uid": "99096827488434F9097565AA0956B7F1",
					"node_class": "K2Node_VariableGet",
					"pos_x": 944,
					"pos_y": 176,
					"node_guid": "99096827488434F9097565AA0956B7F1",
					"member_name": "Cylinder1",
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
						"Cylinder1": "212EE13D47E1FC56B83ACDA58A18BDBD",
						"self": "B9FD34BD4FEE649E5DAB6EA241429D76"
					}
				},
				{
					"uid": "905E1EF04533CE5D95D8268F8070B1B1",
					"node_class": "K2Node_CallFunction",
					"pos_x": 928,
					"pos_y": -16,
					"node_guid": "905E1EF04533CE5D95D8268F8070B1B1",
					"member_name": "",
					"function_ref": "/Script/Engine.PrimitiveComponent::SetDefaultCustomPrimitiveDataFloat",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"DataIndex": "0",
						"Value": "1.000000"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.PrimitiveComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "B883EEEE4CFF929D846ED19CA5E061E7",
						"then": "A7392B6E45CF8D178F9F4B9CE61C5FAE",
						"self": "51352A954EB765EC40FD50BD2C11AC93",
						"DataIndex": "68D3CFC0465986CCE7101889FC2142A1",
						"Value": "E224E5F9412D8DDD50B56989B9D63DDC"
					}
				},
				{
					"uid": "3EA3E28B47EAAB158BE37D98999F2B52",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1008,
					"pos_y": 256,
					"node_guid": "3EA3E28B47EAAB158BE37D98999F2B52",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::MakeVector4",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetMathLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"self": "CBF6A1344DB7444C4D694C9CE308A93F",
						"X": "C5A9F15349E437220DD516928F6F2936",
						"Y": "7760939149CA9FB5F3329398F4A9D32F",
						"Z": "31F017EC472238CCA00578B77EDA784E",
						"W": "339D8E5A4A03422837CE91A1F6B79BA3",
						"ReturnValue": "FD09F7324641671D983B5DBDE341B16F"
					}
				},
				{
					"uid": "5E3F4CC9479C9DF550B65589E9A2582A",
					"node_class": "K2Node_CallFunction",
					"pos_x": 320,
					"pos_y": 256,
					"node_guid": "5E3F4CC9479C9DF550B65589E9A2582A",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::BreakColor",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetMathLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"self": "E5BFB52B40F403E4C68479A0C16FC120",
						"InColor": "4F42FECD4F69B02AC9A0C1AE39B28AE2",
						"R": "715745A2484FFF41FF1E3D94863265F1",
						"G": "A27B9D3C41B69EE720C71EAFFC31B398",
						"B": "5F4A76E247D84EC86410E5BEE9FB632F",
						"A": "C8969EDB43EFEA5DBABE9898E10803EA"
					}
				},
				{
					"uid": "4908F98E43F4DF031CC9AD9542080BEE",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1264,
					"pos_y": -16,
					"node_guid": "4908F98E43F4DF031CC9AD9542080BEE",
					"member_name": "",
					"function_ref": "/Script/Engine.PrimitiveComponent::SetDefaultCustomPrimitiveDataVector4",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"DataIndex": "1"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.PrimitiveComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "865560F045379A05BB76D4821F099B96",
						"then": "8CACEA5D422CEC621A59798C32602E85",
						"self": "6D7B453841C512EED8FB7F8AFC6515E2",
						"DataIndex": "0286ABD44204C74314CB1EAA403F0560",
						"Value": "588A598546821AED33E182A43CD6B29E"
					}
				}
			],
			"connections": [
				{
					"src_node": "4DD5D2434EBA56AA0E628B9A25870266",
					"src_pin": "then",
					"dst_node": "37113C514AEFB0CAA1679C8EEDC7289D",
					"dst_pin": "execute"
				},
				{
					"src_node": "4EC0FF074BACA6E63AA76383FD49D599",
					"src_pin": "NS_JumpDemo",
					"dst_node": "37113C514AEFB0CAA1679C8EEDC7289D",
					"dst_pin": "self"
				},
				{
					"src_node": "37113C514AEFB0CAA1679C8EEDC7289D",
					"src_pin": "then",
					"dst_node": "CB43E010495232E290FAEBAFB182A5A6",
					"dst_pin": "execute"
				},
				{
					"src_node": "F5635B5245BC8B4E25E9798681ACB2D7",
					"src_pin": "Color Target",
					"dst_node": "37113C514AEFB0CAA1679C8EEDC7289D",
					"dst_pin": "InValue"
				},
				{
					"src_node": "F5635B5245BC8B4E25E9798681ACB2D7",
					"src_pin": "Color Target",
					"dst_node": "CB43E010495232E290FAEBAFB182A5A6",
					"dst_pin": "NewLightColor"
				},
				{
					"src_node": "F5635B5245BC8B4E25E9798681ACB2D7",
					"src_pin": "Color Target",
					"dst_node": "5E3F4CC9479C9DF550B65589E9A2582A",
					"dst_pin": "InColor"
				},
				{
					"src_node": "0A8BB2FD40D016B9CD208A98890B9195",
					"src_pin": "PointLight",
					"dst_node": "CB43E010495232E290FAEBAFB182A5A6",
					"dst_pin": "self"
				},
				{
					"src_node": "CB43E010495232E290FAEBAFB182A5A6",
					"src_pin": "then",
					"dst_node": "905E1EF04533CE5D95D8268F8070B1B1",
					"dst_pin": "execute"
				},
				{
					"src_node": "99096827488434F9097565AA0956B7F1",
					"src_pin": "Cylinder1",
					"dst_node": "905E1EF04533CE5D95D8268F8070B1B1",
					"dst_pin": "self"
				},
				{
					"src_node": "99096827488434F9097565AA0956B7F1",
					"src_pin": "Cylinder1",
					"dst_node": "4908F98E43F4DF031CC9AD9542080BEE",
					"dst_pin": "self"
				},
				{
					"src_node": "905E1EF04533CE5D95D8268F8070B1B1",
					"src_pin": "then",
					"dst_node": "4908F98E43F4DF031CC9AD9542080BEE",
					"dst_pin": "execute"
				},
				{
					"src_node": "3EA3E28B47EAAB158BE37D98999F2B52",
					"src_pin": "ReturnValue",
					"dst_node": "4908F98E43F4DF031CC9AD9542080BEE",
					"dst_pin": "Value"
				},
				{
					"src_node": "5E3F4CC9479C9DF550B65589E9A2582A",
					"src_pin": "R",
					"dst_node": "3EA3E28B47EAAB158BE37D98999F2B52",
					"dst_pin": "X"
				},
				{
					"src_node": "5E3F4CC9479C9DF550B65589E9A2582A",
					"src_pin": "G",
					"dst_node": "3EA3E28B47EAAB158BE37D98999F2B52",
					"dst_pin": "Y"
				},
				{
					"src_node": "5E3F4CC9479C9DF550B65589E9A2582A",
					"src_pin": "B",
					"dst_node": "3EA3E28B47EAAB158BE37D98999F2B52",
					"dst_pin": "Z"
				},
				{
					"src_node": "5E3F4CC9479C9DF550B65589E9A2582A",
					"src_pin": "A",
					"dst_node": "3EA3E28B47EAAB158BE37D98999F2B52",
					"dst_pin": "W"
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
					"uid": "A1466C3D4235C5F45AB085B85ABB1B63",
					"node_class": "K2Node_Event",
					"pos_x": -112,
					"pos_y": 160,
					"node_guid": "A1466C3D4235C5F45AB085B85ABB1B63",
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
						"OutputDelegate": "0903ED5D43FD9BA494BA7FBF66B1FA41",
						"then": "9955BAD24BE1B67EB4EDE0AD51B3B80D",
						"OtherActor": "4312C08B484DFE600F2D83BD8221CD89"
					}
				},
				{
					"uid": "5C93F67D442E268359A62DA8A5BCA046",
					"node_class": "K2Node_DynamicCast",
					"pos_x": 1136,
					"pos_y": 160,
					"node_guid": "5C93F67D442E268359A62DA8A5BCA046",
					"member_name": "",
					"function_ref": "",
					"target_type": "/Script/Engine.Character",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"TargetType": "/Script/Engine.Character"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "99D42C804E71B7E080956EADBBC49312",
						"then": "4B1E119C41B29AAE7B9EA68AA531E4F9",
						"CastFailed": "1A9C5CF94AAF3BEAE9E48685173BBB48",
						"Object": "8111ECFD49D45793DEE4A6B0184372F0",
						"AsCharacter": "752468A54D858B7EC4941BB6BD966A11",
						"bSuccess": "EC717A1E4B192B2E340402B149AFED67"
					}
				},
				{
					"uid": "AEADBF704E526AB44C32CA8C9E9E43DB",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1568,
					"pos_y": 368,
					"node_guid": "AEADBF704E526AB44C32CA8C9E9E43DB",
					"member_name": "Velocity",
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
						"VariableGuid": "6F5E8DA04FEDEA041AA4E28F2DC026B1",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Velocity": "83EA9B6C4A2ADB840A53F88E20AECED1",
						"self": "CB6EDC1F41511E8509901C846280A4C5"
					}
				},
				{
					"uid": "939B53014FAFD144E5BD9180AE09A9DD",
					"node_class": "K2Node_CallFunction",
					"pos_x": 640,
					"pos_y": 304,
					"node_guid": "939B53014FAFD144E5BD9180AE09A9DD",
					"member_name": "",
					"function_ref": "ActorHasTag",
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
						"self": "4EBFBD4242FF5E52D05529A8CB97C733",
						"Tag": "18CE50C3451773A33245A291A7B7BB53",
						"ReturnValue": "C83A3BCC4518947ADF0983BE2D2D4AFD"
					}
				},
				{
					"uid": "1663F939438A6BB1C581A8A975AAA758",
					"node_class": "K2Node_VariableGet",
					"pos_x": 464,
					"pos_y": 416,
					"node_guid": "1663F939438A6BB1C581A8A975AAA758",
					"member_name": "Exclusion Tag",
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
						"VariableGuid": "2C1DAB47408855DB6A38169C595C4220",
						"VariableType": "name",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Exclusion Tag": "2969740C4E563C8FD3CFF69315945A94",
						"self": "3FCFE6714C01CEDF46A9D899CE8E7FAA"
					}
				},
				{
					"uid": "7C6E102B4F212792A297BBBFD611F20A",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 896,
					"pos_y": 160,
					"node_guid": "7C6E102B4F212792A297BBBFD611F20A",
					"member_name": "",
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
						"True": "then",
						"False": "else"
					},
					"pin_ids":
					{
						"execute": "A1EB17994902F171FEB7FDA490E46796",
						"Condition": "CF629320466CC5975A06539EDA4E854C",
						"True": "A862521D4C0C5291E2F6A9AB5061498A",
						"False": "E51DDD7B4F1F5827A905BB84EC6BC67A"
					}
				},
				{
					"uid": "0E9BBB9148398F97E48ACC9565A9C9BF",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1552,
					"pos_y": 144,
					"node_guid": "0E9BBB9148398F97E48ACC9565A9C9BF",
					"member_name": "",
					"function_ref": "/Script/Engine.Character::LaunchCharacter",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"bXYOverride": "false",
						"bZOverride": "true"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.Character"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "1E8AF02545905A5257376BA714F4461F",
						"then": "0F26133542EA3DA75D9AEC9C158DBD80",
						"self": "842BEB364A08D5BB948D11AF7F2149A3",
						"LaunchVelocity": "601479BC4017EC3629470E86ADD5BA79",
						"bXYOverride": "B3ED77724ACBFD9BA1E125BAE740C4C7",
						"bZOverride": "560824E44DEAA399F7590D9B036D9A19"
					}
				}
			],
			"connections": [
				{
					"src_node": "A1466C3D4235C5F45AB085B85ABB1B63",
					"src_pin": "then",
					"dst_node": "7C6E102B4F212792A297BBBFD611F20A",
					"dst_pin": "execute"
				},
				{
					"src_node": "A1466C3D4235C5F45AB085B85ABB1B63",
					"src_pin": "OtherActor",
					"dst_node": "939B53014FAFD144E5BD9180AE09A9DD",
					"dst_pin": "self"
				},
				{
					"src_node": "5C93F67D442E268359A62DA8A5BCA046",
					"src_pin": "then",
					"dst_node": "0E9BBB9148398F97E48ACC9565A9C9BF",
					"dst_pin": "execute"
				},
				{
					"src_node": "5C93F67D442E268359A62DA8A5BCA046",
					"src_pin": "AsCharacter",
					"dst_node": "0E9BBB9148398F97E48ACC9565A9C9BF",
					"dst_pin": "self"
				},
				{
					"src_node": "AEADBF704E526AB44C32CA8C9E9E43DB",
					"src_pin": "Velocity",
					"dst_node": "0E9BBB9148398F97E48ACC9565A9C9BF",
					"dst_pin": "LaunchVelocity"
				},
				{
					"src_node": "939B53014FAFD144E5BD9180AE09A9DD",
					"src_pin": "ReturnValue",
					"dst_node": "7C6E102B4F212792A297BBBFD611F20A",
					"dst_pin": "Condition"
				},
				{
					"src_node": "1663F939438A6BB1C581A8A975AAA758",
					"src_pin": "Exclusion Tag",
					"dst_node": "939B53014FAFD144E5BD9180AE09A9DD",
					"dst_pin": "Tag"
				},
				{
					"src_node": "7C6E102B4F212792A297BBBFD611F20A",
					"src_pin": "else",
					"dst_node": "5C93F67D442E268359A62DA8A5BCA046",
					"dst_pin": "execute"
				}
			]
		}
	],
	"timelines": []
}''')

def get_blueprint_data():
    return json.loads(json.dumps(bp))

if __name__ == "__main__":
    print(json.dumps(bp, ensure_ascii=False, indent=2))
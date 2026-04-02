# -*- coding: utf-8 -*-
"""
UE Blueprint Export
path:    /Game/LevelPrototyping/Interactable/Door/BP_DoorFrame.BP_DoorFrame
Parent:  /Script/Engine.Actor
Type:    Normal
Schema:  1
"""
import json

# bp contains the full Blueprint structure in a single LLM-readable Python file.
bp = json.loads(r'''{
	"path": "/Game/LevelPrototyping/Interactable/Door/BP_DoorFrame.BP_DoorFrame",
	"parent": "/Script/Engine.Actor",
	"bp_type": "Normal",
	"name": "BP_DoorFrame",
	"interfaces": [],
	"variables": [
		{
			"name": "Door Size",
			"type": "struct/Vector",
			"container": "single",
			"default": "400.000000,100.000000,400.000000",
			"category": "Door",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": "true"
		},
		{
			"name": "Door Frame",
			"type": "bool",
			"container": "single",
			"default": "True",
			"category": "Door Frame",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Door Frame Scale",
			"type": "real/double",
			"container": "single",
			"default": "1.000000",
			"category": "Door Frame",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Door",
			"type": "object/StaticMeshComponent",
			"container": "single",
			"default": "None",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Closed Position",
			"type": "struct/Vector",
			"container": "single",
			"default": "0.000000,0.000000,0.000000",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Door Detection Adjust",
			"type": "struct/Vector",
			"container": "single",
			"default": "100.000000,400.000000,0.000000",
			"category": "Door",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Door Thickness",
			"type": "real/double",
			"container": "single",
			"default": "0.200000",
			"category": "Door",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Split Door",
			"type": "bool",
			"container": "single",
			"default": "False",
			"category": "Door",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Door Frame Overide Material",
			"type": "object/MaterialInterface",
			"container": "single",
			"default": "None",
			"category": "Door Frame",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Add Door",
			"type": "bool",
			"container": "single",
			"default": "True",
			"category": "Door",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Door2",
			"type": "object/StaticMeshComponent",
			"container": "single",
			"default": "None",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Closed Position_0",
			"type": "struct/Vector",
			"container": "single",
			"default": "0.000000,0.000000,0.000000",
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
			"name": "Box",
			"class_name": "BoxComponent",
			"parent": "DefaultSceneRoot",
			"properties":
			{
				"BodyInstance": "(CollisionProfileName=\"Custom\",CollisionResponses=(ResponseArray=((Channel=\"WorldStatic\",Response=ECR_Ignore),(Channel=\"WorldDynamic\",Response=ECR_Ignore),(Channel=\"Pawn\",Response=ECR_Overlap),(Channel=\"Visibility\",Response=ECR_Ignore),(Channel=\"Camera\",Response=ECR_Ignore),(Channel=\"PhysicsBody\",Response=ECR_Ignore),(Channel=\"Vehicle\",Response=ECR_Ignore),(Channel=\"Destructible\",Response=ECR_Ignore))))"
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
					"uid": "07D8CEE64D8F03943476368BD1759C3C",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 16,
					"pos_y": -160,
					"node_guid": "07D8CEE64D8F03943476368BD1759C3C",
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
						"then": "DA67441145CA6E81FCB6C1A77E17266E"
					}
				},
				{
					"uid": "69255C9140A5A161C516A3AE07179EC4",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1376,
					"pos_y": -841,
					"node_guid": "69255C9140A5A161C516A3AE07179EC4",
					"member_name": "Door Size",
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
						"VariableGuid": "443A41BF4ED832E03CA562BC278E43EC",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Size": "DFA6E6C24E27F0F9F35F358CBDAD8CD3",
						"self": "74ACB97C4D557717F2464B926C0ABDCD"
					}
				},
				{
					"uid": "9CF3E56E4A2EBB1EE08EFDAF88B4376F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2240,
					"pos_y": -864,
					"node_guid": "9CF3E56E4A2EBB1EE08EFDAF88B4376F",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::MakeTransform",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"Location": "0, 0, 0",
						"Location_Y": "0.0",
						"Rotation": "0.000000,180.000000,0.000000"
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
						"self": "A06CCA5143F0039E229442B6213E5200",
						"Location": "42F2BB2245D6AAD927FB7AAE712A31AD",
						"Location_X": "E62CE22B4870915BF9E740A51FA888FE",
						"Location_Y": "A8D572294FDBE67A99DA36899856E104",
						"Location_Z": "F9AB6A084799924A4DB796B566FF46D0",
						"Rotation": "066ABE9545885EB7561CA08E17DBA8A4",
						"Scale": "2486BDDE42B80EF7DEA50D806C80BD91",
						"ReturnValue": "4BB2A30B4D3E1FD6D92325940268F2FF"
					}
				},
				{
					"uid": "7B927AD6478B039FAC6008A2F4FE59BF",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1584,
					"pos_y": -864,
					"node_guid": "7B927AD6478B039FAC6008A2F4FE59BF",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::BreakVector",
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
						"self": "23F5282A48A7812CFB8E329B33FB3ADA",
						"InVec": "90C7FA794F18B8E87BB17D90599ECC48",
						"X": "78FAFD3448C1BCEA0A60D6ABC659E6CC",
						"Y": "1AFAE11E4F26D75E248C48AD5F8A1AF2",
						"Z": "0510E9E740535292351D609A69998284"
					}
				},
				{
					"uid": "3B7A19E542697660D815C1BA35C08A2D",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 2016,
					"pos_y": -608,
					"node_guid": "3B7A19E542697660D815C1BA35C08A2D",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Multiply_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "-1.000000"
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
						"A": "53A64A3744F3372CBBD620836141646E",
						"B": "68B85CB74D7A28F3C42961A05B549AC6",
						"ReturnValue": "53EA5D604B1897AFFEFC31BF09BBE2E6"
					}
				},
				{
					"uid": "1343235D44D7E0186CF186A75270D43D",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2256,
					"pos_y": -624,
					"node_guid": "1343235D44D7E0186CF186A75270D43D",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::MakeTransform",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"Location": "0, 0, 0",
						"Location_Y": "0.0",
						"Rotation": "0, 0, 0"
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
						"self": "A06CCA5143F0039E229442B6213E5200",
						"Location": "42F2BB2245D6AAD927FB7AAE712A31AD",
						"Location_X": "2D4CA12849513C8429A270884CEBBA81",
						"Location_Y": "3AC1730447B3C7A4767A1886696BD2DD",
						"Location_Z": "30625B174C7E7CD732CE439B4AC71A66",
						"Rotation": "066ABE9545885EB7561CA08E17DBA8A4",
						"Scale": "2486BDDE42B80EF7DEA50D806C80BD91",
						"ReturnValue": "4BB2A30B4D3E1FD6D92325940268F2FF"
					}
				},
				{
					"uid": "AACD76FC44B2F703BCF187A74E0704A5",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4186,
					"pos_y": -990,
					"node_guid": "AACD76FC44B2F703BCF187A74E0704A5",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::MakeTransform",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"Location": "0, 0, 0",
						"Location_X": "0.0",
						"Location_Y": "0.0",
						"Rotation": "0, 0, 0",
						"Scale": "1.000000,1.000000,1.000000"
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
						"self": "1ABD2D534FD1F06101309A91911F2F89",
						"Location": "954D504A4671878F8151E6B56C99306B",
						"Location_X": "580A36C84AC4E0CF67EAF092AA8241AD",
						"Location_Y": "6E08D15D4C843EF06D604387AA019C04",
						"Location_Z": "3ACE53CF4A118037F57D02AA9C68A473",
						"Rotation": "8A47B18242684D01F6C2D59DEE661B77",
						"Scale": "D0A4019544BD59158AAB25B3E446AF90",
						"Scale_X": "A8FB589244E438886684B3B5B6D7B02F",
						"Scale_Y": "66CBEF494310A86F819430B3E5E704E9",
						"Scale_Z": "327900CA486EEED65C9D2F96D7A564F8",
						"ReturnValue": "AE8A8D004D77D88D275FABA2D0D7CD2F"
					}
				},
				{
					"uid": "57E668C447E95EAC4B1D5DBF7C09C2C5",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3962,
					"pos_y": -846,
					"node_guid": "57E668C447E95EAC4B1D5DBF7C09C2C5",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "100.000000"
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
						"A": "3A270C88410929733610B591B7E9150B",
						"B": "EA3E7428472FA0B7183FEBA5399E4139",
						"ReturnValue": "4D82E5C745B2BBA26610ABA001B382A5"
					}
				},
				{
					"uid": "AD80C8A840763CA194D0F4979DB7A490",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3626,
					"pos_y": -958,
					"node_guid": "AD80C8A840763CA194D0F4979DB7A490",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Abs",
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
						"self": "6621741F40B2072B20D7068545B6A58F",
						"A": "99233FD54A9D141B3FB5D6897B6A4ED4",
						"ReturnValue": "6759DEEE459E3D4ED8BB4F8E75B1BACF"
					}
				},
				{
					"uid": "C77F426D459F7BD7E57022BD70048EB1",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3786,
					"pos_y": -846,
					"node_guid": "C77F426D459F7BD7E57022BD70048EB1",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Subtract_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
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
						"A": "224753404B668D8E85DD709B6BAAF24C",
						"B": "C49E15F84C5644A6786CC48C66CAD372",
						"ReturnValue": "D55657754C274B7AEBDB63A39052E0D5"
					}
				},
				{
					"uid": "730311064465DAF7BD7D0DB30874829E",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3466,
					"pos_y": -558,
					"node_guid": "730311064465DAF7BD7D0DB30874829E",
					"member_name": "Door Size",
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
						"VariableGuid": "443A41BF4ED832E03CA562BC278E43EC",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
						"X": "Door Size_X",
						"Y": "Door Size_Y",
						"Z": "Door Size_Z"
					},
					"pin_ids":
					{
						"Door Size": "DFA6E6C24E27F0F9F35F358CBDAD8CD3",
						"X": "BCB4ACC0497436D853C5B68CBF835276",
						"Y": "551E5CFE4828EDF1C17BA1ADFEE10BD4",
						"Z": "08EC6FB444D5F85961C9A6B88DEF3DFA",
						"self": "74ACB97C4D557717F2464B926C0ABDCD"
					}
				},
				{
					"uid": "4FBE655A4CC996EB7D7AF1B0AED39340",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4202,
					"pos_y": -581,
					"node_guid": "4FBE655A4CC996EB7D7AF1B0AED39340",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::MakeTransform",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"Location": "0, 0, 0",
						"Location_Y": "0.0",
						"Rotation": "-90.000000,0.000000,0.000000",
						"Scale": "1.000000,1.000000,1.000000"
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
						"self": "1ABD2D534FD1F06101309A91911F2F89",
						"Location": "954D504A4671878F8151E6B56C99306B",
						"Location_X": "580A36C84AC4E0CF67EAF092AA8241AD",
						"Location_Y": "6E08D15D4C843EF06D604387AA019C04",
						"Location_Z": "3ACE53CF4A118037F57D02AA9C68A473",
						"Rotation": "8A47B18242684D01F6C2D59DEE661B77",
						"Scale": "D0A4019544BD59158AAB25B3E446AF90",
						"Scale_X": "A8FB589244E438886684B3B5B6D7B02F",
						"Scale_Y": "66CBEF494310A86F819430B3E5E704E9",
						"Scale_Z": "327900CA486EEED65C9D2F96D7A564F8",
						"ReturnValue": "AE8A8D004D77D88D275FABA2D0D7CD2F"
					}
				},
				{
					"uid": "31776F18417AD63D6FF5BCB59BD1D77E",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3974,
					"pos_y": -382,
					"node_guid": "31776F18417AD63D6FF5BCB59BD1D77E",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "200.000000"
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
						"A": "3A270C88410929733610B591B7E9150B",
						"B": "EA3E7428472FA0B7183FEBA5399E4139",
						"ReturnValue": "4D82E5C745B2BBA26610ABA001B382A5"
					}
				},
				{
					"uid": "5FD980B6462AD14988290CBBFD32792C",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3640,
					"pos_y": -447,
					"node_guid": "5FD980B6462AD14988290CBBFD32792C",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Abs",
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
						"self": "6621741F40B2072B20D7068545B6A58F",
						"A": "99233FD54A9D141B3FB5D6897B6A4ED4",
						"ReturnValue": "6759DEEE459E3D4ED8BB4F8E75B1BACF"
					}
				},
				{
					"uid": "5CEF4BDF4BEF3E7AF323B7B14A72146A",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3818,
					"pos_y": -430,
					"node_guid": "5CEF4BDF4BEF3E7AF323B7B14A72146A",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Subtract_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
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
						"A": "224753404B668D8E85DD709B6BAAF24C",
						"B": "C49E15F84C5644A6786CC48C66CAD372",
						"ReturnValue": "D55657754C274B7AEBDB63A39052E0D5"
					}
				},
				{
					"uid": "04A706CB4A99EA55F1CE94A6BE2C5D3D",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3989,
					"pos_y": -446,
					"node_guid": "04A706CB4A99EA55F1CE94A6BE2C5D3D",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "2.000000"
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
						"A": "3A270C88410929733610B591B7E9150B",
						"B": "EA3E7428472FA0B7183FEBA5399E4139",
						"ReturnValue": "4D82E5C745B2BBA26610ABA001B382A5"
					}
				},
				{
					"uid": "669BB13047651BD0E85F9A98699D652C",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3466,
					"pos_y": -254,
					"node_guid": "669BB13047651BD0E85F9A98699D652C",
					"member_name": "Door Size",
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
						"VariableGuid": "443A41BF4ED832E03CA562BC278E43EC",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
						"X": "Door Size_X",
						"Y": "Door Size_Y",
						"Z": "Door Size_Z"
					},
					"pin_ids":
					{
						"Door Size": "DFA6E6C24E27F0F9F35F358CBDAD8CD3",
						"X": "BCB4ACC0497436D853C5B68CBF835276",
						"Y": "551E5CFE4828EDF1C17BA1ADFEE10BD4",
						"Z": "08EC6FB444D5F85961C9A6B88DEF3DFA",
						"self": "74ACB97C4D557717F2464B926C0ABDCD"
					}
				},
				{
					"uid": "01DD5E95440D410BF997D5AD86BAD9E9",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4202,
					"pos_y": -254,
					"node_guid": "01DD5E95440D410BF997D5AD86BAD9E9",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::MakeTransform",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"Location": "0, 0, 0",
						"Location_Y": "0.0",
						"Rotation": "90.000000,0.000000,0.000000",
						"Scale": "1.000000,1.000000,1.000000"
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
						"self": "1ABD2D534FD1F06101309A91911F2F89",
						"Location": "954D504A4671878F8151E6B56C99306B",
						"Location_X": "580A36C84AC4E0CF67EAF092AA8241AD",
						"Location_Y": "6E08D15D4C843EF06D604387AA019C04",
						"Location_Z": "3ACE53CF4A118037F57D02AA9C68A473",
						"Rotation": "8A47B18242684D01F6C2D59DEE661B77",
						"Scale": "D0A4019544BD59158AAB25B3E446AF90",
						"Scale_X": "A8FB589244E438886684B3B5B6D7B02F",
						"Scale_Y": "66CBEF494310A86F819430B3E5E704E9",
						"Scale_Z": "327900CA486EEED65C9D2F96D7A564F8",
						"ReturnValue": "AE8A8D004D77D88D275FABA2D0D7CD2F"
					}
				},
				{
					"uid": "DA36EF464BA15DFF4F0013A5707CFE8A",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3969,
					"pos_y": -94,
					"node_guid": "DA36EF464BA15DFF4F0013A5707CFE8A",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "200.000000"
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
						"A": "3A270C88410929733610B591B7E9150B",
						"B": "EA3E7428472FA0B7183FEBA5399E4139",
						"ReturnValue": "4D82E5C745B2BBA26610ABA001B382A5"
					}
				},
				{
					"uid": "39EE7B6341DD258E42B5CE8C26945CD0",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3642,
					"pos_y": -142,
					"node_guid": "39EE7B6341DD258E42B5CE8C26945CD0",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Abs",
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
						"self": "6621741F40B2072B20D7068545B6A58F",
						"A": "99233FD54A9D141B3FB5D6897B6A4ED4",
						"ReturnValue": "6759DEEE459E3D4ED8BB4F8E75B1BACF"
					}
				},
				{
					"uid": "4491D82A4D1512CE3B3D0AB274C48354",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3818,
					"pos_y": -142,
					"node_guid": "4491D82A4D1512CE3B3D0AB274C48354",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Subtract_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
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
						"A": "224753404B668D8E85DD709B6BAAF24C",
						"B": "C49E15F84C5644A6786CC48C66CAD372",
						"ReturnValue": "D55657754C274B7AEBDB63A39052E0D5"
					}
				},
				{
					"uid": "8C6D57A748FBF01B1359AEB64DE1BDDF",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3984,
					"pos_y": -174,
					"node_guid": "8C6D57A748FBF01B1359AEB64DE1BDDF",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "2.000000"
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
						"A": "3A270C88410929733610B591B7E9150B",
						"B": "EA3E7428472FA0B7183FEBA5399E4139",
						"ReturnValue": "4D82E5C745B2BBA26610ABA001B382A5"
					}
				},
				{
					"uid": "D6AC4A6E4315BD7A61C9F2BEEAB50B7C",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3978,
					"pos_y": -254,
					"node_guid": "D6AC4A6E4315BD7A61C9F2BEEAB50B7C",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Multiply_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "-1.000000"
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
						"A": "53A64A3744F3372CBBD620836141646E",
						"B": "68B85CB74D7A28F3C42961A05B549AC6",
						"ReturnValue": "53EA5D604B1897AFFEFC31BF09BBE2E6"
					}
				},
				{
					"uid": "91BA46F2482F73CEA47065846F480AB5",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1808,
					"pos_y": -448,
					"node_guid": "91BA46F2482F73CEA47065846F480AB5",
					"member_name": "Door Frame Scale",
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
						"VariableGuid": "A1E14F9147DA16DF8A1E3EBABFDF5B9D",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Frame Scale": "5E17C54F44ED8AA63B7E6BADDAB6EE98",
						"self": "3BD04E1F42637C0E4FB3E38E66373769"
					}
				},
				{
					"uid": "A6AB45314E73A4BB8682D69ED08FC45E",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3978,
					"pos_y": -686,
					"node_guid": "A6AB45314E73A4BB8682D69ED08FC45E",
					"member_name": "Door Frame Scale",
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
						"VariableGuid": "A1E14F9147DA16DF8A1E3EBABFDF5B9D",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Frame Scale": "5E17C54F44ED8AA63B7E6BADDAB6EE98",
						"self": "3BD04E1F42637C0E4FB3E38E66373769"
					}
				},
				{
					"uid": "E705B5074FE8989D720D85B96CE00DCA",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3994,
					"pos_y": -302,
					"node_guid": "E705B5074FE8989D720D85B96CE00DCA",
					"member_name": "Door Frame Scale",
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
						"VariableGuid": "A1E14F9147DA16DF8A1E3EBABFDF5B9D",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Frame Scale": "5E17C54F44ED8AA63B7E6BADDAB6EE98",
						"self": "3BD04E1F42637C0E4FB3E38E66373769"
					}
				},
				{
					"uid": "AC90E98940A179F0787D6BAF407C921D",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3989,
					"pos_y": 66,
					"node_guid": "AC90E98940A179F0787D6BAF407C921D",
					"member_name": "Door Frame Scale",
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
						"VariableGuid": "A1E14F9147DA16DF8A1E3EBABFDF5B9D",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Frame Scale": "5E17C54F44ED8AA63B7E6BADDAB6EE98",
						"self": "3BD04E1F42637C0E4FB3E38E66373769"
					}
				},
				{
					"uid": "55E574A842CD07D163ADF3A77DED7247",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3658,
					"pos_y": -14,
					"node_guid": "55E574A842CD07D163ADF3A77DED7247",
					"member_name": "Door Frame Scale",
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
						"VariableGuid": "A1E14F9147DA16DF8A1E3EBABFDF5B9D",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Frame Scale": "5E17C54F44ED8AA63B7E6BADDAB6EE98",
						"self": "3BD04E1F42637C0E4FB3E38E66373769"
					}
				},
				{
					"uid": "AA9D8D964B8E52CE83C43988C7B23C24",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3626,
					"pos_y": -94,
					"node_guid": "AA9D8D964B8E52CE83C43988C7B23C24",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Multiply_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "100.000000"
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
						"A": "F72AF90E4F1D4A21F64755AD350EA065",
						"B": "B5EC0B824E1FC4B9621507ABBCB00F19",
						"ReturnValue": "C095BE5E401752C4605332A82ABAC1FE"
					}
				},
				{
					"uid": "925CA685419586B1C4EB16A053BC3438",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3658,
					"pos_y": -320,
					"node_guid": "925CA685419586B1C4EB16A053BC3438",
					"member_name": "Door Frame Scale",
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
						"VariableGuid": "A1E14F9147DA16DF8A1E3EBABFDF5B9D",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Frame Scale": "5E17C54F44ED8AA63B7E6BADDAB6EE98",
						"self": "3BD04E1F42637C0E4FB3E38E66373769"
					}
				},
				{
					"uid": "75217845496B07AFD44235A37766C668",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3638,
					"pos_y": -398,
					"node_guid": "75217845496B07AFD44235A37766C668",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Multiply_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "100.000000"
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
						"A": "F72AF90E4F1D4A21F64755AD350EA065",
						"B": "B5EC0B824E1FC4B9621507ABBCB00F19",
						"ReturnValue": "C095BE5E401752C4605332A82ABAC1FE"
					}
				},
				{
					"uid": "113CE0314B3F9CB8A5AB9880A837EF50",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3594,
					"pos_y": -718,
					"node_guid": "113CE0314B3F9CB8A5AB9880A837EF50",
					"member_name": "Door Frame Scale",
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
						"VariableGuid": "A1E14F9147DA16DF8A1E3EBABFDF5B9D",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Frame Scale": "5E17C54F44ED8AA63B7E6BADDAB6EE98",
						"self": "3BD04E1F42637C0E4FB3E38E66373769"
					}
				},
				{
					"uid": "5547D5FF4802D1DDDB171E8FF7ADE48E",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3578,
					"pos_y": -798,
					"node_guid": "5547D5FF4802D1DDDB171E8FF7ADE48E",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Multiply_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "100.000000"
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
						"A": "F72AF90E4F1D4A21F64755AD350EA065",
						"B": "B5EC0B824E1FC4B9621507ABBCB00F19",
						"ReturnValue": "C095BE5E401752C4605332A82ABAC1FE"
					}
				},
				{
					"uid": "B5E8583F4548A2216E570386C1055F8C",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3274,
					"pos_y": -951,
					"node_guid": "B5E8583F4548A2216E570386C1055F8C",
					"member_name": "Door Size",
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
						"VariableGuid": "443A41BF4ED832E03CA562BC278E43EC",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Size": "DFA6E6C24E27F0F9F35F358CBDAD8CD3",
						"self": "74ACB97C4D557717F2464B926C0ABDCD"
					}
				},
				{
					"uid": "6D5A92714A79198A7A981F8280B9351D",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3450,
					"pos_y": -974,
					"node_guid": "6D5A92714A79198A7A981F8280B9351D",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::BreakVector",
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
						"self": "23F5282A48A7812CFB8E329B33FB3ADA",
						"InVec": "90C7FA794F18B8E87BB17D90599ECC48",
						"X": "78FAFD3448C1BCEA0A60D6ABC659E6CC",
						"Y": "1AFAE11E4F26D75E248C48AD5F8A1AF2",
						"Z": "0510E9E740535292351D609A69998284"
					}
				},
				{
					"uid": "CC5DDE214DD7D5AFA66F14B702DC2F0D",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3974,
					"pos_y": -526,
					"node_guid": "CC5DDE214DD7D5AFA66F14B702DC2F0D",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "100.000000"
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
						"A": "3A270C88410929733610B591B7E9150B",
						"B": "EA3E7428472FA0B7183FEBA5399E4139",
						"ReturnValue": "4D82E5C745B2BBA26610ABA001B382A5"
					}
				},
				{
					"uid": "1E8187CC4F780BEBB5F6ED82C0961127",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1997,
					"pos_y": -464,
					"node_guid": "1E8187CC4F780BEBB5F6ED82C0961127",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::MakeVector",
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
						"self": "65F0BD934B60F3533BE1B5B18672C412",
						"X": "641300F84B9B908901505D998805AE69",
						"Y": "2FA0701544868B90224013A5CC520F4D",
						"Z": "21D471AF4E5CB0791EE3DBB1C0CD5A56",
						"ReturnValue": "C1854B40485D33CC8B48A5AEDAC78AAC"
					}
				},
				{
					"uid": "BA53C7DE4EF8A172041100A52E7F6C64",
					"node_class": "K2Node_AddComponent",
					"pos_x": 3696,
					"pos_y": 928,
					"node_guid": "BA53C7DE4EF8A172041100A52E7F6C64",
					"member_name": "",
					"function_ref": "AddComponent",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"TemplateName": "NODE_AddStaticMeshComponent-5",
						"bManualAttachment": "false",
						"bDeferredFinish": "false"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "C81991D941E52E760CDC4B99F75C5AC0",
						"then": "7FDF6DF948E3BD683B7A78A164ED3BD1",
						"self": "8A3F00A143A4560C7CCC59850902C8B8",
						"TemplateName": "91FF2C7449AA530AE617E490C9E2961A",
						"bManualAttachment": "70165CE242C94CFD34CDF7B205EA8540",
						"RelativeTransform": "93C971C1407B94C6BF12E5820E536D3E",
						"ComponentTemplateContext": "F66FF78546FA46C06922B7A0289B2DD0",
						"bDeferredFinish": "97336A4342C57722D9F723A383CAF751",
						"ReturnValue": "06DD494345C93C618AA58AB9D79C498E"
					}
				},
				{
					"uid": "0F0772434673B5E433A7E089A6D815D0",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3680,
					"pos_y": 1110,
					"node_guid": "0F0772434673B5E433A7E089A6D815D0",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::MakeTransform",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"Location": "0, 0, 0",
						"Location_X": "0.0",
						"Location_Y": "0.0",
						"Rotation": "0, 0, 0",
						"Scale": "1.000000,1.000000,1.000000"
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
						"self": "6E4C4DF447448D4E3DCECC922938ACF9",
						"Location": "44EFD48D42E51DD4F603929809E856F7",
						"Location_X": "F9F366854E1B70D11995B1A720FD8667",
						"Location_Y": "AC94F3D54D7464881C2DB3A71DBBED7A",
						"Location_Z": "6ABB9ACF42F1499F58D038BA7A013377",
						"Rotation": "5B8C763148B0E4412A9B0786A30984BD",
						"Scale": "76CEACBE4F8BAFB90A3D3FB115962E33",
						"Scale_X": "4A4D7C74450531F4E5D5E0A7154B7002",
						"Scale_Y": "81284F4B40DFDA89716F309652523A37",
						"Scale_Z": "9336057246C1F544CC8EE0B025BFEBFF",
						"ReturnValue": "0D057F5F4DCE965C26D0C6B8D4E6A5AF"
					}
				},
				{
					"uid": "124860314A4E34D0D7E30587E0D2D90D",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 2544,
					"pos_y": 656,
					"node_guid": "124860314A4E34D0D7E30587E0D2D90D",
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
						"execute": "9A64CE054CF2B2BA50570692D12039A0",
						"Condition": "5E3EBC3C483F58CB8A6B819BB6898486",
						"True": "A0810E524F5CFFA9C73DF29497DD145C",
						"False": "EA64E13C48FCD8C57B443280320C9A5F"
					}
				},
				{
					"uid": "9088E5984841918237B04EBB37A4311F",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1424,
					"pos_y": 983,
					"node_guid": "9088E5984841918237B04EBB37A4311F",
					"member_name": "Door Size",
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
						"VariableGuid": "443A41BF4ED832E03CA562BC278E43EC",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Size": "DFA6E6C24E27F0F9F35F358CBDAD8CD3",
						"self": "74ACB97C4D557717F2464B926C0ABDCD"
					}
				},
				{
					"uid": "756B90FC4E9E207FD6AFCABCE886FFD7",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3264,
					"pos_y": 1264,
					"node_guid": "756B90FC4E9E207FD6AFCABCE886FFD7",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::BreakVector",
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
						"self": "23F5282A48A7812CFB8E329B33FB3ADA",
						"InVec": "90C7FA794F18B8E87BB17D90599ECC48",
						"X": "78FAFD3448C1BCEA0A60D6ABC659E6CC",
						"Y": "1AFAE11E4F26D75E248C48AD5F8A1AF2",
						"Z": "0510E9E740535292351D609A69998284"
					}
				},
				{
					"uid": "2C9465554BA7893B742566837FE15E6A",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3472,
					"pos_y": 1200,
					"node_guid": "2C9465554BA7893B742566837FE15E6A",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "2.000000"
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
						"A": "FAD8D4704504F06B0A3CF98423BF3A02",
						"B": "44C7BCCB4002F4683CA3E7B09A88FD59",
						"ReturnValue": "4CD7AA704041B2585B7DD1AE296C7F9A"
					}
				},
				{
					"uid": "A75D0FD1478BBAFA33202EA4CDCAED31",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3458,
					"pos_y": 1418,
					"node_guid": "A75D0FD1478BBAFA33202EA4CDCAED31",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "200.000000"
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
						"A": "42142B2C4D765B71E07FC3AE5DB8D40A",
						"B": "22DAB82B4F46F053B7EBB5A1ED0C6A55",
						"ReturnValue": "6CFA6EE74A847479B3DE13BBAFFAD203"
					}
				},
				{
					"uid": "9F83AFA248C57E32E084AEB246EA0539",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3458,
					"pos_y": 1287,
					"node_guid": "9F83AFA248C57E32E084AEB246EA0539",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "100.000000"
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
						"A": "42142B2C4D765B71E07FC3AE5DB8D40A",
						"B": "22DAB82B4F46F053B7EBB5A1ED0C6A55",
						"ReturnValue": "6CFA6EE74A847479B3DE13BBAFFAD203"
					}
				},
				{
					"uid": "4229BF874C2BDBBC98FD0DA0FC1C8481",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4016,
					"pos_y": 960,
					"node_guid": "4229BF874C2BDBBC98FD0DA0FC1C8481",
					"member_name": "Door",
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
						"VariableGuid": "AC3DDC974971FF692DE3DFBAFFF561B5",
						"VariableType": "object/StaticMeshComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "921E3CC8438330F84288D2B146943328",
						"then": "60810BDB4A443176ADA96B81AB9E9FDF",
						"Door": "DF24BFDF41CAF04EC1F10ABCE7148A65",
						"Output_Get": "AF703C484324EE4705F51EA15F6D597A",
						"self": "8AFD3601485C9A5E4DC5E9A27C75F4C2"
					}
				},
				{
					"uid": "8123247642BB0FA5C653F4A8EC114567",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1008,
					"pos_y": 1056,
					"node_guid": "8123247642BB0FA5C653F4A8EC114567",
					"member_name": "Box",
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
						"VariableType": "object/BoxComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Box": "712973ED47D4DFAA60B2C694434913D0",
						"self": "2FC4CB9E442BD77CC92C5FB852389E62"
					}
				},
				{
					"uid": "6023CCA640350F75095D3B8568DC1ED7",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1824,
					"pos_y": 640,
					"node_guid": "6023CCA640350F75095D3B8568DC1ED7",
					"member_name": "",
					"function_ref": "/Script/Engine.BoxComponent::SetBoxExtent",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"bUpdateOverlaps": "true"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.BoxComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "099C2FCE43F36DB244ADEAA463732D0C",
						"then": "513DDCAA4BE6E329417BB089CD9D4F99",
						"self": "EEA2D7784FC66BBC18D4479DA04F96DA",
						"InBoxExtent": "D2A1E0A54E315901A475339DB581E7E0",
						"bUpdateOverlaps": "48CE92574E8A7EE789FA818293C0E5F6"
					}
				},
				{
					"uid": "C1F3194546AC05F0846BED9A4992D203",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1760,
					"pos_y": 960,
					"node_guid": "C1F3194546AC05F0846BED9A4992D203",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::BreakVector",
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
						"self": "92B0E7EB4A8968C6A5CF6DB32A837668",
						"InVec": "CADBCFD34D5FB69B15CBFCB4B4ABB302",
						"X": "553D4F4C4A1E69A01EC45293314E4025",
						"Y": "9C84D08C45331057F748AB9388D82C0A",
						"Z": "72B88980436810339F2E38ACC82E2001"
					}
				},
				{
					"uid": "199950744ED54FA8447DC68FD4F5D3D9",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 1904,
					"pos_y": 1044,
					"node_guid": "199950744ED54FA8447DC68FD4F5D3D9",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "2.000000"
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
						"A": "318D749F4E1AE56B16677BB0EEECE494",
						"B": "72D7320A4D2FD841E81E609265D1CF54",
						"ReturnValue": "F184121D424A633FBEFD7694FC00FC69"
					}
				},
				{
					"uid": "B741FD6044EFE463D28DA0BF3F7D9B6A",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2064,
					"pos_y": 960,
					"node_guid": "B741FD6044EFE463D28DA0BF3F7D9B6A",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::MakeVector",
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
						"self": "48B64FBE495C3117AF449E8713B35B9B",
						"X": "46F90A994235C8587EAD5EA5470517A5",
						"Y": "D30BC9D94D197613BE4F12A6D96E76E5",
						"Z": "0394E1584885DD4B98311799B1A78C65",
						"ReturnValue": "1C40CC7349B06CDC74DD55943510F476"
					}
				},
				{
					"uid": "F3472F694D516EDC5F8C818E1AD6C031",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2080,
					"pos_y": 640,
					"node_guid": "F3472F694D516EDC5F8C818E1AD6C031",
					"member_name": "",
					"function_ref": "/Script/Engine.SceneComponent::K2_SetRelativeLocation",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"NewLocation": "0, 0, 0",
						"NewLocation_X": "0.0",
						"NewLocation_Y": "0.0",
						"bSweep": "false",
						"bTeleport": "false"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.SceneComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "6A02552D415B4AC6582C8E8B413F25BB",
						"then": "61170550466FA22C31431F884425E5D7",
						"self": "BE3189C74E9A0ABE10756593ADF2120D",
						"NewLocation": "B3C8CE1F474F126812D436BF61D03206",
						"NewLocation_X": "55531B794D5C70D0980643ABD23158BB",
						"NewLocation_Y": "71D14AFD4B17DD263EEDCDA46DD21879",
						"NewLocation_Z": "33C5281A46823667255E05952A9D163C",
						"bSweep": "E88BD43445B8059E2DDFDDAAC80F536C",
						"SweepHitResult": "739AD7D64241CE436B978A8B7CAA9B5B",
						"bTeleport": "488FF6CA4085C42AF0692A8ED0DF6162"
					}
				},
				{
					"uid": "1DE3C9DE469C80CDF4874990CBEF9A43",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 2256,
					"pos_y": 1024,
					"node_guid": "1DE3C9DE469C80CDF4874990CBEF9A43",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Add_VectorVector",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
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
						"A": "67FF5CDA486B7FF9EF4D54A41F82BBE9",
						"B": "D2EA60314D49259915629FA0859545FA",
						"ReturnValue": "9FAEC0C544FDC89A0568028938671083"
					}
				},
				{
					"uid": "825710AF41A28C0BD4A2869ACE063F59",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2080,
					"pos_y": 1088,
					"node_guid": "825710AF41A28C0BD4A2869ACE063F59",
					"member_name": "Door Detection Adjust",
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
						"VariableGuid": "FB8CB1B743CA35D1446D8AA79D7F1180",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Detection Adjust": "7CCE8E9042727C69C6B4DB8CE8D991A8",
						"self": "63A938CA4FD297B7CA3ED38BFE3A6727"
					}
				},
				{
					"uid": "0E5E20E2444EC2C069422FA652E4229F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1568,
					"pos_y": 960,
					"node_guid": "0E5E20E2444EC2C069422FA652E4229F",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Vector_GetAbs",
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
						"self": "6C99276B40988E11739A549E57AAFC22",
						"A": "82A0BA2E486FE096960D7D8480DD1925",
						"ReturnValue": "611A65754EBB6CF70704738B0E0371AA"
					}
				},
				{
					"uid": "9A3015634608438360C01EA57548A168",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3488,
					"pos_y": 1370,
					"node_guid": "9A3015634608438360C01EA57548A168",
					"member_name": "Door Thickness",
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
						"VariableGuid": "4D21C37E4CEF8ED225208CB406533A84",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Thickness": "C8E67F5143827756856330BF14291516",
						"self": "EEF4498A43B105E0965CF8AF29831C55"
					}
				},
				{
					"uid": "F95087524DCCD37ACDD125B597AD0682",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 1085,
					"pos_y": -1084,
					"node_guid": "F95087524DCCD37ACDD125B597AD0682",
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
						"execute": "F8ED8C0E466DD17CFA683C851B6E4A69",
						"Condition": "C0A2831F437BC89CA55C6FA00EC92CA3",
						"True": "1D5272EC4C50EEFF30A8F4AD4064C282",
						"False": "8EFA28244CF19C5A82B8B6847215219D"
					}
				},
				{
					"uid": "35A898EF49CC2CC35535F9AAF59E1E8E",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 288,
					"pos_y": -160,
					"node_guid": "35A898EF49CC2CC35535F9AAF59E1E8E",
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
					},
					"pin_ids":
					{
						"execute": "5DC5EA354460691C8791ECB16142469A",
						"then_0": "6E880CFB4EBB21118B3257951C62E313",
						"then_1": "CF69B5D449BED9C06BBD8BB0D7C05CEB"
					}
				},
				{
					"uid": "D453BD314892BDDA691137BC3C1296A5",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1085,
					"pos_y": -972,
					"node_guid": "D453BD314892BDDA691137BC3C1296A5",
					"member_name": "Door Frame",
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
						"VariableGuid": "C7747C6F49B76639A6D111B7DBCCB418",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Frame": "298D5552426811FEA2905FB822339ABF",
						"self": "3EC033CE417EC9CD0055AF9D0627E2F1"
					}
				},
				{
					"uid": "64DF5E5848B43BF5201384A769A71E71",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2592,
					"pos_y": 768,
					"node_guid": "64DF5E5848B43BF5201384A769A71E71",
					"member_name": "Split Door",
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
						"VariableGuid": "2B6E277D499BFDE80C8441A5927D1CE0",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Split Door": "65D3C55249176C5BA906F39205AA2121",
						"self": "4DB5A2A948739838AB49BEA5B7D16E7F"
					}
				},
				{
					"uid": "3899B44C4E69D4BF0A3DB5A26A9B9135",
					"node_class": "K2Node_VariableGet",
					"pos_x": 4666,
					"pos_y": -158,
					"node_guid": "3899B44C4E69D4BF0A3DB5A26A9B9135",
					"member_name": "Door Frame Overide Material",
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
						"VariableGuid": "F590F1A24233696BB0402B943588DF8F",
						"VariableType": "object/MaterialInterface",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Frame Overide Material": "F3AC7E414E833D12B76D9CAFD5E85BE3",
						"self": "8E93EF6A4F40AF6F18677F81EC55F4DA"
					}
				},
				{
					"uid": "D865094249F23264659E128F647253D6",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2816,
					"pos_y": -800,
					"node_guid": "D865094249F23264659E128F647253D6",
					"member_name": "",
					"function_ref": "Set Mesh",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"NewMesh": "/Game/LevelPrototyping/Interactable/Door/Meshes/SM_DoorFrame_Corner.SM_DoorFrame_Corner",
						"NewMobility": "Static"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "7433A50743022751814730B8DCECBC1E",
						"then": "1485EBCA454A187C036551978233BE19",
						"self": "BB1AD16345D2CF8257D2B48462F55B02",
						"NewMesh": "EA25E3B248DD8179D6C4A2922ABC02D5",
						"RelativeTransform": "0BE50B6A4D0AFF8861B048AC2130E013",
						"Material": "FEFDB5604643C304378651B4CD3296AF",
						"NewMobility": "AE850C4744A1955BF35AB09C6FB68CF0"
					}
				},
				{
					"uid": "4E753E06495034B461C4B791C6E014D0",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2816,
					"pos_y": -1104,
					"node_guid": "4E753E06495034B461C4B791C6E014D0",
					"member_name": "",
					"function_ref": "Set Mesh",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"NewMesh": "/Game/LevelPrototyping/Interactable/Door/Meshes/SM_DoorFrame_Corner.SM_DoorFrame_Corner",
						"NewMobility": "Static"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "7433A50743022751814730B8DCECBC1E",
						"then": "1485EBCA454A187C036551978233BE19",
						"self": "BB1AD16345D2CF8257D2B48462F55B02",
						"NewMesh": "EA25E3B248DD8179D6C4A2922ABC02D5",
						"RelativeTransform": "0BE50B6A4D0AFF8861B048AC2130E013",
						"Material": "FEFDB5604643C304378651B4CD3296AF",
						"NewMobility": "AE850C4744A1955BF35AB09C6FB68CF0"
					}
				},
				{
					"uid": "5A23F49C4F92F4716E477FA20D891555",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2448,
					"pos_y": -976,
					"node_guid": "5A23F49C4F92F4716E477FA20D891555",
					"member_name": "Door Frame Overide Material",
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
						"VariableGuid": "F590F1A24233696BB0402B943588DF8F",
						"VariableType": "object/MaterialInterface",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Frame Overide Material": "BCE19E9848A0C74FDBE596BEFC7D7259",
						"self": "9874D22A40463C6A4BA2089BEC3AECE9"
					}
				},
				{
					"uid": "C763D85343EE1748E6A6EFBF4BF99041",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 1792,
					"pos_y": -400,
					"node_guid": "C763D85343EE1748E6A6EFBF4BF99041",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "100.000000"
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
						"A": "91C784A34E1245F9CE9D89B187154922",
						"B": "2E433B1D4D788EAAB93311B9349125D1",
						"ReturnValue": "759FDB544C9814CAE1FA2588F27D7E2F"
					}
				},
				{
					"uid": "C6C7E9E647DC18528B58718D20332CB9",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4666,
					"pos_y": -798,
					"node_guid": "C6C7E9E647DC18528B58718D20332CB9",
					"member_name": "",
					"function_ref": "Set Mesh",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"NewMesh": "/Game/LevelPrototyping/Interactable/Door/Meshes/SM_DoorFrame_Edge.SM_DoorFrame_Edge",
						"NewMobility": "Static"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "7433A50743022751814730B8DCECBC1E",
						"then": "1485EBCA454A187C036551978233BE19",
						"self": "BB1AD16345D2CF8257D2B48462F55B02",
						"NewMesh": "EA25E3B248DD8179D6C4A2922ABC02D5",
						"RelativeTransform": "0BE50B6A4D0AFF8861B048AC2130E013",
						"Material": "FEFDB5604643C304378651B4CD3296AF",
						"NewMobility": "AE850C4744A1955BF35AB09C6FB68CF0"
					}
				},
				{
					"uid": "DCBA4EB649D78D78118C758BA3584EF2",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4666,
					"pos_y": -1102,
					"node_guid": "DCBA4EB649D78D78118C758BA3584EF2",
					"member_name": "",
					"function_ref": "Set Mesh",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"NewMesh": "/Game/LevelPrototyping/Interactable/Door/Meshes/SM_DoorFrame_Edge.SM_DoorFrame_Edge",
						"NewMobility": "Static"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "7433A50743022751814730B8DCECBC1E",
						"then": "1485EBCA454A187C036551978233BE19",
						"self": "BB1AD16345D2CF8257D2B48462F55B02",
						"NewMesh": "EA25E3B248DD8179D6C4A2922ABC02D5",
						"RelativeTransform": "0BE50B6A4D0AFF8861B048AC2130E013",
						"Material": "FEFDB5604643C304378651B4CD3296AF",
						"NewMobility": "AE850C4744A1955BF35AB09C6FB68CF0"
					}
				},
				{
					"uid": "84ADEA494BB545440E20B1B7B73C3B97",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4666,
					"pos_y": -478,
					"node_guid": "84ADEA494BB545440E20B1B7B73C3B97",
					"member_name": "",
					"function_ref": "Set Mesh",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"NewMesh": "/Game/LevelPrototyping/Interactable/Door/Meshes/SM_DoorFrame_Edge.SM_DoorFrame_Edge",
						"NewMobility": "Static"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "7433A50743022751814730B8DCECBC1E",
						"then": "1485EBCA454A187C036551978233BE19",
						"self": "BB1AD16345D2CF8257D2B48462F55B02",
						"NewMesh": "EA25E3B248DD8179D6C4A2922ABC02D5",
						"RelativeTransform": "0BE50B6A4D0AFF8861B048AC2130E013",
						"Material": "FEFDB5604643C304378651B4CD3296AF",
						"NewMobility": "AE850C4744A1955BF35AB09C6FB68CF0"
					}
				},
				{
					"uid": "D39118C64EE2BE8A46F270AFF5245A42",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 1040,
					"pos_y": 656,
					"node_guid": "D39118C64EE2BE8A46F270AFF5245A42",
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
						"execute": "9DC9E0984E7F7159F207F78C45AE4667",
						"Condition": "9DBD227748191805CE06CFAA5D327B3B",
						"True": "090A667C426781EE9E49268013A139AC",
						"False": "C2AF36D1454A9988A25CE7A7DFDD4FB6"
					}
				},
				{
					"uid": "A8549527456D35976E5B1AB2CBAE6EFD",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1040,
					"pos_y": 768,
					"node_guid": "A8549527456D35976E5B1AB2CBAE6EFD",
					"member_name": "Add Door",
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
						"VariableGuid": "EEF7D32240E3C1DBD481F09772C69ECB",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Add Door": "F66FD0BA44F86652B5F69D86215D3304",
						"self": "070D1DAF4F9E5EEBF4933185EEDC2540"
					}
				},
				{
					"uid": "B4ACD1EE45F961FFCCD1C5B0D4437915",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1024,
					"pos_y": 880,
					"node_guid": "B4ACD1EE45F961FFCCD1C5B0D4437915",
					"member_name": "",
					"function_ref": "/Script/Engine.PrimitiveComponent::SetCollisionEnabled",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"NewType": "NoCollision"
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
						"execute": "FB555EB746CAD20B87FFD6A0CB6C0B4C",
						"then": "AB96EE1F43562B6AD5C6148E54CD0759",
						"self": "BAB3F3B943E8E99C6C51C8B8B0AFA3D2",
						"NewType": "D1368524451AE8817BDB919B5CF64EB7"
					}
				},
				{
					"uid": "CDF12D204F250461A9FF369E10E59443",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1808,
					"pos_y": 832,
					"node_guid": "CDF12D204F250461A9FF369E10E59443",
					"member_name": "Box",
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
						"VariableType": "object/BoxComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Box": "712973ED47D4DFAA60B2C694434913D0",
						"self": "2FC4CB9E442BD77CC92C5FB852389E62"
					}
				},
				{
					"uid": "67B51AE84CFEAF051D106D9EAFF9CFB4",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3279,
					"pos_y": 1479,
					"node_guid": "67B51AE84CFEAF051D106D9EAFF9CFB4",
					"member_name": "Door Size",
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
						"VariableGuid": "443A41BF4ED832E03CA562BC278E43EC",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Size": "DFA6E6C24E27F0F9F35F358CBDAD8CD3",
						"self": "74ACB97C4D557717F2464B926C0ABDCD"
					}
				},
				{
					"uid": "C17ED6994DAF96642FE3FD885477EAD9",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3234,
					"pos_y": 1399,
					"node_guid": "C17ED6994DAF96642FE3FD885477EAD9",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Vector_GetAbs",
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
						"self": "6C99276B40988E11739A549E57AAFC22",
						"A": "82A0BA2E486FE096960D7D8480DD1925",
						"ReturnValue": "611A65754EBB6CF70704738B0E0371AA"
					}
				},
				{
					"uid": "3DCD9CCB4F5F732929C4C69CC8B42FDA",
					"node_class": "K2Node_AddComponent",
					"pos_x": 3744,
					"pos_y": 256,
					"node_guid": "3DCD9CCB4F5F732929C4C69CC8B42FDA",
					"member_name": "",
					"function_ref": "AddComponent",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"TemplateName": "NODE_AddStaticMeshComponent-6",
						"bManualAttachment": "false",
						"bDeferredFinish": "false"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "C81991D941E52E760CDC4B99F75C5AC0",
						"then": "7FDF6DF948E3BD683B7A78A164ED3BD1",
						"self": "8A3F00A143A4560C7CCC59850902C8B8",
						"TemplateName": "91FF2C7449AA530AE617E490C9E2961A",
						"bManualAttachment": "70165CE242C94CFD34CDF7B205EA8540",
						"RelativeTransform": "93C971C1407B94C6BF12E5820E536D3E",
						"ComponentTemplateContext": "F66FF78546FA46C06922B7A0289B2DD0",
						"bDeferredFinish": "97336A4342C57722D9F723A383CAF751",
						"ReturnValue": "06DD494345C93C618AA58AB9D79C498E"
					}
				},
				{
					"uid": "029C11E64CF6AF7338C79E9B194F41C0",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4064,
					"pos_y": 288,
					"node_guid": "029C11E64CF6AF7338C79E9B194F41C0",
					"member_name": "Door",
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
						"VariableGuid": "AC3DDC974971FF692DE3DFBAFFF561B5",
						"VariableType": "object/StaticMeshComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "921E3CC8438330F84288D2B146943328",
						"then": "60810BDB4A443176ADA96B81AB9E9FDF",
						"Door": "DF24BFDF41CAF04EC1F10ABCE7148A65",
						"Output_Get": "AF703C484324EE4705F51EA15F6D597A",
						"self": "8AFD3601485C9A5E4DC5E9A27C75F4C2"
					}
				},
				{
					"uid": "87771A4547AF4F61475CC1873ECF799C",
					"node_class": "K2Node_AddComponent",
					"pos_x": 4256,
					"pos_y": 256,
					"node_guid": "87771A4547AF4F61475CC1873ECF799C",
					"member_name": "",
					"function_ref": "AddComponent",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"TemplateName": "NODE_AddStaticMeshComponent-7",
						"bManualAttachment": "false",
						"bDeferredFinish": "false"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "C81991D941E52E760CDC4B99F75C5AC0",
						"then": "7FDF6DF948E3BD683B7A78A164ED3BD1",
						"self": "8A3F00A143A4560C7CCC59850902C8B8",
						"TemplateName": "91FF2C7449AA530AE617E490C9E2961A",
						"bManualAttachment": "70165CE242C94CFD34CDF7B205EA8540",
						"RelativeTransform": "93C971C1407B94C6BF12E5820E536D3E",
						"ComponentTemplateContext": "F66FF78546FA46C06922B7A0289B2DD0",
						"bDeferredFinish": "97336A4342C57722D9F723A383CAF751",
						"ReturnValue": "06DD494345C93C618AA58AB9D79C498E"
					}
				},
				{
					"uid": "FD93423E4D615E7874560CB862FAD44B",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4592,
					"pos_y": 288,
					"node_guid": "FD93423E4D615E7874560CB862FAD44B",
					"member_name": "Door2",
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
						"VariableGuid": "AA2355324452C0D7FE8329AA2D9D0FC8",
						"VariableType": "object/StaticMeshComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "1D8253D843ED12A6A05873B18630A265",
						"then": "D1DC0A4D44BF7FFF6B1F848DAADCA5D6",
						"Door2": "71F680E74A8A006C50DD1086C32C3A21",
						"Output_Get": "DA5B80094CC2A7DEE9206BAA04C9DCE4",
						"self": "3EFD00274F901FEB96DBC7A41705A78C"
					}
				},
				{
					"uid": "C0C966104B56DFAAEC768DBF1AE0943F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3728,
					"pos_y": 496,
					"node_guid": "C0C966104B56DFAAEC768DBF1AE0943F",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::MakeTransform",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"Location": "0, 0, 0",
						"Location_Y": "0.0",
						"Rotation": "0, 0, 0",
						"Scale": "1.000000,1.000000,1.000000"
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
						"self": "6E4C4DF447448D4E3DCECC922938ACF9",
						"Location": "44EFD48D42E51DD4F603929809E856F7",
						"Location_X": "F9F366854E1B70D11995B1A720FD8667",
						"Location_Y": "AC94F3D54D7464881C2DB3A71DBBED7A",
						"Location_Z": "6ABB9ACF42F1499F58D038BA7A013377",
						"Rotation": "5B8C763148B0E4412A9B0786A30984BD",
						"Scale": "76CEACBE4F8BAFB90A3D3FB115962E33",
						"Scale_X": "4A4D7C74450531F4E5D5E0A7154B7002",
						"Scale_Y": "81284F4B40DFDA89716F309652523A37",
						"Scale_Z": "9336057246C1F544CC8EE0B025BFEBFF",
						"ReturnValue": "0D057F5F4DCE965C26D0C6B8D4E6A5AF"
					}
				},
				{
					"uid": "BB214D444717D57383BB87B12A4EE5B2",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3280,
					"pos_y": 544,
					"node_guid": "BB214D444717D57383BB87B12A4EE5B2",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::BreakVector",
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
						"self": "23F5282A48A7812CFB8E329B33FB3ADA",
						"InVec": "90C7FA794F18B8E87BB17D90599ECC48",
						"X": "78FAFD3448C1BCEA0A60D6ABC659E6CC",
						"Y": "1AFAE11E4F26D75E248C48AD5F8A1AF2",
						"Z": "0510E9E740535292351D609A69998284"
					}
				},
				{
					"uid": "B5D658C64B2368978E0EBFA4B72F9E32",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3486,
					"pos_y": 544,
					"node_guid": "B5D658C64B2368978E0EBFA4B72F9E32",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "2.000000"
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
						"A": "FAD8D4704504F06B0A3CF98423BF3A02",
						"B": "44C7BCCB4002F4683CA3E7B09A88FD59",
						"ReturnValue": "4CD7AA704041B2585B7DD1AE296C7F9A"
					}
				},
				{
					"uid": "BA9319A64D380845A2495A9325CE94B9",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3472,
					"pos_y": 752,
					"node_guid": "BA9319A64D380845A2495A9325CE94B9",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "200.000000"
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
						"A": "42142B2C4D765B71E07FC3AE5DB8D40A",
						"B": "22DAB82B4F46F053B7EBB5A1ED0C6A55",
						"ReturnValue": "6CFA6EE74A847479B3DE13BBAFFAD203"
					}
				},
				{
					"uid": "B2B33F954D032AD3FDB71C8D69B075B1",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3472,
					"pos_y": 624,
					"node_guid": "B2B33F954D032AD3FDB71C8D69B075B1",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "200.000000"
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
						"A": "42142B2C4D765B71E07FC3AE5DB8D40A",
						"B": "22DAB82B4F46F053B7EBB5A1ED0C6A55",
						"ReturnValue": "6CFA6EE74A847479B3DE13BBAFFAD203"
					}
				},
				{
					"uid": "134ECDE04A1EDB66C89AFDA434B051DB",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3502,
					"pos_y": 704,
					"node_guid": "134ECDE04A1EDB66C89AFDA434B051DB",
					"member_name": "Door Thickness",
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
						"VariableGuid": "4D21C37E4CEF8ED225208CB406533A84",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Thickness": "C8E67F5143827756856330BF14291516",
						"self": "EEF4498A43B105E0965CF8AF29831C55"
					}
				},
				{
					"uid": "369AAD3E424EF063865A6096F5B02B9A",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3296,
					"pos_y": 736,
					"node_guid": "369AAD3E424EF063865A6096F5B02B9A",
					"member_name": "Door Size",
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
						"VariableGuid": "443A41BF4ED832E03CA562BC278E43EC",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door Size": "DFA6E6C24E27F0F9F35F358CBDAD8CD3",
						"self": "74ACB97C4D557717F2464B926C0ABDCD"
					}
				},
				{
					"uid": "0A7A272E415902AA90E394B4A656A27C",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3248,
					"pos_y": 672,
					"node_guid": "0A7A272E415902AA90E394B4A656A27C",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Vector_GetAbs",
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
						"self": "6C99276B40988E11739A549E57AAFC22",
						"A": "82A0BA2E486FE096960D7D8480DD1925",
						"ReturnValue": "611A65754EBB6CF70704738B0E0371AA"
					}
				},
				{
					"uid": "9F02EB43420757AA2BE5CC8798A809A5",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3486,
					"pos_y": 461,
					"node_guid": "9F02EB43420757AA2BE5CC8798A809A5",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "2.000000"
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
						"A": "366399804C99882A785BA4AC9AD8D21B",
						"B": "BF2A06814CC697814C3DF187616F016E",
						"ReturnValue": "43F369E544D99B9629BF6A837FBA9ECD"
					}
				},
				{
					"uid": "B874C03F4654EAF6070BE88CCB59AF54",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4240,
					"pos_y": 496,
					"node_guid": "B874C03F4654EAF6070BE88CCB59AF54",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::MakeTransform",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"Location": "0, 0, 0",
						"Location_Y": "0.0",
						"Rotation": "0, 0, 0",
						"Scale": "1.000000,1.000000,1.000000"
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
						"self": "6E4C4DF447448D4E3DCECC922938ACF9",
						"Location": "44EFD48D42E51DD4F603929809E856F7",
						"Location_X": "F9F366854E1B70D11995B1A720FD8667",
						"Location_Y": "AC94F3D54D7464881C2DB3A71DBBED7A",
						"Location_Z": "6ABB9ACF42F1499F58D038BA7A013377",
						"Rotation": "5B8C763148B0E4412A9B0786A30984BD",
						"Scale": "76CEACBE4F8BAFB90A3D3FB115962E33",
						"Scale_X": "4A4D7C74450531F4E5D5E0A7154B7002",
						"Scale_Y": "81284F4B40DFDA89716F309652523A37",
						"Scale_Z": "9336057246C1F544CC8EE0B025BFEBFF",
						"ReturnValue": "0D057F5F4DCE965C26D0C6B8D4E6A5AF"
					}
				},
				{
					"uid": "26B3F9434B732BAD29E106B441512D52",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 4048,
					"pos_y": 464,
					"node_guid": "26B3F9434B732BAD29E106B441512D52",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Multiply_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "-1.000000"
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
						"A": "D950E3694E15431999B148A93E4A7C5C",
						"B": "1EE6C932497622E30E09ECBAA6FA7C80",
						"ReturnValue": "C6CEFA3F4C42D41A0EBB88940FB1A96C"
					}
				},
				{
					"uid": "574D2A1B4EE8163C54BAE5AA4950826C",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3962,
					"pos_y": -766,
					"node_guid": "574D2A1B4EE8163C54BAE5AA4950826C",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "100.000000"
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
						"A": "3A270C88410929733610B591B7E9150B",
						"B": "EA3E7428472FA0B7183FEBA5399E4139",
						"ReturnValue": "4D82E5C745B2BBA26610ABA001B382A5"
					}
				},
				{
					"uid": "B78C75894272A5985C8B60BE60DF2DE2",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3969,
					"pos_y": -14,
					"node_guid": "B78C75894272A5985C8B60BE60DF2DE2",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Divide_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "100.000000"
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
						"A": "3A270C88410929733610B591B7E9150B",
						"B": "EA3E7428472FA0B7183FEBA5399E4139",
						"ReturnValue": "4D82E5C745B2BBA26610ABA001B382A5"
					}
				}
			],
			"connections": [
				{
					"src_node": "07D8CEE64D8F03943476368BD1759C3C",
					"src_pin": "then",
					"dst_node": "35A898EF49CC2CC35535F9AAF59E1E8E",
					"dst_pin": "execute"
				},
				{
					"src_node": "69255C9140A5A161C516A3AE07179EC4",
					"src_pin": "Door Size",
					"dst_node": "7B927AD6478B039FAC6008A2F4FE59BF",
					"dst_pin": "InVec"
				},
				{
					"src_node": "9CF3E56E4A2EBB1EE08EFDAF88B4376F",
					"src_pin": "ReturnValue",
					"dst_node": "4E753E06495034B461C4B791C6E014D0",
					"dst_pin": "RelativeTransform"
				},
				{
					"src_node": "7B927AD6478B039FAC6008A2F4FE59BF",
					"src_pin": "X",
					"dst_node": "3B7A19E542697660D815C1BA35C08A2D",
					"dst_pin": "A"
				},
				{
					"src_node": "7B927AD6478B039FAC6008A2F4FE59BF",
					"src_pin": "X",
					"dst_node": "9CF3E56E4A2EBB1EE08EFDAF88B4376F",
					"dst_pin": "Location_X"
				},
				{
					"src_node": "7B927AD6478B039FAC6008A2F4FE59BF",
					"src_pin": "Y",
					"dst_node": "C763D85343EE1748E6A6EFBF4BF99041",
					"dst_pin": "A"
				},
				{
					"src_node": "7B927AD6478B039FAC6008A2F4FE59BF",
					"src_pin": "Z",
					"dst_node": "9CF3E56E4A2EBB1EE08EFDAF88B4376F",
					"dst_pin": "Location_Z"
				},
				{
					"src_node": "7B927AD6478B039FAC6008A2F4FE59BF",
					"src_pin": "Z",
					"dst_node": "1343235D44D7E0186CF186A75270D43D",
					"dst_pin": "Location_Z"
				},
				{
					"src_node": "3B7A19E542697660D815C1BA35C08A2D",
					"src_pin": "ReturnValue",
					"dst_node": "1343235D44D7E0186CF186A75270D43D",
					"dst_pin": "Location_X"
				},
				{
					"src_node": "1343235D44D7E0186CF186A75270D43D",
					"src_pin": "ReturnValue",
					"dst_node": "D865094249F23264659E128F647253D6",
					"dst_pin": "RelativeTransform"
				},
				{
					"src_node": "AACD76FC44B2F703BCF187A74E0704A5",
					"src_pin": "ReturnValue",
					"dst_node": "DCBA4EB649D78D78118C758BA3584EF2",
					"dst_pin": "RelativeTransform"
				},
				{
					"src_node": "57E668C447E95EAC4B1D5DBF7C09C2C5",
					"src_pin": "ReturnValue",
					"dst_node": "AACD76FC44B2F703BCF187A74E0704A5",
					"dst_pin": "Scale_X"
				},
				{
					"src_node": "AD80C8A840763CA194D0F4979DB7A490",
					"src_pin": "ReturnValue",
					"dst_node": "C77F426D459F7BD7E57022BD70048EB1",
					"dst_pin": "A"
				},
				{
					"src_node": "C77F426D459F7BD7E57022BD70048EB1",
					"src_pin": "ReturnValue",
					"dst_node": "57E668C447E95EAC4B1D5DBF7C09C2C5",
					"dst_pin": "A"
				},
				{
					"src_node": "730311064465DAF7BD7D0DB30874829E",
					"src_pin": "Door Size_X",
					"dst_node": "4FBE655A4CC996EB7D7AF1B0AED39340",
					"dst_pin": "Location_X"
				},
				{
					"src_node": "730311064465DAF7BD7D0DB30874829E",
					"src_pin": "Door Size_Y",
					"dst_node": "CC5DDE214DD7D5AFA66F14B702DC2F0D",
					"dst_pin": "A"
				},
				{
					"src_node": "730311064465DAF7BD7D0DB30874829E",
					"src_pin": "Door Size_Z",
					"dst_node": "5FD980B6462AD14988290CBBFD32792C",
					"dst_pin": "A"
				},
				{
					"src_node": "4FBE655A4CC996EB7D7AF1B0AED39340",
					"src_pin": "ReturnValue",
					"dst_node": "C6C7E9E647DC18528B58718D20332CB9",
					"dst_pin": "RelativeTransform"
				},
				{
					"src_node": "31776F18417AD63D6FF5BCB59BD1D77E",
					"src_pin": "ReturnValue",
					"dst_node": "4FBE655A4CC996EB7D7AF1B0AED39340",
					"dst_pin": "Scale_X"
				},
				{
					"src_node": "5FD980B6462AD14988290CBBFD32792C",
					"src_pin": "ReturnValue",
					"dst_node": "5CEF4BDF4BEF3E7AF323B7B14A72146A",
					"dst_pin": "A"
				},
				{
					"src_node": "5CEF4BDF4BEF3E7AF323B7B14A72146A",
					"src_pin": "ReturnValue",
					"dst_node": "31776F18417AD63D6FF5BCB59BD1D77E",
					"dst_pin": "A"
				},
				{
					"src_node": "5CEF4BDF4BEF3E7AF323B7B14A72146A",
					"src_pin": "ReturnValue",
					"dst_node": "04A706CB4A99EA55F1CE94A6BE2C5D3D",
					"dst_pin": "A"
				},
				{
					"src_node": "04A706CB4A99EA55F1CE94A6BE2C5D3D",
					"src_pin": "ReturnValue",
					"dst_node": "4FBE655A4CC996EB7D7AF1B0AED39340",
					"dst_pin": "Location_Z"
				},
				{
					"src_node": "669BB13047651BD0E85F9A98699D652C",
					"src_pin": "Door Size_X",
					"dst_node": "D6AC4A6E4315BD7A61C9F2BEEAB50B7C",
					"dst_pin": "A"
				},
				{
					"src_node": "669BB13047651BD0E85F9A98699D652C",
					"src_pin": "Door Size_Y",
					"dst_node": "B78C75894272A5985C8B60BE60DF2DE2",
					"dst_pin": "A"
				},
				{
					"src_node": "669BB13047651BD0E85F9A98699D652C",
					"src_pin": "Door Size_Z",
					"dst_node": "39EE7B6341DD258E42B5CE8C26945CD0",
					"dst_pin": "A"
				},
				{
					"src_node": "01DD5E95440D410BF997D5AD86BAD9E9",
					"src_pin": "ReturnValue",
					"dst_node": "84ADEA494BB545440E20B1B7B73C3B97",
					"dst_pin": "RelativeTransform"
				},
				{
					"src_node": "DA36EF464BA15DFF4F0013A5707CFE8A",
					"src_pin": "ReturnValue",
					"dst_node": "01DD5E95440D410BF997D5AD86BAD9E9",
					"dst_pin": "Scale_X"
				},
				{
					"src_node": "39EE7B6341DD258E42B5CE8C26945CD0",
					"src_pin": "ReturnValue",
					"dst_node": "4491D82A4D1512CE3B3D0AB274C48354",
					"dst_pin": "A"
				},
				{
					"src_node": "4491D82A4D1512CE3B3D0AB274C48354",
					"src_pin": "ReturnValue",
					"dst_node": "DA36EF464BA15DFF4F0013A5707CFE8A",
					"dst_pin": "A"
				},
				{
					"src_node": "4491D82A4D1512CE3B3D0AB274C48354",
					"src_pin": "ReturnValue",
					"dst_node": "8C6D57A748FBF01B1359AEB64DE1BDDF",
					"dst_pin": "A"
				},
				{
					"src_node": "8C6D57A748FBF01B1359AEB64DE1BDDF",
					"src_pin": "ReturnValue",
					"dst_node": "01DD5E95440D410BF997D5AD86BAD9E9",
					"dst_pin": "Location_Z"
				},
				{
					"src_node": "D6AC4A6E4315BD7A61C9F2BEEAB50B7C",
					"src_pin": "ReturnValue",
					"dst_node": "01DD5E95440D410BF997D5AD86BAD9E9",
					"dst_pin": "Location_X"
				},
				{
					"src_node": "91BA46F2482F73CEA47065846F480AB5",
					"src_pin": "Door Frame Scale",
					"dst_node": "1E8187CC4F780BEBB5F6ED82C0961127",
					"dst_pin": "X"
				},
				{
					"src_node": "91BA46F2482F73CEA47065846F480AB5",
					"src_pin": "Door Frame Scale",
					"dst_node": "1E8187CC4F780BEBB5F6ED82C0961127",
					"dst_pin": "Z"
				},
				{
					"src_node": "A6AB45314E73A4BB8682D69ED08FC45E",
					"src_pin": "Door Frame Scale",
					"dst_node": "AACD76FC44B2F703BCF187A74E0704A5",
					"dst_pin": "Scale_Z"
				},
				{
					"src_node": "E705B5074FE8989D720D85B96CE00DCA",
					"src_pin": "Door Frame Scale",
					"dst_node": "4FBE655A4CC996EB7D7AF1B0AED39340",
					"dst_pin": "Scale_Z"
				},
				{
					"src_node": "AC90E98940A179F0787D6BAF407C921D",
					"src_pin": "Door Frame Scale",
					"dst_node": "01DD5E95440D410BF997D5AD86BAD9E9",
					"dst_pin": "Scale_Z"
				},
				{
					"src_node": "55E574A842CD07D163ADF3A77DED7247",
					"src_pin": "Door Frame Scale",
					"dst_node": "AA9D8D964B8E52CE83C43988C7B23C24",
					"dst_pin": "A"
				},
				{
					"src_node": "AA9D8D964B8E52CE83C43988C7B23C24",
					"src_pin": "ReturnValue",
					"dst_node": "4491D82A4D1512CE3B3D0AB274C48354",
					"dst_pin": "B"
				},
				{
					"src_node": "925CA685419586B1C4EB16A053BC3438",
					"src_pin": "Door Frame Scale",
					"dst_node": "75217845496B07AFD44235A37766C668",
					"dst_pin": "A"
				},
				{
					"src_node": "75217845496B07AFD44235A37766C668",
					"src_pin": "ReturnValue",
					"dst_node": "5CEF4BDF4BEF3E7AF323B7B14A72146A",
					"dst_pin": "B"
				},
				{
					"src_node": "113CE0314B3F9CB8A5AB9880A837EF50",
					"src_pin": "Door Frame Scale",
					"dst_node": "5547D5FF4802D1DDDB171E8FF7ADE48E",
					"dst_pin": "A"
				},
				{
					"src_node": "5547D5FF4802D1DDDB171E8FF7ADE48E",
					"src_pin": "ReturnValue",
					"dst_node": "C77F426D459F7BD7E57022BD70048EB1",
					"dst_pin": "B"
				},
				{
					"src_node": "B5E8583F4548A2216E570386C1055F8C",
					"src_pin": "Door Size",
					"dst_node": "6D5A92714A79198A7A981F8280B9351D",
					"dst_pin": "InVec"
				},
				{
					"src_node": "6D5A92714A79198A7A981F8280B9351D",
					"src_pin": "X",
					"dst_node": "AD80C8A840763CA194D0F4979DB7A490",
					"dst_pin": "A"
				},
				{
					"src_node": "6D5A92714A79198A7A981F8280B9351D",
					"src_pin": "Y",
					"dst_node": "574D2A1B4EE8163C54BAE5AA4950826C",
					"dst_pin": "A"
				},
				{
					"src_node": "6D5A92714A79198A7A981F8280B9351D",
					"src_pin": "Z",
					"dst_node": "AACD76FC44B2F703BCF187A74E0704A5",
					"dst_pin": "Location_Z"
				},
				{
					"src_node": "CC5DDE214DD7D5AFA66F14B702DC2F0D",
					"src_pin": "ReturnValue",
					"dst_node": "4FBE655A4CC996EB7D7AF1B0AED39340",
					"dst_pin": "Scale_Y"
				},
				{
					"src_node": "1E8187CC4F780BEBB5F6ED82C0961127",
					"src_pin": "ReturnValue",
					"dst_node": "9CF3E56E4A2EBB1EE08EFDAF88B4376F",
					"dst_pin": "Scale"
				},
				{
					"src_node": "1E8187CC4F780BEBB5F6ED82C0961127",
					"src_pin": "ReturnValue",
					"dst_node": "1343235D44D7E0186CF186A75270D43D",
					"dst_pin": "Scale"
				},
				{
					"src_node": "BA53C7DE4EF8A172041100A52E7F6C64",
					"src_pin": "then",
					"dst_node": "4229BF874C2BDBBC98FD0DA0FC1C8481",
					"dst_pin": "execute"
				},
				{
					"src_node": "BA53C7DE4EF8A172041100A52E7F6C64",
					"src_pin": "ReturnValue",
					"dst_node": "4229BF874C2BDBBC98FD0DA0FC1C8481",
					"dst_pin": "Door"
				},
				{
					"src_node": "0F0772434673B5E433A7E089A6D815D0",
					"src_pin": "ReturnValue",
					"dst_node": "BA53C7DE4EF8A172041100A52E7F6C64",
					"dst_pin": "RelativeTransform"
				},
				{
					"src_node": "124860314A4E34D0D7E30587E0D2D90D",
					"src_pin": "then",
					"dst_node": "3DCD9CCB4F5F732929C4C69CC8B42FDA",
					"dst_pin": "execute"
				},
				{
					"src_node": "124860314A4E34D0D7E30587E0D2D90D",
					"src_pin": "else",
					"dst_node": "BA53C7DE4EF8A172041100A52E7F6C64",
					"dst_pin": "execute"
				},
				{
					"src_node": "9088E5984841918237B04EBB37A4311F",
					"src_pin": "Door Size",
					"dst_node": "0E5E20E2444EC2C069422FA652E4229F",
					"dst_pin": "A"
				},
				{
					"src_node": "756B90FC4E9E207FD6AFCABCE886FFD7",
					"src_pin": "X",
					"dst_node": "9F83AFA248C57E32E084AEB246EA0539",
					"dst_pin": "A"
				},
				{
					"src_node": "756B90FC4E9E207FD6AFCABCE886FFD7",
					"src_pin": "Z",
					"dst_node": "2C9465554BA7893B742566837FE15E6A",
					"dst_pin": "A"
				},
				{
					"src_node": "756B90FC4E9E207FD6AFCABCE886FFD7",
					"src_pin": "Z",
					"dst_node": "A75D0FD1478BBAFA33202EA4CDCAED31",
					"dst_pin": "A"
				},
				{
					"src_node": "2C9465554BA7893B742566837FE15E6A",
					"src_pin": "ReturnValue",
					"dst_node": "0F0772434673B5E433A7E089A6D815D0",
					"dst_pin": "Location_Z"
				},
				{
					"src_node": "A75D0FD1478BBAFA33202EA4CDCAED31",
					"src_pin": "ReturnValue",
					"dst_node": "0F0772434673B5E433A7E089A6D815D0",
					"dst_pin": "Scale_Z"
				},
				{
					"src_node": "9F83AFA248C57E32E084AEB246EA0539",
					"src_pin": "ReturnValue",
					"dst_node": "0F0772434673B5E433A7E089A6D815D0",
					"dst_pin": "Scale_X"
				},
				{
					"src_node": "8123247642BB0FA5C653F4A8EC114567",
					"src_pin": "Box",
					"dst_node": "B4ACD1EE45F961FFCCD1C5B0D4437915",
					"dst_pin": "self"
				},
				{
					"src_node": "6023CCA640350F75095D3B8568DC1ED7",
					"src_pin": "then",
					"dst_node": "F3472F694D516EDC5F8C818E1AD6C031",
					"dst_pin": "execute"
				},
				{
					"src_node": "C1F3194546AC05F0846BED9A4992D203",
					"src_pin": "X",
					"dst_node": "B741FD6044EFE463D28DA0BF3F7D9B6A",
					"dst_pin": "X"
				},
				{
					"src_node": "C1F3194546AC05F0846BED9A4992D203",
					"src_pin": "Y",
					"dst_node": "B741FD6044EFE463D28DA0BF3F7D9B6A",
					"dst_pin": "Y"
				},
				{
					"src_node": "C1F3194546AC05F0846BED9A4992D203",
					"src_pin": "Z",
					"dst_node": "199950744ED54FA8447DC68FD4F5D3D9",
					"dst_pin": "A"
				},
				{
					"src_node": "199950744ED54FA8447DC68FD4F5D3D9",
					"src_pin": "ReturnValue",
					"dst_node": "B741FD6044EFE463D28DA0BF3F7D9B6A",
					"dst_pin": "Z"
				},
				{
					"src_node": "199950744ED54FA8447DC68FD4F5D3D9",
					"src_pin": "ReturnValue",
					"dst_node": "F3472F694D516EDC5F8C818E1AD6C031",
					"dst_pin": "NewLocation_Z"
				},
				{
					"src_node": "B741FD6044EFE463D28DA0BF3F7D9B6A",
					"src_pin": "ReturnValue",
					"dst_node": "1DE3C9DE469C80CDF4874990CBEF9A43",
					"dst_pin": "A"
				},
				{
					"src_node": "F3472F694D516EDC5F8C818E1AD6C031",
					"src_pin": "then",
					"dst_node": "124860314A4E34D0D7E30587E0D2D90D",
					"dst_pin": "execute"
				},
				{
					"src_node": "1DE3C9DE469C80CDF4874990CBEF9A43",
					"src_pin": "ReturnValue",
					"dst_node": "6023CCA640350F75095D3B8568DC1ED7",
					"dst_pin": "InBoxExtent"
				},
				{
					"src_node": "825710AF41A28C0BD4A2869ACE063F59",
					"src_pin": "Door Detection Adjust",
					"dst_node": "1DE3C9DE469C80CDF4874990CBEF9A43",
					"dst_pin": "B"
				},
				{
					"src_node": "0E5E20E2444EC2C069422FA652E4229F",
					"src_pin": "ReturnValue",
					"dst_node": "C1F3194546AC05F0846BED9A4992D203",
					"dst_pin": "InVec"
				},
				{
					"src_node": "9A3015634608438360C01EA57548A168",
					"src_pin": "Door Thickness",
					"dst_node": "0F0772434673B5E433A7E089A6D815D0",
					"dst_pin": "Scale_Y"
				},
				{
					"src_node": "F95087524DCCD37ACDD125B597AD0682",
					"src_pin": "then",
					"dst_node": "4E753E06495034B461C4B791C6E014D0",
					"dst_pin": "execute"
				},
				{
					"src_node": "35A898EF49CC2CC35535F9AAF59E1E8E",
					"src_pin": "then_0",
					"dst_node": "F95087524DCCD37ACDD125B597AD0682",
					"dst_pin": "execute"
				},
				{
					"src_node": "35A898EF49CC2CC35535F9AAF59E1E8E",
					"src_pin": "then_1",
					"dst_node": "D39118C64EE2BE8A46F270AFF5245A42",
					"dst_pin": "execute"
				},
				{
					"src_node": "D453BD314892BDDA691137BC3C1296A5",
					"src_pin": "Door Frame",
					"dst_node": "F95087524DCCD37ACDD125B597AD0682",
					"dst_pin": "Condition"
				},
				{
					"src_node": "64DF5E5848B43BF5201384A769A71E71",
					"src_pin": "Split Door",
					"dst_node": "124860314A4E34D0D7E30587E0D2D90D",
					"dst_pin": "Condition"
				},
				{
					"src_node": "3899B44C4E69D4BF0A3DB5A26A9B9135",
					"src_pin": "Door Frame Overide Material",
					"dst_node": "84ADEA494BB545440E20B1B7B73C3B97",
					"dst_pin": "Material"
				},
				{
					"src_node": "3899B44C4E69D4BF0A3DB5A26A9B9135",
					"src_pin": "Door Frame Overide Material",
					"dst_node": "C6C7E9E647DC18528B58718D20332CB9",
					"dst_pin": "Material"
				},
				{
					"src_node": "3899B44C4E69D4BF0A3DB5A26A9B9135",
					"src_pin": "Door Frame Overide Material",
					"dst_node": "DCBA4EB649D78D78118C758BA3584EF2",
					"dst_pin": "Material"
				},
				{
					"src_node": "D865094249F23264659E128F647253D6",
					"src_pin": "then",
					"dst_node": "DCBA4EB649D78D78118C758BA3584EF2",
					"dst_pin": "execute"
				},
				{
					"src_node": "4E753E06495034B461C4B791C6E014D0",
					"src_pin": "then",
					"dst_node": "D865094249F23264659E128F647253D6",
					"dst_pin": "execute"
				},
				{
					"src_node": "5A23F49C4F92F4716E477FA20D891555",
					"src_pin": "Door Frame Overide Material",
					"dst_node": "4E753E06495034B461C4B791C6E014D0",
					"dst_pin": "Material"
				},
				{
					"src_node": "5A23F49C4F92F4716E477FA20D891555",
					"src_pin": "Door Frame Overide Material",
					"dst_node": "D865094249F23264659E128F647253D6",
					"dst_pin": "Material"
				},
				{
					"src_node": "C763D85343EE1748E6A6EFBF4BF99041",
					"src_pin": "ReturnValue",
					"dst_node": "1E8187CC4F780BEBB5F6ED82C0961127",
					"dst_pin": "Y"
				},
				{
					"src_node": "C6C7E9E647DC18528B58718D20332CB9",
					"src_pin": "then",
					"dst_node": "84ADEA494BB545440E20B1B7B73C3B97",
					"dst_pin": "execute"
				},
				{
					"src_node": "DCBA4EB649D78D78118C758BA3584EF2",
					"src_pin": "then",
					"dst_node": "C6C7E9E647DC18528B58718D20332CB9",
					"dst_pin": "execute"
				},
				{
					"src_node": "D39118C64EE2BE8A46F270AFF5245A42",
					"src_pin": "then",
					"dst_node": "6023CCA640350F75095D3B8568DC1ED7",
					"dst_pin": "execute"
				},
				{
					"src_node": "D39118C64EE2BE8A46F270AFF5245A42",
					"src_pin": "else",
					"dst_node": "B4ACD1EE45F961FFCCD1C5B0D4437915",
					"dst_pin": "execute"
				},
				{
					"src_node": "A8549527456D35976E5B1AB2CBAE6EFD",
					"src_pin": "Add Door",
					"dst_node": "D39118C64EE2BE8A46F270AFF5245A42",
					"dst_pin": "Condition"
				},
				{
					"src_node": "CDF12D204F250461A9FF369E10E59443",
					"src_pin": "Box",
					"dst_node": "6023CCA640350F75095D3B8568DC1ED7",
					"dst_pin": "self"
				},
				{
					"src_node": "CDF12D204F250461A9FF369E10E59443",
					"src_pin": "Box",
					"dst_node": "F3472F694D516EDC5F8C818E1AD6C031",
					"dst_pin": "self"
				},
				{
					"src_node": "67B51AE84CFEAF051D106D9EAFF9CFB4",
					"src_pin": "Door Size",
					"dst_node": "C17ED6994DAF96642FE3FD885477EAD9",
					"dst_pin": "A"
				},
				{
					"src_node": "C17ED6994DAF96642FE3FD885477EAD9",
					"src_pin": "ReturnValue",
					"dst_node": "756B90FC4E9E207FD6AFCABCE886FFD7",
					"dst_pin": "InVec"
				},
				{
					"src_node": "3DCD9CCB4F5F732929C4C69CC8B42FDA",
					"src_pin": "then",
					"dst_node": "029C11E64CF6AF7338C79E9B194F41C0",
					"dst_pin": "execute"
				},
				{
					"src_node": "3DCD9CCB4F5F732929C4C69CC8B42FDA",
					"src_pin": "ReturnValue",
					"dst_node": "029C11E64CF6AF7338C79E9B194F41C0",
					"dst_pin": "Door"
				},
				{
					"src_node": "029C11E64CF6AF7338C79E9B194F41C0",
					"src_pin": "then",
					"dst_node": "87771A4547AF4F61475CC1873ECF799C",
					"dst_pin": "execute"
				},
				{
					"src_node": "87771A4547AF4F61475CC1873ECF799C",
					"src_pin": "then",
					"dst_node": "FD93423E4D615E7874560CB862FAD44B",
					"dst_pin": "execute"
				},
				{
					"src_node": "87771A4547AF4F61475CC1873ECF799C",
					"src_pin": "ReturnValue",
					"dst_node": "FD93423E4D615E7874560CB862FAD44B",
					"dst_pin": "Door2"
				},
				{
					"src_node": "C0C966104B56DFAAEC768DBF1AE0943F",
					"src_pin": "ReturnValue",
					"dst_node": "3DCD9CCB4F5F732929C4C69CC8B42FDA",
					"dst_pin": "RelativeTransform"
				},
				{
					"src_node": "BB214D444717D57383BB87B12A4EE5B2",
					"src_pin": "X",
					"dst_node": "B2B33F954D032AD3FDB71C8D69B075B1",
					"dst_pin": "A"
				},
				{
					"src_node": "BB214D444717D57383BB87B12A4EE5B2",
					"src_pin": "X",
					"dst_node": "9F02EB43420757AA2BE5CC8798A809A5",
					"dst_pin": "A"
				},
				{
					"src_node": "BB214D444717D57383BB87B12A4EE5B2",
					"src_pin": "Z",
					"dst_node": "B5D658C64B2368978E0EBFA4B72F9E32",
					"dst_pin": "A"
				},
				{
					"src_node": "BB214D444717D57383BB87B12A4EE5B2",
					"src_pin": "Z",
					"dst_node": "BA9319A64D380845A2495A9325CE94B9",
					"dst_pin": "A"
				},
				{
					"src_node": "B5D658C64B2368978E0EBFA4B72F9E32",
					"src_pin": "ReturnValue",
					"dst_node": "C0C966104B56DFAAEC768DBF1AE0943F",
					"dst_pin": "Location_Z"
				},
				{
					"src_node": "B5D658C64B2368978E0EBFA4B72F9E32",
					"src_pin": "ReturnValue",
					"dst_node": "B874C03F4654EAF6070BE88CCB59AF54",
					"dst_pin": "Location_Z"
				},
				{
					"src_node": "BA9319A64D380845A2495A9325CE94B9",
					"src_pin": "ReturnValue",
					"dst_node": "C0C966104B56DFAAEC768DBF1AE0943F",
					"dst_pin": "Scale_Z"
				},
				{
					"src_node": "BA9319A64D380845A2495A9325CE94B9",
					"src_pin": "ReturnValue",
					"dst_node": "B874C03F4654EAF6070BE88CCB59AF54",
					"dst_pin": "Scale_Z"
				},
				{
					"src_node": "B2B33F954D032AD3FDB71C8D69B075B1",
					"src_pin": "ReturnValue",
					"dst_node": "C0C966104B56DFAAEC768DBF1AE0943F",
					"dst_pin": "Scale_X"
				},
				{
					"src_node": "B2B33F954D032AD3FDB71C8D69B075B1",
					"src_pin": "ReturnValue",
					"dst_node": "B874C03F4654EAF6070BE88CCB59AF54",
					"dst_pin": "Scale_X"
				},
				{
					"src_node": "134ECDE04A1EDB66C89AFDA434B051DB",
					"src_pin": "Door Thickness",
					"dst_node": "C0C966104B56DFAAEC768DBF1AE0943F",
					"dst_pin": "Scale_Y"
				},
				{
					"src_node": "134ECDE04A1EDB66C89AFDA434B051DB",
					"src_pin": "Door Thickness",
					"dst_node": "B874C03F4654EAF6070BE88CCB59AF54",
					"dst_pin": "Scale_Y"
				},
				{
					"src_node": "369AAD3E424EF063865A6096F5B02B9A",
					"src_pin": "Door Size",
					"dst_node": "0A7A272E415902AA90E394B4A656A27C",
					"dst_pin": "A"
				},
				{
					"src_node": "0A7A272E415902AA90E394B4A656A27C",
					"src_pin": "ReturnValue",
					"dst_node": "BB214D444717D57383BB87B12A4EE5B2",
					"dst_pin": "InVec"
				},
				{
					"src_node": "9F02EB43420757AA2BE5CC8798A809A5",
					"src_pin": "ReturnValue",
					"dst_node": "C0C966104B56DFAAEC768DBF1AE0943F",
					"dst_pin": "Location_X"
				},
				{
					"src_node": "9F02EB43420757AA2BE5CC8798A809A5",
					"src_pin": "ReturnValue",
					"dst_node": "26B3F9434B732BAD29E106B441512D52",
					"dst_pin": "A"
				},
				{
					"src_node": "B874C03F4654EAF6070BE88CCB59AF54",
					"src_pin": "ReturnValue",
					"dst_node": "87771A4547AF4F61475CC1873ECF799C",
					"dst_pin": "RelativeTransform"
				},
				{
					"src_node": "26B3F9434B732BAD29E106B441512D52",
					"src_pin": "ReturnValue",
					"dst_node": "B874C03F4654EAF6070BE88CCB59AF54",
					"dst_pin": "Location_X"
				},
				{
					"src_node": "574D2A1B4EE8163C54BAE5AA4950826C",
					"src_pin": "ReturnValue",
					"dst_node": "AACD76FC44B2F703BCF187A74E0704A5",
					"dst_pin": "Scale_Y"
				},
				{
					"src_node": "B78C75894272A5985C8B60BE60DF2DE2",
					"src_pin": "ReturnValue",
					"dst_node": "01DD5E95440D410BF997D5AD86BAD9E9",
					"dst_pin": "Scale_Y"
				}
			]
		},
		{
			"name": "Set Mesh",
			"graph_type": "function",
			"inputs": [],
			"outputs": [],
			"is_pure": false,
			"category": "",
			"nodes": [
				{
					"uid": "7C2A26054A428D083CDF19A2C3350B74",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 2560,
					"pos_y": -544,
					"node_guid": "7C2A26054A428D083CDF19A2C3350B74",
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
						"then": "263A3342465DCDEA6275A6AC34FD7B6A",
						"NewMesh": "BA975AFB453CFF0B65A18AA860B5E8C0",
						"RelativeTransform": "D1CA3463499FFCBB335FA5BEC4E28FD3",
						"Material": "BAFE1309499A9B0FC93DA2AD460E2E28",
						"NewMobility": "61B948A74A6A549FE24BC19D8FD7E7CC"
					}
				},
				{
					"uid": "DB9B1E294719ED5DE55453B088A7C1C4",
					"node_class": "K2Node_AddComponent",
					"pos_x": 3072,
					"pos_y": -560,
					"node_guid": "DB9B1E294719ED5DE55453B088A7C1C4",
					"member_name": "",
					"function_ref": "AddComponent",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"TemplateName": "NODE_AddStaticMeshComponent-1",
						"bManualAttachment": "false",
						"bDeferredFinish": "false"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "511431D24A908103BE89E488836721B9",
						"then": "D5A3DC4D4BE0C1079050ABABD83EEA92",
						"self": "830DB28E485A6D343D368295FD418519",
						"TemplateName": "C2442FBB4E4D74C1D780BC9527E21C67",
						"bManualAttachment": "90102F424C66C81E5922359238A64FED",
						"RelativeTransform": "1D7E76F54A9996E9589927AB232C6321",
						"ComponentTemplateContext": "6BD9930B4C3A9A80065A1CBA678D5A03",
						"bDeferredFinish": "FCF1A5D44563283CE52A5DAAA1D95A3B",
						"ReturnValue": "DB03A84D4A68F50B9CB723B8C8676E49"
					}
				},
				{
					"uid": "C2B3FDFB490166931E340EA77FC16B09",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3392,
					"pos_y": -352,
					"node_guid": "C2B3FDFB490166931E340EA77FC16B09",
					"member_name": "",
					"function_ref": "/Script/Engine.PrimitiveComponent::SetMaterial",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"ElementIndex": "0"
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
						"execute": "B3CDAE574551F4EBCCE9FD82C746F6BC",
						"then": "1B6DADD04753C9471F2C199DE0467458",
						"self": "BE10C9594652F834803C73A4A35AA0C6",
						"ElementIndex": "C6C09D214437681F20B3C8A48AF10C1E",
						"Material": "7EF46A7B4CD9465C3FD5D1B995B7E5EC"
					}
				},
				{
					"uid": "AF2771C6423EE18D6EDB73B082BED3C1",
					"node_class": "K2Node_MacroInstance",
					"pos_x": 3088,
					"pos_y": -336,
					"node_guid": "AF2771C6423EE18D6EDB73B082BED3C1",
					"member_name": "IsValid",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"MacroGraph": "/Engine/EditorBlueprintResources/StandardMacros.StandardMacros:IsValid"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"exec": "7D245B8D410D1C0BDF48B89426D08E4D",
						"InputObject": "44A3E6984416FE163A387AAC872D4BE7",
						"Is Valid": "6C164B7E45528CDB516C9EAE89E4375B",
						"Is Not Valid": "3649E1024B30786919840389C423AEBC"
					}
				},
				{
					"uid": "DFD2F36642A991A646CF64BEB2D0580C",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3408,
					"pos_y": -560,
					"node_guid": "DFD2F36642A991A646CF64BEB2D0580C",
					"member_name": "",
					"function_ref": "/Script/Engine.StaticMeshComponent::SetStaticMesh",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.StaticMeshComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "47375546489D4B4F353E4F821DC574B3",
						"then": "EAC212C9488E05550F84A4A22C5295A0",
						"self": "05964EF84E527970E51B0E8EB1F5AA7A",
						"NewMesh": "03BA716F4DE0FD5AF161B9B94FB38D61",
						"ReturnValue": "8969E7A54D6F20B4E47F5D9518FF983E"
					}
				},
				{
					"uid": "0D45D5FB4EEA8378394BABA8E8C87A0E",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3744,
					"pos_y": -560,
					"node_guid": "0D45D5FB4EEA8378394BABA8E8C87A0E",
					"member_name": "",
					"function_ref": "/Script/Engine.SceneComponent::SetMobility",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.SceneComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "E51272D444E8A88F987A07BD2B7864B9",
						"then": "A8DDC9A94B0643DE35BBED991F7C054F",
						"self": "B805DA4347424566AF4CCBA88D6A37BC",
						"NewMobility": "62AF30E04E680526FBA2F3A2E863B64A"
					}
				},
				{
					"uid": "3D6C5D7F406DC938705FBBA9694A4978",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 2832,
					"pos_y": -544,
					"node_guid": "3D6C5D7F406DC938705FBBA9694A4978",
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
					},
					"pin_ids":
					{
						"execute": "598BBCC64AC54B853743A0808722638E",
						"then_0": "77C2FBBE4F9C2382F13833B88F49002E",
						"then_1": "39CE5EBE4C64F3A5E61A1EBFE441BFEB"
					}
				},
				{
					"uid": "432153AF41D7D64E07DC65B89C0EB432",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3104,
					"pos_y": -224,
					"node_guid": "432153AF41D7D64E07DC65B89C0EB432",
					"member_name": "Material",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"VariableScope": "Local",
						"VariableScopeName": "Set Mesh",
						"VariableType": "object/MaterialInterface",
						"VariableContainer": "single",
						"VariableKind": "Parameter"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Material": "DB4C8EA14B0BD024ABE9B8B569276E6C"
					}
				},
				{
					"uid": "78A74389445D690CCD3C2283E9BB4B31",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3744,
					"pos_y": -416,
					"node_guid": "78A74389445D690CCD3C2283E9BB4B31",
					"member_name": "NewMobility",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"VariableScope": "Local",
						"VariableScopeName": "Set Mesh",
						"VariableType": "byte/EComponentMobility",
						"VariableContainer": "single",
						"VariableKind": "Parameter"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"NewMobility": "6509486D42A17CFBB1657BB1346C4E7D"
					}
				},
				{
					"uid": "62C6843E44E4C175AA30E691D03D0080",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3408,
					"pos_y": -416,
					"node_guid": "62C6843E44E4C175AA30E691D03D0080",
					"member_name": "NewMesh",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"VariableScope": "Local",
						"VariableScopeName": "Set Mesh",
						"VariableType": "object/StaticMesh",
						"VariableContainer": "single",
						"VariableKind": "Parameter"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"NewMesh": "5583560244E1C498EE639BAAE1A9FD1E"
					}
				}
			],
			"connections": [
				{
					"src_node": "7C2A26054A428D083CDF19A2C3350B74",
					"src_pin": "then",
					"dst_node": "3D6C5D7F406DC938705FBBA9694A4978",
					"dst_pin": "execute"
				},
				{
					"src_node": "7C2A26054A428D083CDF19A2C3350B74",
					"src_pin": "RelativeTransform",
					"dst_node": "DB9B1E294719ED5DE55453B088A7C1C4",
					"dst_pin": "RelativeTransform"
				},
				{
					"src_node": "DB9B1E294719ED5DE55453B088A7C1C4",
					"src_pin": "then",
					"dst_node": "DFD2F36642A991A646CF64BEB2D0580C",
					"dst_pin": "execute"
				},
				{
					"src_node": "DB9B1E294719ED5DE55453B088A7C1C4",
					"src_pin": "ReturnValue",
					"dst_node": "C2B3FDFB490166931E340EA77FC16B09",
					"dst_pin": "self"
				},
				{
					"src_node": "DB9B1E294719ED5DE55453B088A7C1C4",
					"src_pin": "ReturnValue",
					"dst_node": "DFD2F36642A991A646CF64BEB2D0580C",
					"dst_pin": "self"
				},
				{
					"src_node": "DB9B1E294719ED5DE55453B088A7C1C4",
					"src_pin": "ReturnValue",
					"dst_node": "0D45D5FB4EEA8378394BABA8E8C87A0E",
					"dst_pin": "self"
				},
				{
					"src_node": "AF2771C6423EE18D6EDB73B082BED3C1",
					"src_pin": "Is Valid",
					"dst_node": "C2B3FDFB490166931E340EA77FC16B09",
					"dst_pin": "execute"
				},
				{
					"src_node": "DFD2F36642A991A646CF64BEB2D0580C",
					"src_pin": "then",
					"dst_node": "0D45D5FB4EEA8378394BABA8E8C87A0E",
					"dst_pin": "execute"
				},
				{
					"src_node": "3D6C5D7F406DC938705FBBA9694A4978",
					"src_pin": "then_0",
					"dst_node": "DB9B1E294719ED5DE55453B088A7C1C4",
					"dst_pin": "execute"
				},
				{
					"src_node": "3D6C5D7F406DC938705FBBA9694A4978",
					"src_pin": "then_1",
					"dst_node": "AF2771C6423EE18D6EDB73B082BED3C1",
					"dst_pin": "exec"
				},
				{
					"src_node": "432153AF41D7D64E07DC65B89C0EB432",
					"src_pin": "Material",
					"dst_node": "AF2771C6423EE18D6EDB73B082BED3C1",
					"dst_pin": "InputObject"
				},
				{
					"src_node": "432153AF41D7D64E07DC65B89C0EB432",
					"src_pin": "Material",
					"dst_node": "C2B3FDFB490166931E340EA77FC16B09",
					"dst_pin": "Material"
				},
				{
					"src_node": "78A74389445D690CCD3C2283E9BB4B31",
					"src_pin": "NewMobility",
					"dst_node": "0D45D5FB4EEA8378394BABA8E8C87A0E",
					"dst_pin": "NewMobility"
				},
				{
					"src_node": "62C6843E44E4C175AA30E691D03D0080",
					"src_pin": "NewMesh",
					"dst_node": "DFD2F36642A991A646CF64BEB2D0580C",
					"dst_pin": "NewMesh"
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
					"uid": "E81D09FA4D12AD8F50EEF9A3656A3095",
					"node_class": "K2Node_Event",
					"pos_x": -240,
					"pos_y": -208,
					"node_guid": "E81D09FA4D12AD8F50EEF9A3656A3095",
					"member_name": "ReceiveBeginPlay",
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
						"OutputDelegate": "2AF60C584B74100A7638CCA04ED198FE",
						"then": "9BE4589B459E778C1CF4B4ADFC0410A9"
					}
				},
				{
					"uid": "ED8B35B14795D4C31EF7D79DAFEB12C4",
					"node_class": "K2Node_Event",
					"pos_x": -96,
					"pos_y": 96,
					"node_guid": "ED8B35B14795D4C31EF7D79DAFEB12C4",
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
						"OutputDelegate": "4681260A4B8B5D50296BF8AC0FCF6C01",
						"then": "6AA6032E45F80DC1E57F97AC8F3E066D",
						"OtherActor": "21F8826B43F9DFF95FC78DA4322A639D"
					}
				},
				{
					"uid": "DF9163B64C036208213F45886F41016B",
					"node_class": "K2Node_Timeline",
					"pos_x": 1024,
					"pos_y": 96,
					"node_guid": "DF9163B64C036208213F45886F41016B",
					"member_name": "Door Control",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"NewTime": "0.0"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Play": "473ED19943D5D9A579ACBB8A69FA832F",
						"PlayFromStart": "102080C84CC9A83DC0D7A2AC02CA7AF4",
						"Stop": "48BB8FAC474EBC19BC3B1AA5014BF2C0",
						"Reverse": "ED8D09AF48AE638DD1243D852FB91ADF",
						"ReverseFromEnd": "605A554A4F18C20F13E080A25434424E",
						"Update": "7A66B5F342F070D77CBE179B81F5BA1D",
						"Finished": "1CD54D93401EF78355AB4783E0F1A17E",
						"SetNewTime": "3518FBE44B884F7F4609F0BCF5ADB5B4",
						"NewTime": "E35E32C5446C2F766BD8AD84283ABBB2",
						"Direction": "3AC737084D3C3A2423B3CD9F8A107F53",
						"NewTrack_0": "B86DD46F47FA28D2D5CC9FAE49A3FF07"
					}
				},
				{
					"uid": "AC5D070542BD9B57B1EBB89D688A9D8E",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2000,
					"pos_y": 368,
					"node_guid": "AC5D070542BD9B57B1EBB89D688A9D8E",
					"member_name": "Door",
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
						"VariableGuid": "AC3DDC974971FF692DE3DFBAFFF561B5",
						"VariableType": "object/StaticMeshComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Door": "FDB1456242FC908B45A86097256933F2",
						"self": "AE0E0BAF4F071846C96460B218D8E68F"
					}
				},
				{
					"uid": "CBC92CD449B7FF325484CABC2F821F13",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2016,
					"pos_y": 80,
					"node_guid": "CBC92CD449B7FF325484CABC2F821F13",
					"member_name": "",
					"function_ref": "/Script/Engine.SceneComponent::K2_SetRelativeLocation",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"NewLocation": "0, 0, 0",
						"bSweep": "false",
						"bTeleport": "false"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.SceneComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "D8C91D854B2D198ABAC326A9AF3D364B",
						"then": "E5F5F83D424690951DC250903BC1CBE7",
						"self": "356A48174E49EDD02F643B8B0A89057D",
						"NewLocation": "640321DC4DB8AC7712B7119ABE9DAA55",
						"NewLocation_X": "558E66104FADA906C7F7ED91B8D914AA",
						"NewLocation_Y": "133B6B69441DB2C88A478BB5C4D74A5F",
						"NewLocation_Z": "57B7076342DCDA193DE09E960955FA75",
						"bSweep": "A95628644670FCBC2CF04090E0BC3B32",
						"SweepHitResult": "D8FCAC7447DA5560DD2A1E98909AD09C",
						"bTeleport": "8BB09EB146528265F40A79A74868EA46"
					}
				},
				{
					"uid": "9F78709F4FD64C1F84A0E8B28738A8DF",
					"node_class": "K2Node_VariableGet",
					"pos_x": 32,
					"pos_y": -208,
					"node_guid": "9F78709F4FD64C1F84A0E8B28738A8DF",
					"member_name": "Door",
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
						"VariableGuid": "AC3DDC974971FF692DE3DFBAFFF561B5",
						"VariableType": "object/StaticMeshComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "8DC7A8FB4EE6829657B032B75AC5EB2A",
						"then": "14CCA78C48EA1E87BF94B7ADAE5A6C3C",
						"else": "C47E4D03460FEBA89094F5B2469945F1",
						"Door": "FDB1456242FC908B45A86097256933F2",
						"self": "AE0E0BAF4F071846C96460B218D8E68F"
					}
				},
				{
					"uid": "1D8579F7450DF656A1DC4FA33D3C019F",
					"node_class": "K2Node_VariableGet",
					"pos_x": 208,
					"pos_y": -80,
					"node_guid": "1D8579F7450DF656A1DC4FA33D3C019F",
					"member_name": "RelativeLocation",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"VariableScope": "External",
						"VariableOwnerClass": "/Script/Engine.SceneComponent",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"RelativeLocation": "E1ACC18B41642CFB349B37B2985B1BC8",
						"self": "49EB978C4A55012867F8668325136B75"
					}
				},
				{
					"uid": "004B03794F632A389E2A52B9CF2F1871",
					"node_class": "K2Node_VariableSet",
					"pos_x": 240,
					"pos_y": -192,
					"node_guid": "004B03794F632A389E2A52B9CF2F1871",
					"member_name": "Closed Position",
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
						"VariableGuid": "5B87FB27409D156129E2CA8ECC75042C",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "7FA0A1274C114002F758F0847ED9E1A9",
						"then": "AB0000AF4144F5AA0C5D5FA4B8B5C6FA",
						"Closed Position": "5C98225E46A5BE721101DFB554F398CC",
						"Output_Get": "83F4E6BA4698E565608A6390DD05C2A7",
						"self": "81074CDA401F111E8BE1E4B1630DC0E7"
					}
				},
				{
					"uid": "51DA78F94F09AB796BC655AB4A5E1F2B",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1344,
					"pos_y": 183,
					"node_guid": "51DA78F94F09AB796BC655AB4A5E1F2B",
					"member_name": "Closed Position",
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
						"VariableGuid": "5B87FB27409D156129E2CA8ECC75042C",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
						"X": "Closed Position_X",
						"Y": "Closed Position_Y",
						"Z": "Closed Position_Z"
					},
					"pin_ids":
					{
						"Closed Position": "C7F531D143674163A4DFE2ACE0F1F5C8",
						"X": "E7E0559743FAA410147A0EA99463915C",
						"Y": "15A9344F495AFB89E9AE039E2B0BB0D7",
						"Z": "9F09E26A4AEC866C2F90F8AE0472188E",
						"self": "55A37D15420CF0EC20588BB0E8B76F34"
					}
				},
				{
					"uid": "0BA4291847F00529155B13BBE21B65B1",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1472,
					"pos_y": 350,
					"node_guid": "0BA4291847F00529155B13BBE21B65B1",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Lerp",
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
						"self": "99604C314392790CF689C9B3C4B41BBF",
						"A": "EA19BF5746BF311565DA40BB4B845D01",
						"B": "6968DA0C4A3012986EF29CB45CC76F52",
						"Alpha": "ECD2E21042D2BEA0AB397B96CBD0EF45",
						"ReturnValue": "9D8D3BD04A241CCDE476ECA3C2C45CD7"
					}
				},
				{
					"uid": "4FF108654AB43A2DF66EF89D3089DE99",
					"node_class": "K2Node_VariableGet",
					"pos_x": 746,
					"pos_y": 464,
					"node_guid": "4FF108654AB43A2DF66EF89D3089DE99",
					"member_name": "Door Size",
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
						"VariableGuid": "443A41BF4ED832E03CA562BC278E43EC",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
						"X": "Door Size_X",
						"Y": "Door Size_Y",
						"Z": "Door Size_Z"
					},
					"pin_ids":
					{
						"Door Size": "8EBAF13F400CDD33F67549826A538CBD",
						"X": "BC6C041D4CFEAABA6EB92DB2ED21E56E",
						"Y": "B5CC4A074E2207F76AFC78ACD1F60638",
						"Z": "0339C7564E4D1FCD4C70A19A739E63A6",
						"self": "3089032A4E0C5D17FCF4D983AA1BA837"
					}
				},
				{
					"uid": "26116952412956C5FDD3968A6D3DD4CA",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 938,
					"pos_y": 525,
					"node_guid": "26116952412956C5FDD3968A6D3DD4CA",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Multiply_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "-0.500000"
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
						"A": "B1AC63E6471B1334C58CF994AA3D7359",
						"B": "3AF6C087415A003ECB6FE9A4C311D452",
						"ReturnValue": "00BC6FBD46C7870831034481DCEC75B2"
					}
				},
				{
					"uid": "0318B0FC446353E334B2B282C1A20B50",
					"node_class": "K2Node_Event",
					"pos_x": -336,
					"pos_y": 416,
					"node_guid": "0318B0FC446353E334B2B282C1A20B50",
					"member_name": "ReceiveActorEndOverlap",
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
						"OutputDelegate": "B2507D874DAF8EC46099A69526AF5304",
						"then": "898C0BB04BB17CE6CD8B7A9F1E374006",
						"OtherActor": "F19B8F604755E2F2F61C968C590833AA"
					}
				},
				{
					"uid": "47469ED54D71E6EA76436D99D8285E35",
					"node_class": "K2Node_CallArrayFunction",
					"pos_x": -192,
					"pos_y": 547,
					"node_guid": "47469ED54D71E6EA76436D99D8285E35",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetArrayLibrary::Array_Length",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetArrayLibrary"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetArrayLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"self": "C7DEA117472AE822240035BC7B41C26E",
						"TargetArray": "4E46DD3C4CBED2A2881070A69F05970B",
						"ReturnValue": "8E8A243442C768B53238DE9D320E3214"
					}
				},
				{
					"uid": "71A769674AD9EF672A2402B19680A446",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 32,
					"pos_y": 567,
					"node_guid": "71A769674AD9EF672A2402B19680A446",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::EqualEqual_IntInt",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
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
						"A": "7974D9DD451BB14336DE6B8220C8FFDF",
						"B": "75D48219498BC9681ECBF1B6A9E58229",
						"ReturnValue": "62A566BC48FF5E27673A65AE13FCB523",
						"ErrorTolerance": "E6BDB8B4458D77514EB9FFB3DA5DDF46"
					}
				},
				{
					"uid": "F92A66AF466970296880E4B00BBE1CAD",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 16,
					"pos_y": 416,
					"node_guid": "F92A66AF466970296880E4B00BBE1CAD",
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
						"execute": "FB8A596A4726E8CFB608F2B1BE6BBC6A",
						"Condition": "51115B224199ED5899EF7FB87523AF75",
						"True": "63559C4D44A2713E1AD6DC9C9B1536AF",
						"False": "BB76A7D64CBE32E8FADB938EADB74A90"
					}
				},
				{
					"uid": "2E31CE0E42561819440FD680DB044071",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1791,
					"pos_y": 448,
					"node_guid": "2E31CE0E42561819440FD680DB044071",
					"member_name": "Split Door",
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
						"VariableGuid": "2B6E277D499BFDE80C8441A5927D1CE0",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Split Door": "3D88C6244C6BFECE3B79FC8CEEE8ED71",
						"self": "B4B968644015AE901A1AD0BABE840302"
					}
				},
				{
					"uid": "26D868A14402F1EBA75252AEACCEA2DF",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2400,
					"pos_y": 96,
					"node_guid": "26D868A14402F1EBA75252AEACCEA2DF",
					"member_name": "Door2",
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
						"VariableGuid": "AA2355324452C0D7FE8329AA2D9D0FC8",
						"VariableType": "object/StaticMeshComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "499E9D31447ECCFA9C5259B05592A359",
						"then": "77C28C7E49160125A113CDAE6C3807D5",
						"else": "658500C743122615B53FBA81CFFE8299",
						"Door2": "FDB1456242FC908B45A86097256933F2",
						"self": "AE0E0BAF4F071846C96460B218D8E68F"
					}
				},
				{
					"uid": "EC3D102D4C330FB618AD838042D31776",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2608,
					"pos_y": 80,
					"node_guid": "EC3D102D4C330FB618AD838042D31776",
					"member_name": "",
					"function_ref": "/Script/Engine.SceneComponent::K2_SetRelativeLocation",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"NewLocation": "0, 0, 0",
						"bSweep": "false",
						"bTeleport": "false"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.SceneComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "D8C91D854B2D198ABAC326A9AF3D364B",
						"then": "E5F5F83D424690951DC250903BC1CBE7",
						"self": "356A48174E49EDD02F643B8B0A89057D",
						"NewLocation": "640321DC4DB8AC7712B7119ABE9DAA55",
						"NewLocation_X": "558E66104FADA906C7F7ED91B8D914AA",
						"NewLocation_Y": "133B6B69441DB2C88A478BB5C4D74A5F",
						"NewLocation_Z": "57B7076342DCDA193DE09E960955FA75",
						"bSweep": "A95628644670FCBC2CF04090E0BC3B32",
						"SweepHitResult": "D8FCAC7447DA5560DD2A1E98909AD09C",
						"bTeleport": "8BB09EB146528265F40A79A74868EA46"
					}
				},
				{
					"uid": "ADD36AAD442A557755BF54AF694F38BE",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1713,
					"pos_y": 320,
					"node_guid": "ADD36AAD442A557755BF54AF694F38BE",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::SelectFloat",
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
						"self": "7F21DE5549F4494412BCEEB265A7F600",
						"A": "6D904BE9439B66441B2AF4AE918C8982",
						"B": "9A4C4D7E45497786D5D733A173E48970",
						"bPickA": "D52222174E21B23CBC24EFA1EDEF67E8",
						"ReturnValue": "7C58767B460BC248F42319836C3694D2"
					}
				},
				{
					"uid": "E26DCFA548843AF90DB03BB68992AD68",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1520,
					"pos_y": 160,
					"node_guid": "E26DCFA548843AF90DB03BB68992AD68",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Lerp",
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
						"self": "99604C314392790CF689C9B3C4B41BBF",
						"A": "EA19BF5746BF311565DA40BB4B845D01",
						"B": "6968DA0C4A3012986EF29CB45CC76F52",
						"Alpha": "ECD2E21042D2BEA0AB397B96CBD0EF45",
						"ReturnValue": "9D8D3BD04A241CCDE476ECA3C2C45CD7"
					}
				},
				{
					"uid": "FE13469F40015BA33A5758ADB6AB372F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1760,
					"pos_y": 160,
					"node_guid": "FE13469F40015BA33A5758ADB6AB372F",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::SelectFloat",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"B": "0.0"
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
						"self": "7F21DE5549F4494412BCEEB265A7F600",
						"A": "6D904BE9439B66441B2AF4AE918C8982",
						"B": "9A4C4D7E45497786D5D733A173E48970",
						"bPickA": "D52222174E21B23CBC24EFA1EDEF67E8",
						"ReturnValue": "7C58767B460BC248F42319836C3694D2"
					}
				},
				{
					"uid": "3C193AC342BF178C062BFF84FBBFC5ED",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 944,
					"pos_y": 445,
					"node_guid": "3C193AC342BF178C062BFF84FBBFC5ED",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Multiply_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "1.500000"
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
						"A": "883E110B4E9AC6BA4E55F3AC91F64B5E",
						"B": "D196812749A618CB29031FAAF252C1BF",
						"ReturnValue": "7DE2E5E94FAFFD6761D9829097313A76"
					}
				},
				{
					"uid": "22180A46440A1637C201349B46B20584",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2608,
					"pos_y": 368,
					"node_guid": "22180A46440A1637C201349B46B20584",
					"member_name": "Closed Position",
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
						"VariableGuid": "5B87FB27409D156129E2CA8ECC75042C",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
						"X": "Closed Position_X",
						"Y": "Closed Position_Y",
						"Z": "Closed Position_Z"
					},
					"pin_ids":
					{
						"Closed Position": "18F9F74B4C412C30CC08BCB8090ED6BF",
						"X": "B4ABF1D44C07EC16F54EF9A983CFF90B",
						"Y": "2990D00841794E3FE8ABEE99D6F05F35",
						"Z": "19969BF44826D02F76A89B95A9359E6A",
						"self": "7C5559BD4E797A62779839B113D95138"
					}
				},
				{
					"uid": "FF0941E646A8B52468F335B18DB1C666",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2192,
					"pos_y": 512,
					"node_guid": "FF0941E646A8B52468F335B18DB1C666",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Lerp",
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
						"self": "99604C314392790CF689C9B3C4B41BBF",
						"A": "EA19BF5746BF311565DA40BB4B845D01",
						"B": "6968DA0C4A3012986EF29CB45CC76F52",
						"Alpha": "ECD2E21042D2BEA0AB397B96CBD0EF45",
						"ReturnValue": "9D8D3BD04A241CCDE476ECA3C2C45CD7"
					}
				},
				{
					"uid": "B1F4117E47A7485383A71B9054A8CABE",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 1982,
					"pos_y": 528,
					"node_guid": "B1F4117E47A7485383A71B9054A8CABE",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Multiply_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "-1.000000"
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
						"A": "883E110B4E9AC6BA4E55F3AC91F64B5E",
						"B": "D196812749A618CB29031FAAF252C1BF",
						"ReturnValue": "7DE2E5E94FAFFD6761D9829097313A76"
					}
				},
				{
					"uid": "3010E9B5447C5D37F2D70CBD1F1F6B3E",
					"node_class": "K2Node_VariableSet",
					"pos_x": 784,
					"pos_y": -192,
					"node_guid": "3010E9B5447C5D37F2D70CBD1F1F6B3E",
					"member_name": "Closed Position_0",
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
						"VariableGuid": "4EC947C940CB497CDED48790E99A5D32",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "7FA0A1274C114002F758F0847ED9E1A9",
						"then": "AB0000AF4144F5AA0C5D5FA4B8B5C6FA",
						"Closed Position_0": "5C98225E46A5BE721101DFB554F398CC",
						"Output_Get": "83F4E6BA4698E565608A6390DD05C2A7",
						"self": "81074CDA401F111E8BE1E4B1630DC0E7"
					}
				},
				{
					"uid": "5689B8914149F839163F9880E1DE9830",
					"node_class": "K2Node_VariableGet",
					"pos_x": 560,
					"pos_y": -208,
					"node_guid": "5689B8914149F839163F9880E1DE9830",
					"member_name": "Door2",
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
						"VariableGuid": "AA2355324452C0D7FE8329AA2D9D0FC8",
						"VariableType": "object/StaticMeshComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "1CBD3F634D7894F9700133A155D06697",
						"then": "EB2495B441AA00AD98D57F859143CDDD",
						"else": "F84547D147650B7F3F3ABC925D235A27",
						"Door2": "17F6197743268BA3AD27FFA8D7E9796F",
						"self": "D60BFE434E6EE6B680BD618E80A5208D"
					}
				},
				{
					"uid": "0286BFE44E5F7CB847B250AA36E6DF62",
					"node_class": "K2Node_VariableGet",
					"pos_x": 736,
					"pos_y": -96,
					"node_guid": "0286BFE44E5F7CB847B250AA36E6DF62",
					"member_name": "RelativeLocation",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"VariableScope": "External",
						"VariableOwnerClass": "/Script/Engine.SceneComponent",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"RelativeLocation": "72CF1F274D9A05BF86DED4B94E4FCE3C",
						"self": "0CAB76724A7D5D2275D9E9AA4B56D897"
					}
				},
				{
					"uid": "F4919EB94A6EA9D49DCE2480BCA2252A",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1984,
					"pos_y": 416,
					"node_guid": "F4919EB94A6EA9D49DCE2480BCA2252A",
					"member_name": "Closed Position_0",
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
						"VariableGuid": "4EC947C940CB497CDED48790E99A5D32",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
						"Closed Position": "Closed Position_0",
						"X": "Closed Position_0_X",
						"Y": "Closed Position_0_Y",
						"Z": "Closed Position_0_Z"
					},
					"pin_ids":
					{
						"Closed Position": "7837FBCD4405A771278AD898397C1EC0",
						"X": "5C8C837B4D73A7D340C776A7E89DA888",
						"Y": "217166724245A6CFA9032994C10A9BEA",
						"Z": "635599BD499D5A203849DC8C7DBF98F1",
						"self": "A6B38CBA440E65AB52FFA89EEA588EFF"
					}
				},
				{
					"uid": "78764A0C4324DF9CD8186BB89434CC0F",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 1152,
					"pos_y": 528,
					"node_guid": "78764A0C4324DF9CD8186BB89434CC0F",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Add_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "5.000000"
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
						"A": "5DFD60E14A253C861521E18884824B0B",
						"B": "842B9A4742FA119731AE8AAE545091A1",
						"ReturnValue": "C07972DD45B06BFB53B7A29AF3A80BF2"
					}
				},
				{
					"uid": "769834AE4D7CC15BBF5DACA0AF34CC71",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 1136,
					"pos_y": 448,
					"node_guid": "769834AE4D7CC15BBF5DACA0AF34CC71",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Add_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "-10.000000"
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
						"A": "5DFD60E14A253C861521E18884824B0B",
						"B": "842B9A4742FA119731AE8AAE545091A1",
						"ReturnValue": "C07972DD45B06BFB53B7A29AF3A80BF2"
					}
				},
				{
					"uid": "55DEB9744F7AF19FE35C6DA12E92070D",
					"node_class": "K2Node_VariableGet",
					"pos_x": -656,
					"pos_y": 560,
					"node_guid": "55DEB9744F7AF19FE35C6DA12E92070D",
					"member_name": "Box",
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
						"VariableType": "object/BoxComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Box": "3F46ED0C4804304AF13C1AB50C7FA93D",
						"self": "0E0E41FB44C4F0072C37559B62987661"
					}
				},
				{
					"uid": "EDEC52254F254FB7C291A8ADF8E3FC5D",
					"node_class": "K2Node_CallFunction",
					"pos_x": -528,
					"pos_y": 528,
					"node_guid": "EDEC52254F254FB7C291A8ADF8E3FC5D",
					"member_name": "",
					"function_ref": "/Script/Engine.PrimitiveComponent::GetOverlappingActors",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"ClassFilter": "/Script/Engine.Character"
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
						"self": "CBF465634CF045489E3552AC76D18935",
						"OverlappingActors": "6B63A13E4DB300A88652C78532ACF0CD",
						"ClassFilter": "DE354E6F48B62CF280DE5899AEE30DD6"
					}
				},
				{
					"uid": "FE9D60DC48026C19F64751988BB41C69",
					"node_class": "K2Node_CustomEvent",
					"pos_x": 672,
					"pos_y": 80,
					"node_guid": "FE9D60DC48026C19F64751988BB41C69",
					"member_name": "Open Door",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"NetFlags": "0",
						"CallInEditor": "false",
						"IsDeprecated": "false"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"OutputDelegate": "0134B8D94E3E75BEE2154E8B2E6E98CA",
						"then": "BBC20BC14294F4E4C29B129234995C07"
					}
				},
				{
					"uid": "5E7157A542F3049F534C80A79C5D83DF",
					"node_class": "K2Node_CallFunction",
					"pos_x": 176,
					"pos_y": 80,
					"node_guid": "5E7157A542F3049F534C80A79C5D83DF",
					"member_name": "",
					"function_ref": "Open Door",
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
						"execute": "3ABE989E4932647244932390B913FC0B",
						"then": "530D5C8849E2557356B8C898FDEBF9B0",
						"self": "DD827FF144C4493DFA38A4ACEE147A70"
					}
				},
				{
					"uid": "0BB37A7441202F7E8F39388E63A2EE89",
					"node_class": "K2Node_CustomEvent",
					"pos_x": 672,
					"pos_y": 192,
					"node_guid": "0BB37A7441202F7E8F39388E63A2EE89",
					"member_name": "Close Door",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"NetFlags": "0",
						"CallInEditor": "false",
						"IsDeprecated": "false"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"OutputDelegate": "168178934B569127CC1A5CB7013A4F35",
						"then": "2B82165545AB2421753D2E879FABE839"
					}
				},
				{
					"uid": "6AB508AA4224E2BFA1A869A1188E6B52",
					"node_class": "K2Node_CallFunction",
					"pos_x": 240,
					"pos_y": 400,
					"node_guid": "6AB508AA4224E2BFA1A869A1188E6B52",
					"member_name": "",
					"function_ref": "Close Door",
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
						"execute": "C3F17BF9453BB10889FDF9A4E6BA8EDE",
						"then": "F7A4EE2C44F15A5C01BA0181E34507EA",
						"self": "E968F5E148DF96250BBE6A98921C6EE0"
					}
				}
			],
			"connections": [
				{
					"src_node": "E81D09FA4D12AD8F50EEF9A3656A3095",
					"src_pin": "then",
					"dst_node": "9F78709F4FD64C1F84A0E8B28738A8DF",
					"dst_pin": "execute"
				},
				{
					"src_node": "ED8B35B14795D4C31EF7D79DAFEB12C4",
					"src_pin": "then",
					"dst_node": "5E7157A542F3049F534C80A79C5D83DF",
					"dst_pin": "execute"
				},
				{
					"src_node": "DF9163B64C036208213F45886F41016B",
					"src_pin": "Update",
					"dst_node": "CBC92CD449B7FF325484CABC2F821F13",
					"dst_pin": "execute"
				},
				{
					"src_node": "DF9163B64C036208213F45886F41016B",
					"src_pin": "NewTrack_0",
					"dst_node": "0BA4291847F00529155B13BBE21B65B1",
					"dst_pin": "Alpha"
				},
				{
					"src_node": "DF9163B64C036208213F45886F41016B",
					"src_pin": "NewTrack_0",
					"dst_node": "E26DCFA548843AF90DB03BB68992AD68",
					"dst_pin": "Alpha"
				},
				{
					"src_node": "DF9163B64C036208213F45886F41016B",
					"src_pin": "NewTrack_0",
					"dst_node": "FF0941E646A8B52468F335B18DB1C666",
					"dst_pin": "Alpha"
				},
				{
					"src_node": "AC5D070542BD9B57B1EBB89D688A9D8E",
					"src_pin": "Door",
					"dst_node": "CBC92CD449B7FF325484CABC2F821F13",
					"dst_pin": "self"
				},
				{
					"src_node": "CBC92CD449B7FF325484CABC2F821F13",
					"src_pin": "then",
					"dst_node": "26D868A14402F1EBA75252AEACCEA2DF",
					"dst_pin": "execute"
				},
				{
					"src_node": "9F78709F4FD64C1F84A0E8B28738A8DF",
					"src_pin": "then",
					"dst_node": "004B03794F632A389E2A52B9CF2F1871",
					"dst_pin": "execute"
				},
				{
					"src_node": "9F78709F4FD64C1F84A0E8B28738A8DF",
					"src_pin": "Door",
					"dst_node": "1D8579F7450DF656A1DC4FA33D3C019F",
					"dst_pin": "self"
				},
				{
					"src_node": "1D8579F7450DF656A1DC4FA33D3C019F",
					"src_pin": "RelativeLocation",
					"dst_node": "004B03794F632A389E2A52B9CF2F1871",
					"dst_pin": "Closed Position"
				},
				{
					"src_node": "004B03794F632A389E2A52B9CF2F1871",
					"src_pin": "then",
					"dst_node": "5689B8914149F839163F9880E1DE9830",
					"dst_pin": "execute"
				},
				{
					"src_node": "51DA78F94F09AB796BC655AB4A5E1F2B",
					"src_pin": "Closed Position_X",
					"dst_node": "E26DCFA548843AF90DB03BB68992AD68",
					"dst_pin": "A"
				},
				{
					"src_node": "51DA78F94F09AB796BC655AB4A5E1F2B",
					"src_pin": "Closed Position_Y",
					"dst_node": "CBC92CD449B7FF325484CABC2F821F13",
					"dst_pin": "NewLocation_Y"
				},
				{
					"src_node": "51DA78F94F09AB796BC655AB4A5E1F2B",
					"src_pin": "Closed Position_Z",
					"dst_node": "0BA4291847F00529155B13BBE21B65B1",
					"dst_pin": "A"
				},
				{
					"src_node": "51DA78F94F09AB796BC655AB4A5E1F2B",
					"src_pin": "Closed Position_Z",
					"dst_node": "ADD36AAD442A557755BF54AF694F38BE",
					"dst_pin": "A"
				},
				{
					"src_node": "0BA4291847F00529155B13BBE21B65B1",
					"src_pin": "ReturnValue",
					"dst_node": "ADD36AAD442A557755BF54AF694F38BE",
					"dst_pin": "B"
				},
				{
					"src_node": "4FF108654AB43A2DF66EF89D3089DE99",
					"src_pin": "Door Size_X",
					"dst_node": "3C193AC342BF178C062BFF84FBBFC5ED",
					"dst_pin": "A"
				},
				{
					"src_node": "4FF108654AB43A2DF66EF89D3089DE99",
					"src_pin": "Door Size_Z",
					"dst_node": "26116952412956C5FDD3968A6D3DD4CA",
					"dst_pin": "A"
				},
				{
					"src_node": "26116952412956C5FDD3968A6D3DD4CA",
					"src_pin": "ReturnValue",
					"dst_node": "78764A0C4324DF9CD8186BB89434CC0F",
					"dst_pin": "A"
				},
				{
					"src_node": "0318B0FC446353E334B2B282C1A20B50",
					"src_pin": "then",
					"dst_node": "F92A66AF466970296880E4B00BBE1CAD",
					"dst_pin": "execute"
				},
				{
					"src_node": "47469ED54D71E6EA76436D99D8285E35",
					"src_pin": "ReturnValue",
					"dst_node": "71A769674AD9EF672A2402B19680A446",
					"dst_pin": "A"
				},
				{
					"src_node": "71A769674AD9EF672A2402B19680A446",
					"src_pin": "ReturnValue",
					"dst_node": "F92A66AF466970296880E4B00BBE1CAD",
					"dst_pin": "Condition"
				},
				{
					"src_node": "F92A66AF466970296880E4B00BBE1CAD",
					"src_pin": "then",
					"dst_node": "6AB508AA4224E2BFA1A869A1188E6B52",
					"dst_pin": "execute"
				},
				{
					"src_node": "2E31CE0E42561819440FD680DB044071",
					"src_pin": "Split Door",
					"dst_node": "ADD36AAD442A557755BF54AF694F38BE",
					"dst_pin": "bPickA"
				},
				{
					"src_node": "2E31CE0E42561819440FD680DB044071",
					"src_pin": "Split Door",
					"dst_node": "FE13469F40015BA33A5758ADB6AB372F",
					"dst_pin": "bPickA"
				},
				{
					"src_node": "26D868A14402F1EBA75252AEACCEA2DF",
					"src_pin": "then",
					"dst_node": "EC3D102D4C330FB618AD838042D31776",
					"dst_pin": "execute"
				},
				{
					"src_node": "26D868A14402F1EBA75252AEACCEA2DF",
					"src_pin": "Door2",
					"dst_node": "EC3D102D4C330FB618AD838042D31776",
					"dst_pin": "self"
				},
				{
					"src_node": "ADD36AAD442A557755BF54AF694F38BE",
					"src_pin": "ReturnValue",
					"dst_node": "CBC92CD449B7FF325484CABC2F821F13",
					"dst_pin": "NewLocation_Z"
				},
				{
					"src_node": "E26DCFA548843AF90DB03BB68992AD68",
					"src_pin": "ReturnValue",
					"dst_node": "FE13469F40015BA33A5758ADB6AB372F",
					"dst_pin": "A"
				},
				{
					"src_node": "FE13469F40015BA33A5758ADB6AB372F",
					"src_pin": "ReturnValue",
					"dst_node": "CBC92CD449B7FF325484CABC2F821F13",
					"dst_pin": "NewLocation_X"
				},
				{
					"src_node": "3C193AC342BF178C062BFF84FBBFC5ED",
					"src_pin": "ReturnValue",
					"dst_node": "769834AE4D7CC15BBF5DACA0AF34CC71",
					"dst_pin": "A"
				},
				{
					"src_node": "22180A46440A1637C201349B46B20584",
					"src_pin": "Closed Position_Y",
					"dst_node": "EC3D102D4C330FB618AD838042D31776",
					"dst_pin": "NewLocation_Y"
				},
				{
					"src_node": "22180A46440A1637C201349B46B20584",
					"src_pin": "Closed Position_Z",
					"dst_node": "EC3D102D4C330FB618AD838042D31776",
					"dst_pin": "NewLocation_Z"
				},
				{
					"src_node": "FF0941E646A8B52468F335B18DB1C666",
					"src_pin": "ReturnValue",
					"dst_node": "EC3D102D4C330FB618AD838042D31776",
					"dst_pin": "NewLocation_X"
				},
				{
					"src_node": "B1F4117E47A7485383A71B9054A8CABE",
					"src_pin": "ReturnValue",
					"dst_node": "FF0941E646A8B52468F335B18DB1C666",
					"dst_pin": "B"
				},
				{
					"src_node": "5689B8914149F839163F9880E1DE9830",
					"src_pin": "then",
					"dst_node": "3010E9B5447C5D37F2D70CBD1F1F6B3E",
					"dst_pin": "execute"
				},
				{
					"src_node": "5689B8914149F839163F9880E1DE9830",
					"src_pin": "Door2",
					"dst_node": "0286BFE44E5F7CB847B250AA36E6DF62",
					"dst_pin": "self"
				},
				{
					"src_node": "0286BFE44E5F7CB847B250AA36E6DF62",
					"src_pin": "RelativeLocation",
					"dst_node": "3010E9B5447C5D37F2D70CBD1F1F6B3E",
					"dst_pin": "Closed Position_0"
				},
				{
					"src_node": "F4919EB94A6EA9D49DCE2480BCA2252A",
					"src_pin": "Closed Position_0_X",
					"dst_node": "FF0941E646A8B52468F335B18DB1C666",
					"dst_pin": "A"
				},
				{
					"src_node": "78764A0C4324DF9CD8186BB89434CC0F",
					"src_pin": "ReturnValue",
					"dst_node": "0BA4291847F00529155B13BBE21B65B1",
					"dst_pin": "B"
				},
				{
					"src_node": "769834AE4D7CC15BBF5DACA0AF34CC71",
					"src_pin": "ReturnValue",
					"dst_node": "B1F4117E47A7485383A71B9054A8CABE",
					"dst_pin": "A"
				},
				{
					"src_node": "769834AE4D7CC15BBF5DACA0AF34CC71",
					"src_pin": "ReturnValue",
					"dst_node": "E26DCFA548843AF90DB03BB68992AD68",
					"dst_pin": "B"
				},
				{
					"src_node": "55DEB9744F7AF19FE35C6DA12E92070D",
					"src_pin": "Box",
					"dst_node": "EDEC52254F254FB7C291A8ADF8E3FC5D",
					"dst_pin": "self"
				},
				{
					"src_node": "EDEC52254F254FB7C291A8ADF8E3FC5D",
					"src_pin": "OverlappingActors",
					"dst_node": "47469ED54D71E6EA76436D99D8285E35",
					"dst_pin": "TargetArray"
				},
				{
					"src_node": "FE9D60DC48026C19F64751988BB41C69",
					"src_pin": "then",
					"dst_node": "DF9163B64C036208213F45886F41016B",
					"dst_pin": "Play"
				},
				{
					"src_node": "0BB37A7441202F7E8F39388E63A2EE89",
					"src_pin": "then",
					"dst_node": "DF9163B64C036208213F45886F41016B",
					"dst_pin": "Reverse"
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
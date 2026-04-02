# -*- coding: utf-8 -*-
"""
UE Blueprint Export
path:    /Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter_clone3.BP_ThirdPersonCharacter_clone3
Parent:  /Script/Engine.Character
Type:    Normal
Schema:  1
"""
import json

# bp contains the full Blueprint structure in a single LLM-readable Python file.
bp = json.loads(r'''{
	"path": "/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter_clone3.BP_ThirdPersonCharacter_clone3",
	"parent": "/Script/Engine.Character",
	"bp_type": "Normal",
	"name": "BP_ThirdPersonCharacter_clone3",
	"interfaces": [
		"/Game/Input/Touch/BPI_TouchInterface.BPI_TouchInterface_C"
	],
	"variables": [
		{
			"name": "FaceCameraPulseActive",
			"type": "bool",
			"container": "single",
			"default": "False",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "FaceCameraPulseElapsed",
			"type": "real/double",
			"container": "single",
			"default": "0.000000",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "SprintHeld",
			"type": "bool",
			"container": "single",
			"default": "False",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "WalkHeld",
			"type": "bool",
			"container": "single",
			"default": "False",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "MoveForwardAxis",
			"type": "real/double",
			"container": "single",
			"default": "0.000000",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "DashBlurActive",
			"type": "bool",
			"container": "single",
			"default": "False",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "DashBlurElapsed",
			"type": "real/double",
			"container": "single",
			"default": "0.000000",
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
			"name": "CameraBoom",
			"class_name": "SpringArmComponent",
			"parent": "CollisionCylinder",
			"properties":
			{
				"TargetArmLength": "400.000000",
				"bUsePawnControlRotation": "True",
				"RelativeLocation": "(X=0.000000,Y=0.000000,Z=8.492264)"
			}
		},
		{
			"name": "FollowCamera",
			"class_name": "CameraComponent",
			"parent": "CameraBoom",
			"attach_to_name": "SpringEndpoint",
			"properties":
			{
				"OrthoWidth": "512.000000",
				"bAutoCalculateOrthoPlanes": "False",
				"OrthoNearClipPlane": "0.000000",
				"PostProcessBlendWeight": "0.000000",
				"PostProcessSettings": "(bOverride_MotionBlurAmount=True,bOverride_MotionBlurMax=True,MotionBlurAmount=0.850000,MotionBlurMax=8.000000)"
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
					"uid": "9E90D94244058766AFAAD0AA93A113B7",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": -128,
					"pos_y": -208,
					"node_guid": "9E90D94244058766AFAAD0AA93A113B7",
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
						"then": "754B0EAC4559A5D49B3318A6C6C17A21"
					}
				}
			],
			"connections": []
		},
		{
			"name": "Aim",
			"graph_type": "function",
			"inputs": [],
			"outputs": [],
			"is_pure": false,
			"category": "",
			"nodes": [
				{
					"uid": "1C0996714671141444205EBB28686F53",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 384,
					"pos_y": -1920,
					"node_guid": "1C0996714671141444205EBB28686F53",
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
						"then": "C2396D0B4062FC71D2B48A913C6D87FD",
						"X Axis": "37B9FAAE4C346395615097B89BE73711",
						"Y Axis": "6136CE2747DD300F018B37A62BF2A7D9"
					}
				},
				{
					"uid": "E632A86E4C3A0A72C3773D861A439D7F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 592,
					"pos_y": -1936,
					"node_guid": "E632A86E4C3A0A72C3773D861A439D7F",
					"member_name": "",
					"function_ref": "AddControllerYawInput",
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
						"execute": "AC5861FB446F0EA88D28C99EA7B701B6",
						"then": "277A08604193D6C4F351FEA7C319FB08",
						"self": "B24A83054E3C25D7F9D9DBB2CC8F7798",
						"Val": "B385978745DF60A304C47792A02C0269"
					}
				},
				{
					"uid": "EFE0A9C5481843BC1322BD85824A133D",
					"node_class": "K2Node_CallFunction",
					"pos_x": 960,
					"pos_y": -1936,
					"node_guid": "EFE0A9C5481843BC1322BD85824A133D",
					"member_name": "",
					"function_ref": "AddControllerPitchInput",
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
						"execute": "4BD453654770667709F2908855479617",
						"then": "280593954B13B821AE7C45A571B37FB4",
						"self": "E31087FB49A355C8C2143390891857F8",
						"Val": "295193B147CADF66C58E3E934C0F558E"
					}
				}
			],
			"connections": [
				{
					"src_node": "1C0996714671141444205EBB28686F53",
					"src_pin": "then",
					"dst_node": "E632A86E4C3A0A72C3773D861A439D7F",
					"dst_pin": "execute"
				},
				{
					"src_node": "1C0996714671141444205EBB28686F53",
					"src_pin": "X Axis",
					"dst_node": "E632A86E4C3A0A72C3773D861A439D7F",
					"dst_pin": "Val"
				},
				{
					"src_node": "1C0996714671141444205EBB28686F53",
					"src_pin": "Y Axis",
					"dst_node": "EFE0A9C5481843BC1322BD85824A133D",
					"dst_pin": "Val"
				},
				{
					"src_node": "E632A86E4C3A0A72C3773D861A439D7F",
					"src_pin": "then",
					"dst_node": "EFE0A9C5481843BC1322BD85824A133D",
					"dst_pin": "execute"
				}
			]
		},
		{
			"name": "Move",
			"graph_type": "function",
			"inputs": [],
			"outputs": [],
			"is_pure": false,
			"category": "",
			"nodes": [
				{
					"uid": "738035CE461FA1B5E79B05805496F5A9",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 384,
					"pos_y": -1088,
					"node_guid": "738035CE461FA1B5E79B05805496F5A9",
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
						"then": "2D72963D4527E1A16A723EA3A25AF19B",
						"X Axis": "03E46394440A8A48E96E8790B9360DE0",
						"Y Axis": "DDFB9FE74D9DDA536343438B659D06ED"
					}
				},
				{
					"uid": "D225E19D42E2D5E4F3D9B1BE64F126C6",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1232,
					"pos_y": -1184,
					"node_guid": "D225E19D42E2D5E4F3D9B1BE64F126C6",
					"member_name": "",
					"function_ref": "AddMovementInput",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"bForce": "false"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "B629F5F54B5728127871F1830D75560F",
						"then": "B4F2267F407509927C003C858811C040",
						"self": "2F8A8E574DD9288695A177820F3C5F9F",
						"WorldDirection": "F7F1DA6A4A9AD273C811828673CC525C",
						"ScaleValue": "944E2F714D82CC9B729C2599E28C130A",
						"bForce": "36C6B0594E78226D19235C97A266EC4D"
					}
				},
				{
					"uid": "21E5EDF049B020921745DDBC61E6B403",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2160,
					"pos_y": -1184,
					"node_guid": "21E5EDF049B020921745DDBC61E6B403",
					"member_name": "",
					"function_ref": "AddMovementInput",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"bForce": "false"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "B27FCDDF43B9261BD870CE965B82DF38",
						"then": "3489619D4C61A10A00FA138D7A6E7516",
						"self": "ADDDA4724E644BACD850A79243F45A73",
						"WorldDirection": "375CEFD8460F7D3B99771F9AA623A2B8",
						"ScaleValue": "D95413A34BE985375A5C2F905CD8109F",
						"bForce": "8B908E9C4C3F2AF6B0A13EA75A8CEEF5"
					}
				},
				{
					"uid": "842794E24E28C43761FA43BE5DD8242F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1472,
					"pos_y": -1111,
					"node_guid": "842794E24E28C43761FA43BE5DD8242F",
					"member_name": "",
					"function_ref": "GetControlRotation",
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
						"self": "D011E3014D69716E444A2D86C6476361",
						"ReturnValue": "0F95D463465270367FFE39849A126E7A",
						"ReturnValue_Roll": "3EE7F3344E246BDF36542CBECC77EF22",
						"ReturnValue_Pitch": "D50FD7414725FE89AB8C3C8FB585D1FB",
						"ReturnValue_Yaw": "3199264C468B9EB83D321F877BC2125D"
					}
				},
				{
					"uid": "23398838429F443284B8EF89A3F7C907",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1776,
					"pos_y": -1102,
					"node_guid": "23398838429F443284B8EF89A3F7C907",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::GetForwardVector",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"InRot": "0, 0, 0",
						"InRot_Roll": "0.0",
						"InRot_Pitch": "0.0"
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
						"self": "31C3E1EF47400A2E67A39D86EB3EEED2",
						"InRot": "29C1370846AA1E947FA3BAB6DB301551",
						"InRot_Roll": "AD6174DD4B30702AE0668AA6F57964E8",
						"InRot_Pitch": "E62EF193450A208507B3E995D0E1F918",
						"InRot_Yaw": "F044E37F40779FCC241E51AB86166BA4",
						"ReturnValue": "A11EE8A242078F193943ADABBF94C850"
					}
				},
				{
					"uid": "953A4FD84731DF456FD4BABDAD65BDB5",
					"node_class": "K2Node_CallFunction",
					"pos_x": 864,
					"pos_y": -1101,
					"node_guid": "953A4FD84731DF456FD4BABDAD65BDB5",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::GetRightVector",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"InRot": "0, 0, 0",
						"InRot_Pitch": "0.0"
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
						"self": "B5EAF7D54A2033CB177E2AB8AAB4E3F7",
						"InRot": "6DBBAE2342347D29F3D31BA4406909FF",
						"InRot_Roll": "CEB2974047CBFCB794BD539FB68BF874",
						"InRot_Pitch": "D84205844F40825A9804CEB8D0219077",
						"InRot_Yaw": "2BBCE0C0498757C4EE953594820E22C9",
						"ReturnValue": "33DFED17440FCC060AD90C92ED76804C"
					}
				},
				{
					"uid": "CED282384B4B247BD3F21CB9F469CA5E",
					"node_class": "K2Node_CallFunction",
					"pos_x": 560,
					"pos_y": -1116,
					"node_guid": "CED282384B4B247BD3F21CB9F469CA5E",
					"member_name": "",
					"function_ref": "GetControlRotation",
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
						"self": "D011E3014D69716E444A2D86C6476361",
						"ReturnValue": "0F95D463465270367FFE39849A126E7A",
						"ReturnValue_Roll": "3EE7F3344E246BDF36542CBECC77EF22",
						"ReturnValue_Pitch": "D50FD7414725FE89AB8C3C8FB585D1FB",
						"ReturnValue_Yaw": "3199264C468B9EB83D321F877BC2125D"
					}
				}
			],
			"connections": [
				{
					"src_node": "738035CE461FA1B5E79B05805496F5A9",
					"src_pin": "then",
					"dst_node": "D225E19D42E2D5E4F3D9B1BE64F126C6",
					"dst_pin": "execute"
				},
				{
					"src_node": "738035CE461FA1B5E79B05805496F5A9",
					"src_pin": "X Axis",
					"dst_node": "D225E19D42E2D5E4F3D9B1BE64F126C6",
					"dst_pin": "ScaleValue"
				},
				{
					"src_node": "738035CE461FA1B5E79B05805496F5A9",
					"src_pin": "Y Axis",
					"dst_node": "21E5EDF049B020921745DDBC61E6B403",
					"dst_pin": "ScaleValue"
				},
				{
					"src_node": "D225E19D42E2D5E4F3D9B1BE64F126C6",
					"src_pin": "then",
					"dst_node": "21E5EDF049B020921745DDBC61E6B403",
					"dst_pin": "execute"
				},
				{
					"src_node": "842794E24E28C43761FA43BE5DD8242F",
					"src_pin": "ReturnValue_Yaw",
					"dst_node": "23398838429F443284B8EF89A3F7C907",
					"dst_pin": "InRot_Yaw"
				},
				{
					"src_node": "23398838429F443284B8EF89A3F7C907",
					"src_pin": "ReturnValue",
					"dst_node": "21E5EDF049B020921745DDBC61E6B403",
					"dst_pin": "WorldDirection"
				},
				{
					"src_node": "953A4FD84731DF456FD4BABDAD65BDB5",
					"src_pin": "ReturnValue",
					"dst_node": "D225E19D42E2D5E4F3D9B1BE64F126C6",
					"dst_pin": "WorldDirection"
				},
				{
					"src_node": "CED282384B4B247BD3F21CB9F469CA5E",
					"src_pin": "ReturnValue_Roll",
					"dst_node": "953A4FD84731DF456FD4BABDAD65BDB5",
					"dst_pin": "InRot_Roll"
				},
				{
					"src_node": "CED282384B4B247BD3F21CB9F469CA5E",
					"src_pin": "ReturnValue_Yaw",
					"dst_node": "953A4FD84731DF456FD4BABDAD65BDB5",
					"dst_pin": "InRot_Yaw"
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
					"uid": "DAFB45F74C4D6664B76ABC94C385D62E",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -2784,
					"pos_y": -160,
					"node_guid": "DAFB45F74C4D6664B76ABC94C385D62E",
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
						"InputAction": "/Game/Input/Actions/IA_Jump.IA_Jump"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Triggered": "B4FE58A04F4DAF90A3141BB6D5104EBA",
						"Started": "D9DC9A7540C12892335E1D8178AD78B9",
						"Ongoing": "622BAD27458007342A39978441A1F936",
						"Canceled": "71C62BBB4EA9902E205FBB8EB456C3E6",
						"Completed": "3D4ED14949A097ACE7C37F9BA580CA2E",
						"ActionValue": "22EFD59D4EC121FA0B5E10ABBA4FCD91",
						"ElapsedSeconds": "61CD40B94BCFA25B7D81D2AE8D74CABD",
						"TriggeredSeconds": "F1A5C77B498A8D2F20BEDCA2DFF3A275",
						"InputAction": "D2695105400F71891ECB8498EB119F34"
					}
				},
				{
					"uid": "6D391B7D41AF51761B804FA33DB736E2",
					"node_class": "K2Node_Event",
					"pos_x": -2416,
					"pos_y": -320,
					"node_guid": "6D391B7D41AF51761B804FA33DB736E2",
					"member_name": "Touch Jump End",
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
						"OutputDelegate": "393A7E8E4A0C11238E5226979F6A0602",
						"then": "8542723347B2F1910A0CAA809389914C"
					}
				},
				{
					"uid": "CBF4E04D480B013514BBC591D48EDD04",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2784,
					"pos_y": -256,
					"node_guid": "CBF4E04D480B013514BBC591D48EDD04",
					"member_name": "",
					"function_ref": "StopJumping",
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
						"execute": "BBB67145488E1E3169FC7AAFF2527649",
						"then": "5B51114047AD12FFBCC0B4B41D99E92B",
						"self": "BB0DB88A448B5DFE65B3419931C081A0"
					}
				},
				{
					"uid": "3E9A8A5F48E1EB5CAB30D19E0A8ADD6F",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": 768,
					"pos_y": -1168,
					"node_guid": "3E9A8A5F48E1EB5CAB30D19E0A8ADD6F",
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
						"InputAction": "/Game/Input/Actions/IA_Move.IA_Move"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Triggered": "09A36F78464F253DA33C2980AF183578",
						"Started": "CC74E2FF4C18C63B5516528DFF200904",
						"Ongoing": "400A720B42C0B2AE2956EABC82D71D2F",
						"Canceled": "6E50AFCC4AAA0565E841CDA6659F49F7",
						"Completed": "338646934A07738C385F4DA97588D571",
						"ActionValue": "B209F38F46FF88FD8DE1BC9237887725",
						"ActionValue_X": "15F7C22D452C00422775DCBCE7AD4EA5",
						"ActionValue_Y": "BE383FD541773AC57E6E18A6B4A7398B",
						"ElapsedSeconds": "7021CE214688215BB1EF2984FE01A10F",
						"TriggeredSeconds": "B57BE47D4329B3D0CD977387C35995E5",
						"InputAction": "4E73C20B4730D08EE09BAB899E9A46CD"
					}
				},
				{
					"uid": "6B79392443000AFF2B05C696A3B7ACAC",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": 768,
					"pos_y": -944,
					"node_guid": "6B79392443000AFF2B05C696A3B7ACAC",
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
						"InputAction": "/Game/Input/Actions/IA_Look.IA_Look"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Triggered": "11F9DD464693C8ED5589159170DED186",
						"Started": "1C4488EA4082CABCF8572F9F7F280648",
						"Ongoing": "96BE3A8E43A89A07B45325AA57A81174",
						"Canceled": "9935582145401A2E071AB8B483F4063E",
						"Completed": "C248F5CD442DB7751D80E28610037EDD",
						"ActionValue": "ED4460AC49BA49644FCABAB3CE18F76E",
						"ActionValue_X": "AD7FCE0D47BFED5AA3531D9DB1AB88C8",
						"ActionValue_Y": "41649ECC4BDA0E976D039CB986E6C90C",
						"ElapsedSeconds": "86D8D791416B5E84D0CC228EF7E805A3",
						"TriggeredSeconds": "3F9FD29A4FF568F1CA9636A236A2645C",
						"InputAction": "9F9B8B04483EE7F3225641A0EAC0FED9"
					}
				},
				{
					"uid": "C4830060419804548A5B669D018D8EE4",
					"node_class": "K2Node_Event",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "C4830060419804548A5B669D018D8EE4",
					"member_name": "Touch Jump Start",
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
						"OutputDelegate": "D54433FB40413DCA83820EBEF02A9C50",
						"then": "9EB5CC03484EF7B72FB2DF820D2698E6"
					}
				},
				{
					"uid": "C2409BFF453577CDD828E89462D92842",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "C2409BFF453577CDD828E89462D92842",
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
						"execute": "7245060142E0115315C5DDB19839B656",
						"Condition": "96672BFF45061A4DB2308490B8656B94",
						"True": "6A4F893D4AFC96851DC3D18E2F265A09",
						"False": "1413186E448BBE3CBD7574A5154E61B2"
					}
				},
				{
					"uid": "136BA5044494224ADEAACCA37F43BB47",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "136BA5044494224ADEAACCA37F43BB47",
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
						"execute": "3AD519C54D827326AD7AB0969A052009",
						"Condition": "8ACC31C6425C32A5D68E3597AEE706C3",
						"True": "5A2F46A343C4DEF438A4C090EAAA7D0F",
						"False": "AB7238D84EA63CDC506DBABF41E35B90"
					}
				},
				{
					"uid": "76785ABD4CA32BFFF968579959FCA7EC",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -2416,
					"pos_y": -464,
					"node_guid": "76785ABD4CA32BFFF968579959FCA7EC",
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
						"execute": "C6CD9F854AB7BF80D6877D83959B4031",
						"Condition": "D713AB1147D99BA80C55E1871196CE5F",
						"True": "0CCFEEE947A6D98BE1F74D9C17379027",
						"False": "E2F0B4E8430103310E48E789D44A52DE"
					}
				},
				{
					"uid": "5B17D2DD47DD5C4D86310F9C0471DE72",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 2304,
					"pos_y": -1888,
					"node_guid": "5B17D2DD47DD5C4D86310F9C0471DE72",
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
						"execute": "4FC5FE0C4ADAEBCBBAE0AF8D07DA4F10",
						"Condition": "43E1E7E246350B648BF982825C4F9EC0",
						"True": "68C129CB4E322D6263D308A746F29398",
						"False": "2F858DAA40AAF02F15E7BABA1D1D7EFF"
					}
				},
				{
					"uid": "6D2B9A9641640CF4A3226F8E34FDA892",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2304,
					"pos_y": -1664,
					"node_guid": "6D2B9A9641640CF4A3226F8E34FDA892",
					"member_name": "",
					"function_ref": "/Script/Engine.AnimInstance::PlaySlotAnimationAsDynamicMontage",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"Asset": "/Game/Characters/Mannequins/Anims/Unarmed/Jump/MM_Jump.MM_Jump",
						"SlotNodeName": "DefaultSlot",
						"BlendInTime": "0.250000",
						"BlendOutTime": "0.250000",
						"InPlayRate": "1.000000",
						"LoopCount": "1",
						"BlendOutTriggerTime": "-1.000000",
						"InTimeToStartMontageAt": "0.000000"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.AnimInstance"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "18F43A644AB6D050531E8BBB914D9754",
						"then": "D7BF147B41A7443618E78D8DB993EB57",
						"self": "7D7FEF294B6F5311F1057B9D6587C367",
						"Asset": "EF2E853E4838719CAAC65AB5550F0012",
						"SlotNodeName": "97314DCE4452BCC69DCF37880753107B",
						"BlendInTime": "037DE499425C5949ED241CAE8F80AF98",
						"BlendOutTime": "BF02B5C2487D3C3524ED58AA09E2D69D",
						"InPlayRate": "C76131F6417D125C8B22F1B0E30B5C92",
						"LoopCount": "B09B7EC144C586744D887CB1D4C07E9A",
						"BlendOutTriggerTime": "0FF327B449C30C6D538B6B9032DE45FE",
						"InTimeToStartMontageAt": "CC05FEDE4BB7CF257D868A9C78AA0225",
						"ReturnValue": "9DE2E52D4EA10F74B805E2A14F227CD7"
					}
				},
				{
					"uid": "2C63399749C54C2EA86A4C9247B04BFD",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2832,
					"pos_y": -1120,
					"node_guid": "2C63399749C54C2EA86A4C9247B04BFD",
					"member_name": "",
					"function_ref": "Jump",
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
						"execute": "CB0B132143CDC573B5FE8088BB10E600",
						"then": "14C9AFC641A7007E58F66D8AD85BA5B2",
						"self": "B5AD393545B65094274B34BA40C63BE1"
					}
				},
				{
					"uid": "06C24ADE466CF6C43D91B9965E878C23",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": -1920,
					"pos_y": -1136,
					"node_guid": "06C24ADE466CF6C43D91B9965E878C23",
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
						"execute": "A18EAA1C4BC4C5C0FDDDB091E110F87A",
						"then_0": "9B246F914AAB2FB17D40BCA46C80BFDD",
						"then_1": "D647F3EE4AE9097C7B4C2AA2928D891B"
					}
				},
				{
					"uid": "50FC64034F50B02D04D8A0BAE4815529",
					"node_class": "K2Node_CallFunction",
					"pos_x": 384,
					"pos_y": -1168,
					"node_guid": "50FC64034F50B02D04D8A0BAE4815529",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "INPUT Jump Started",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=0.400000,G=1.000000,B=0.400000,A=1.000000)",
						"Duration": "1.5",
						"Key": "None"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetSystemLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "6E643A054F8AF3A7C72146BFA0E2BC5D",
						"then": "2E6972504A197242D6110B994750040F",
						"self": "A6DC9D4F4A53A2066101DDAB0FA173FE",
						"WorldContextObject": "4A8184724AD0032708F1458C3BA862FE",
						"InString": "8455B5804FBC441B7706FE9091218590",
						"bPrintToScreen": "76C6FCA24223D23AABC48491F75C866E",
						"bPrintToLog": "D20D662440D11DBC1DEA79B37BB26C0E",
						"TextColor": "CB27E4B64E7808C9F78C92B70FB4B506",
						"Duration": "699C6A1540FC7163E0537EA1B161BA6A",
						"Key": "D2A9B21F4603B7A01B2C98A630AC45B7"
					}
				},
				{
					"uid": "58358D9040FDACA1FF6CFDA7E25B9A2E",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 2304,
					"pos_y": -1440,
					"node_guid": "58358D9040FDACA1FF6CFDA7E25B9A2E",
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
						"execute": "6C2EFCF5424F9F6E53ED9FAB0206EE66",
						"then_0": "45DEAB3D4679A88ABC4A34936C1312E9",
						"then_1": "C696523C46DA1C3738F70A81B1DD5164"
					}
				},
				{
					"uid": "ECA2166F4BDE9F4A1330219140CF11FC",
					"node_class": "K2Node_CallFunction",
					"pos_x": 768,
					"pos_y": -720,
					"node_guid": "ECA2166F4BDE9F4A1330219140CF11FC",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "INPUT Jump Completed",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=0.400000,G=1.000000,B=0.400000,A=1.000000)",
						"Duration": "1.5",
						"Key": "None"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetSystemLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "2779C39D472B62C48660DCAF748FD655",
						"then": "C9FE490649E523693B4DFD835DF037DD",
						"self": "57D881554385BBCFAED6358EA0A93BB8",
						"WorldContextObject": "57EB2D544DA7AAF072BEBDB5A6F6E947",
						"InString": "8669C65943CA0B15BD2B4DBA368E46A4",
						"bPrintToScreen": "CFD746974D59E8A12B2265922C08E786",
						"bPrintToLog": "23866ADA4AAB19822683438BD580A1FA",
						"TextColor": "86D7913B43E49A113A50C5A8B7EB8E53",
						"Duration": "658303DD4FE3D8675BC8E0BA4CAA12E1",
						"Key": "14402CB942047DF385748BBD618EB729"
					}
				},
				{
					"uid": "7F8F2FFB4938010CBD05C9B242E781FF",
					"node_class": "K2Node_Event",
					"pos_x": -1536,
					"pos_y": -1392,
					"node_guid": "7F8F2FFB4938010CBD05C9B242E781FF",
					"member_name": "Secondary Thumbstick",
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
						"OutputDelegate": "7B10B0DD486B1E7A90FEF29558F08E3C",
						"then": "61B060D544FC3EB1D297F9838A2BB3BE",
						"Axis": "DF39E48B4AA83D3C2273EBB06479BCE6",
						"Axis_X": "F20F256A4220355CEAC7B4B753A1A235",
						"Axis_Y": "057B420846CC8C7B8C0083AA01E87647"
					}
				},
				{
					"uid": "E7F7B7E84EB45397AF2D549E188FB096",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": 768,
					"pos_y": -496,
					"node_guid": "E7F7B7E84EB45397AF2D549E188FB096",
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
						"InputAction": "/Game/Input/Actions/IA_MouseLook.IA_MouseLook"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Triggered": "49192A814AD29F549841C889FE47D651",
						"Started": "14389B6E4CCBD61F29F0D490C4360568",
						"Ongoing": "CDA87F74490CE24D6A5E50840D73E3E7",
						"Canceled": "3E360FEC4DF752DE2B1D51833E873F31",
						"Completed": "F506CEB44009334056D8B7AE438CBEAC",
						"ActionValue": "EBA2A6FC4267576255EADCB97BDCCE2C",
						"ActionValue_X": "42BF4CE24262ECC52C17FBAFDCF06769",
						"ActionValue_Y": "1CEB71B74144E62359642FB30D9B9B65",
						"ElapsedSeconds": "802A7A964826C039C3F6E2B4EB50E81C",
						"TriggeredSeconds": "AC99867F43E2C7D0FA36938F538774FC",
						"InputAction": "CF207B384CE1865306058D870BEA5971"
					}
				},
				{
					"uid": "524625D649A3283A671D7DB1CE75D308",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -1536,
					"pos_y": -1136,
					"node_guid": "524625D649A3283A671D7DB1CE75D308",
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
						"InputAction": "/Game/Input/IA_FaceCamera.IA_FaceCamera"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Triggered": "04077B124D301E655C5B7D917EE595C3",
						"Started": "6955363441DBEB169426819D311CD253",
						"Ongoing": "9FC383C9408EE1B072FF0AAC6B89BF08",
						"Canceled": "90DA548F4A9DA57622F744828C495E15",
						"Completed": "3D5BAFF24C2075EB708A3AA5F6B2D467",
						"ActionValue": "26DC7DA2407EBFCFA1C491959BD14FA4",
						"ElapsedSeconds": "6B4AE025478B5A5E518BED80948593E9",
						"TriggeredSeconds": "57DA17CE44CF8F203D5A68A50CE6FA2D",
						"InputAction": "4DD3E3894940920E24BE8EB537F5CC60"
					}
				},
				{
					"uid": "FA4E89FA47DC5FEB24D520AA8D160966",
					"node_class": "K2Node_Event",
					"pos_x": 768,
					"pos_y": -272,
					"node_guid": "FA4E89FA47DC5FEB24D520AA8D160966",
					"member_name": "Primary Thumbstick",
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
						"OutputDelegate": "0C3C85D04B79E4F8EFDB6A8A8AAC14A2",
						"then": "13926B21447E7D7BF90EE4B3DD58023D",
						"Axis": "26CD081448974AA7B3430FB14B50F23A",
						"Axis_X": "A7B8515749582DFDD09AFD9F3FFEAEAD",
						"Axis_Y": "6EEECA94431EAB3CCFD8E0A0193E28EF"
					}
				},
				{
					"uid": "303D3AA346225814C826768DBC755314",
					"node_class": "K2Node_Event",
					"pos_x": -2464,
					"pos_y": -1376,
					"node_guid": "303D3AA346225814C826768DBC755314",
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
						"OutputDelegate": "5B01EA94429265EC1ED2F285C0C8E484",
						"then": "ADB8EED94F9B045C9E65C18D34D3F8BE",
						"DeltaSeconds": "C5577BE3421FC871AB9E81AD34F3CA13"
					}
				},
				{
					"uid": "1F7E2F954012AE69FD97FB8FDAB5BFC3",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 1152,
					"pos_y": -1392,
					"node_guid": "1F7E2F954012AE69FD97FB8FDAB5BFC3",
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
						"execute": "4C9C7C7A42CF8AC596979D833F3379D7",
						"then_0": "D0D3D43D48ADDB8775BDA581E475EAB5",
						"then_1": "7B1EC37244B38CED0CB73C8D615CB665",
						"then_2": "E7CF3C044D09690502218CB3CB4E5336"
					}
				},
				{
					"uid": "52A947BF44C136F96B64D9A80DAB105E",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -2464,
					"pos_y": -1120,
					"node_guid": "52A947BF44C136F96B64D9A80DAB105E",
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
						"execute": "6B101A72437CC886A67AE9AFDDF351AD",
						"Condition": "C64CC31440745DFB5393D48482BB630B",
						"True": "ADB8EED94F9B045C9E65C18D34D3F8BE",
						"False": "E4D05546487AC1FB6D0260BD5A292E8F"
					}
				},
				{
					"uid": "4A5A6709457E2D4FFBF9A6AD5C85E3C9",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1152,
					"pos_y": -1168,
					"node_guid": "4A5A6709457E2D4FFBF9A6AD5C85E3C9",
					"member_name": "",
					"function_ref": "Move",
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
						"execute": "ADA24AF443EFE4C7A00D7F95B8ADDD2B",
						"then": "7B8159F04F4817F758318D85B27F44A1",
						"self": "1396451548F32ACF877C0FB1D5D9995E",
						"X Axis": "CE9EBF5F4EA8D67618FF2F83346A8FA9",
						"Y Axis": "AD1323374863297A0F05F79B12005802"
					}
				},
				{
					"uid": "E1F9F1F0407AC623022665BAE646A7E0",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -2464,
					"pos_y": -880,
					"node_guid": "E1F9F1F0407AC623022665BAE646A7E0",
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
						"execute": "6B101A72437CC886A67AE9AFDDF351AD",
						"Condition": "3183EA8C49B54E393973ED8C90AD33BA",
						"True": "ADB8EED94F9B045C9E65C18D34D3F8BE",
						"False": "D71EBEB148C7343F1E34D1BFA1D0CDA0"
					}
				},
				{
					"uid": "A9FA3C2147843A19B0CBE1A08E6DD48A",
					"node_class": "K2Node_CallFunction",
					"pos_x": 384,
					"pos_y": -944,
					"node_guid": "A9FA3C2147843A19B0CBE1A08E6DD48A",
					"member_name": "",
					"function_ref": "Move",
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
						"execute": "DC69D9024F80635528EA67B744EAD589",
						"then": "437F272A4497A5E1E4C18DA668EB74EE",
						"self": "A496CE0B427AE8D68FD66888B1DA6136",
						"X Axis": "C83E87804582D5B6DD6BB8ACF9A14B74",
						"Y Axis": "75E78AB649E7C9914D17B0850C0D932A"
					}
				},
				{
					"uid": "453DEDA748988FF836CC89A390424010",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 384,
					"pos_y": -720,
					"node_guid": "453DEDA748988FF836CC89A390424010",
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
						"execute": "EBA11BEF4CDD242C33036BA3679F68A5",
						"Condition": "526D5B3C4AB4F22B5CDAF39C1DF231CF",
						"True": "1ED947A84A3C3C815FE595838301A194",
						"False": "604847CB426353337E0E3F98D2042712"
					}
				},
				{
					"uid": "3D877A6A4760173A5E9906A56B400A28",
					"node_class": "K2Node_CallFunction",
					"pos_x": 384,
					"pos_y": -496,
					"node_guid": "3D877A6A4760173A5E9906A56B400A28",
					"member_name": "",
					"function_ref": "Aim",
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
						"execute": "3D234F8E489CBC8945C3F5B3141F14C0",
						"then": "136C217C4A64F65DADFFC187819AA639",
						"self": "408483BE41A011F5D40A08B7375DE18E",
						"X Axis": "6158BD8746C1B639EB2ABE8C6F9D3E97",
						"Y Axis": "7A6BB0A84FD62022875AC09E51B47128"
					}
				},
				{
					"uid": "C13C11024CF8D13409F9EAA9432E89A8",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 384,
					"pos_y": -272,
					"node_guid": "C13C11024CF8D13409F9EAA9432E89A8",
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
						"execute": "BAF2FD4E431EAC23A8C39FBACEAF850B",
						"Condition": "F0BF2F0D4790A98A126CA8BF8CA7A531",
						"True": "B03CD0254A53D6F2A6A1D884BC31310C",
						"False": "D1C570324E643B6770FE87B865F11ED1"
					}
				},
				{
					"uid": "EB0F777149407B50A5FA8788481CFA2D",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1920,
					"pos_y": -944,
					"node_guid": "EB0F777149407B50A5FA8788481CFA2D",
					"member_name": "",
					"function_ref": "Aim",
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
						"execute": "841110134791A979B774788453BC3B91",
						"then": "D12D22F34A754D557C9A51877BBD6A68",
						"self": "7661291F41DCCF23FFDAD98E370B15B9",
						"X Axis": "931B71694FDA899650AA9BA0341F64F9",
						"Y Axis": "95DBC95646CB86B5E6550CB0B9B15F43"
					}
				},
				{
					"uid": "6501FBA846395F48FD8C669A71329BBA",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 768,
					"pos_y": -1392,
					"node_guid": "6501FBA846395F48FD8C669A71329BBA",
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
						"execute": "E390EC8D42DB81B0ECA025B34714DBB8",
						"Condition": "90A9B8074D401033EBB28FA96B18730D",
						"True": "6523B55C42EFA39573E2F991303FA1D7",
						"False": "4BD2EA6F4528A261BBAAABB30465B7F9"
					}
				},
				{
					"uid": "B4454FEF4705261091FD0180CD18A57F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1152,
					"pos_y": -944,
					"node_guid": "B4454FEF4705261091FD0180CD18A57F",
					"member_name": "",
					"function_ref": "Aim",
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
						"execute": "FDF6AECC4339299F3D2F7692B6F5BA21",
						"then": "F61701E84290EA44AA147A9A929483C0",
						"self": "AB1ABE2E46EF2DD824E6DB9D60CF4830",
						"X Axis": "C04F7919400E541010B49CA6F13AA347",
						"Y Axis": "5E11EB2646FEE2AC382B32ADCFB9F3B6"
					}
				},
				{
					"uid": "78DBA508458CCEDD2E0EFC8F3191279F",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 1152,
					"pos_y": -720,
					"node_guid": "78DBA508458CCEDD2E0EFC8F3191279F",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Add_DoubleDouble",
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
						"A": "4057C3084B6AF994B6273488171C9FAC",
						"B": "F50665EE420C2604486253B5192A95DC",
						"ReturnValue": "3B8F12124AA28E15C7DA108CE94663E9"
					}
				},
				{
					"uid": "0D4CE3264B291E11247BE590560AF63B",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "0D4CE3264B291E11247BE590560AF63B",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Less_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "0.4"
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
						"A": "79349BA348E678B23F1319B97BBCEA22",
						"B": "0BA4FEC64C89DDEB00E995A85060F1AF",
						"ReturnValue": "885E47B84D1094DE61E1A7B218CB5BD1",
						"ErrorTolerance": "DA4D31E54A32AA2847D315907F2461F9"
					}
				},
				{
					"uid": "E38928AF41206A24A2C92598155127AB",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "E38928AF41206A24A2C92598155127AB",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Multiply_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "450"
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
						"A": "A45715744B28D7FE9CF1008AB53453DC",
						"B": "21766364470509FBB8E4B4AAA67DEAB1",
						"ReturnValue": "CC1BAE98425B382E154E98BA80C657E2"
					}
				},
				{
					"uid": "1D39023F439CEB050745B6BB83F0220B",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "1D39023F439CEB050745B6BB83F0220B",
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
						"execute": "ABFD66F84EAE82A606F605B966B8B17F",
						"Condition": "3A995EC6483D9B489761D7ACB3363A5D",
						"True": "F2E263E0441E1FD7DD7FCCADD936F574",
						"False": "008BFCB24EB8CA836E2454B04182F27B"
					}
				},
				{
					"uid": "B3519F664D40FA97DB951EB98039189A",
					"node_class": "K2Node_VariableSet",
					"pos_x": 1152,
					"pos_y": -496,
					"node_guid": "B3519F664D40FA97DB951EB98039189A",
					"member_name": "FaceCameraPulseElapsed",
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
						"VariableGuid": "5AF07714474C188F098CDDABC1A2F689",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "AD3EBDE54AB265B5BC094D9B40655EFF",
						"then": "306CA4AD400646DF7605FB95BDEBB435",
						"FaceCameraPulseElapsed": "5DCCBB3B4991A4564A1612B01EE7B267",
						"Output_Get": "1691A92D40CB123F064AE593DA4A870C",
						"self": "EBEF70844A4DBD486905C689100E02AE"
					}
				},
				{
					"uid": "18AD32C14660DD6342C8CD8339FBB03B",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 1152,
					"pos_y": -272,
					"node_guid": "18AD32C14660DD6342C8CD8339FBB03B",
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
						"execute": "A154D78F4CA25285AC34D39B3AA31615",
						"Condition": "361448D44D649CB2470B008E021694C6",
						"True": "2B4A567C449CCE3CD8562690803BEC11",
						"False": "52B937394A06C902E073E1BB1A62993B"
					}
				},
				{
					"uid": "79875A674E7EE64507E10AA7BE36100F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -1392,
					"node_guid": "79875A674E7EE64507E10AA7BE36100F",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "INPUT V Started: IA_FaceCamera",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=1.000000,G=0.900000,B=0.100000,A=1.000000)",
						"Duration": "5",
						"Key": "None"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetSystemLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "9AA047AB4FFB00621961C3B3DE42F847",
						"then": "A61C65A4499404FDF5974794A158229D",
						"self": "3104EB714DC2C24304369EAC6BC872F9",
						"WorldContextObject": "22D178BD49216BF070098EB51E90E1F4",
						"InString": "626F2F5443A7BAB664E50EAC7085DB8C",
						"bPrintToScreen": "1DE1290641A9301F0D2FDD845E41C3EA",
						"bPrintToLog": "4E29A93D441E5F61EB8DBC80D3230CFD",
						"TextColor": "F859F1314646C47A5498B28229763543",
						"Duration": "E7EE7FEF48E4698BAD84BE9F46001ACF",
						"Key": "138C2FCB4F695604A8F891B46BC82855"
					}
				},
				{
					"uid": "A80ECD994513B004C8B3A2886746AB39",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 1536,
					"pos_y": -1168,
					"node_guid": "A80ECD994513B004C8B3A2886746AB39",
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
						"execute": "49FD16E346BB69840B988CA63464DD99",
						"Condition": "C9534BF2402DF40D2FCD1A92A3157C3C",
						"True": "4C929B114C96785C094972A1F8838904",
						"False": "B5259EE941595A03315E5E93C6839B58"
					}
				},
				{
					"uid": "0C922A584EB133271D1A2FA302F02CA5",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -944,
					"node_guid": "0C922A584EB133271D1A2FA302F02CA5",
					"member_name": "",
					"function_ref": "/Script/Engine.MovementComponent::StopMovementImmediately",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.MovementComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "7DB7D7D64888488E34AC54B551D59E59",
						"then": "B5396840462483703C1E93B2376405DF",
						"self": "9F3B852E4DA3D1B26711FCBE1BF19B1C"
					}
				},
				{
					"uid": "F633DAE74B42406013BE2D94915C8EAF",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -272,
					"node_guid": "F633DAE74B42406013BE2D94915C8EAF",
					"member_name": "",
					"function_ref": "/Script/Engine.NavMovementComponent::IsFalling",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.NavMovementComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"self": "CF19E9624F457D7F780E4FB98FD61277",
						"ReturnValue": "10254D2A43A43A7B02C5F9A4258E7C97"
					}
				},
				{
					"uid": "3282B9284F56A86616644186AD816348",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1920,
					"pos_y": -1168,
					"node_guid": "3282B9284F56A86616644186AD816348",
					"member_name": "",
					"function_ref": "CanJump",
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
						"self": "D2684FB14CE81D998540FCA1A8317956",
						"ReturnValue": "02026EC642D9E7196BCFA9B1BDF391B0"
					}
				},
				{
					"uid": "D6729F434938D0D753B6559C5BB40A84",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -496,
					"node_guid": "D6729F434938D0D753B6559C5BB40A84",
					"member_name": "",
					"function_ref": "/Script/Engine.SkeletalMeshComponent::GetAnimInstance",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.SkeletalMeshComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"self": "268DC0D14F2DDAD530197CAAD251CB9F",
						"ReturnValue": "14F0308D4E0C24FFE3E081BFB700CF1E"
					}
				},
				{
					"uid": "F71731694D0B5D08FC40F0A7F77FBDC7",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1920,
					"pos_y": -1392,
					"node_guid": "F71731694D0B5D08FC40F0A7F77FBDC7",
					"member_name": "",
					"function_ref": "AddControllerYawInput",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"Val": "0.0"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "C9E2B6DF478FA02A25221887C492B015",
						"then": "CB7DBCC343FDAB87E574218D3DD23A67",
						"self": "C4A4DB7647B5FD1032DC7BA649D53125",
						"Val": "DCD728F44845C00C708809A492C52EF6"
					}
				},
				{
					"uid": "5BC4D99145B621693F24C5BBBE96B6C8",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1920,
					"pos_y": -720,
					"node_guid": "5BC4D99145B621693F24C5BBBE96B6C8",
					"member_name": "",
					"function_ref": "GetController",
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
						"self": "EC567CE24AE3B91BEE11DABC791D92DB",
						"ReturnValue": "72C30E9548175B948A9B69B18725CC86"
					}
				},
				{
					"uid": "9C7192144D6D92C50DBB53B4A86C5AB9",
					"node_class": "K2Node_CallFunction",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "9C7192144D6D92C50DBB53B4A86C5AB9",
					"member_name": "",
					"function_ref": "GetControlRotation",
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
						"self": "C1F2A3F549B8D96E302D29824EC4045C",
						"ReturnValue": "B6359BC04F42477B2EA22EBFC8306C98",
						"ReturnValue_Roll": "8382E5964B5F21A898A70499A7CE60E1",
						"ReturnValue_Pitch": "E19B681E47A19E664E656BB2A8AEE319",
						"ReturnValue_Yaw": "D71543EC46386B5C6B99DD9A91E75931"
					}
				},
				{
					"uid": "CF3249BB4BD0B684952080B470B1A59E",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "CF3249BB4BD0B684952080B470B1A59E",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Add_DoubleDouble",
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
						"A": "D9D0D93742ECBF81B43F86BBB52151A2",
						"B": "D5C2FD8849DE78011BD9A8AA8E434F58",
						"ReturnValue": "7D83A5EB449A54B157E971B1FB1221CC"
					}
				},
				{
					"uid": "600958D840D59FCEBA4394BC688E100E",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2304,
					"pos_y": -1216,
					"node_guid": "600958D840D59FCEBA4394BC688E100E",
					"member_name": "",
					"function_ref": "/Script/Engine.Controller::SetControlRotation",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"NewRotation": "0, 0, 0"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.Controller"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "4C6DC9394944577DD440EB820C6A074B",
						"then": "AF24BA4340582BE4302717A3EE137C63",
						"self": "E7F888C3489A1E5788BD60963FEE1292",
						"NewRotation": "09FAC98D418F58DB0D35E59BFABD7CB4",
						"NewRotation_Roll": "3D9E1A6A45EBB4C4DAB44C80A2477305",
						"NewRotation_Pitch": "C2A6CA6F4116DD8F31B05785DE58C6E1",
						"NewRotation_Yaw": "2FDB2657421241C8B73CFEA881E54C7D"
					}
				},
				{
					"uid": "F37349F240559D579F959EBBCABAD815",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2304,
					"pos_y": -992,
					"node_guid": "F37349F240559D579F959EBBCABAD815",
					"member_name": "FaceCameraPulseActive",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"FaceCameraPulseActive": "false"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "1D007F494558BEF8C5A9FB9E4455F687",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "8F6B57424B1B9DE9EB4EA9A8829915E0",
						"then": "0A33EA164F5407D2915B4085AA99C974",
						"FaceCameraPulseActive": "A9D339934A87F409C64985ACCF40173E",
						"Output_Get": "D2EF06A84646E8DBAD116BB03E361D83",
						"self": "7D7EA2104F3D15EB572F288BB72C42E2"
					}
				},
				{
					"uid": "A66707DD4B55E2D31B33B69A988B81AA",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2304,
					"pos_y": -768,
					"node_guid": "A66707DD4B55E2D31B33B69A988B81AA",
					"member_name": "FaceCameraPulseElapsed",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"FaceCameraPulseElapsed": "0.0"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "5AF07714474C188F098CDDABC1A2F689",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "86DB07774014BB307590F3B92F559AB9",
						"then": "123717C040457491E9F738ACF77A6F73",
						"FaceCameraPulseElapsed": "ACCC1FC74DEA973AD4710B82DD0A69DF",
						"Output_Get": "9D36F59D425CFCB4F16206967758906B",
						"self": "8A6B6A7443CDDA790633D3AC4D28DBC6"
					}
				},
				{
					"uid": "BCAC38584A06EDC348FB75808BE5334D",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2688,
					"pos_y": -1888,
					"node_guid": "BCAC38584A06EDC348FB75808BE5334D",
					"member_name": "FaceCameraPulseActive",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"FaceCameraPulseActive": "true"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "1D007F494558BEF8C5A9FB9E4455F687",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "945B060B4FE8663CF2BA0FA397A4A442",
						"then": "050725A142C5122AE18CC8A69DA206EE",
						"FaceCameraPulseActive": "1F99A0E443604200A74940886F5AEB0B",
						"Output_Get": "0CDEA42243FCAED23DD99AB5AE6E81BD",
						"self": "49BB98E5463E571E38458B8F3DDE1715"
					}
				},
				{
					"uid": "FDB9BB074BE16821649F449C9E7ACF2E",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -1664,
					"node_guid": "FDB9BB074BE16821649F449C9E7ACF2E",
					"member_name": "FaceCameraPulseActive",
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
						"VariableGuid": "1D007F494558BEF8C5A9FB9E4455F687",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"FaceCameraPulseActive": "3C914FB449346B8C2AB6CA8BA19BF576",
						"self": "0B09843A4EE9A72EDFE712B236235E7B"
					}
				},
				{
					"uid": "1C199F1B4FE672EA4A5FE98FC45E6DC3",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -1440,
					"node_guid": "1C199F1B4FE672EA4A5FE98FC45E6DC3",
					"member_name": "FaceCameraPulseElapsed",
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
						"VariableGuid": "5AF07714474C188F098CDDABC1A2F689",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"FaceCameraPulseElapsed": "7F6413984B94901101E14EB706A3000B",
						"self": "AEAB757B4CF19D8EC979648AF94BCE4C"
					}
				},
				{
					"uid": "E4CFF7AB42D064999856B0BEC0985224",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -1216,
					"node_guid": "E4CFF7AB42D064999856B0BEC0985224",
					"member_name": "CharacterMovement",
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
						"VariableType": "object/CharacterMovementComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"CharacterMovement": "7E179EDA401EB20E16B98797C27E3C4D",
						"self": "616BA53B48C64E9C621212AEA95ADBB4"
					}
				},
				{
					"uid": "1EBE673340F6BFDF555E1C9E5318C4BF",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -992,
					"node_guid": "1EBE673340F6BFDF555E1C9E5318C4BF",
					"member_name": "Mesh",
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
						"VariableType": "object/SkeletalMeshComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Mesh": "2519FF2E446E24E96AD6F19C6B81AE0F",
						"self": "D69C45CB42F913A1A6D2A9B3C2893E52"
					}
				},
				{
					"uid": "51B700BB4FF87D89D198E7820E8B2A77",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -3200,
					"pos_y": -1760,
					"node_guid": "51B700BB4FF87D89D198E7820E8B2A77",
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
						"InputAction": "/Game/Input/IA_Sprint.IA_Sprint"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Triggered": "35C550404D032A21613EC1ADB79797AA",
						"Started": "3C63303F4855BCA2D22AE1862916B767",
						"Ongoing": "366F7F794B3DD3EDD8299895D6FD5EA3",
						"Canceled": "14D0216B49912FBD9B9AAAAB832F2B82",
						"Completed": "A7372D434C3999DE45F875BEE26FDB22",
						"ActionValue": "D1283BA7481AD923EB1848A39D3208C6",
						"ElapsedSeconds": "57E400954F082DE900E615B298720867",
						"TriggeredSeconds": "5B3F576D4637918C6AFCDD9760D23AAA",
						"InputAction": "B7B38DDC48B3D002E3B99B9BCD187B9A"
					}
				},
				{
					"uid": "5C8E089541D08F7E8BCB5AB18BDF0B04",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -3200,
					"pos_y": -1536,
					"node_guid": "5C8E089541D08F7E8BCB5AB18BDF0B04",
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
						"InputAction": "/Game/Input/IA_Walk.IA_Walk"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Triggered": "014C61C344482D3440E7E89123603A1C",
						"Started": "807404A243BBF18815BD4E8A5312803A",
						"Ongoing": "9F37735B48EB1F262A5E5282C7E98F87",
						"Canceled": "072E5A4F48A4F6338EE717A240EE1DF5",
						"Completed": "A2631D8648E15A090DB56598A92F719B",
						"ActionValue": "4C7D87884990EEC019B9FCA8C3CC88B7",
						"ElapsedSeconds": "7C4C28FE40715B1AEC17BCA9BE5211A3",
						"TriggeredSeconds": "E2D177544C589BCF98D2F5997BBDADDD",
						"InputAction": "49BABF644194DAA35605B8B5C574A90D"
					}
				},
				{
					"uid": "ED0D379444F48624AD8114B322470ABD",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -3200,
					"pos_y": -1312,
					"node_guid": "ED0D379444F48624AD8114B322470ABD",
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
						"InputAction": "/Game/Input/IA_Dash.IA_Dash"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Triggered": "31824C7945024D52A060C893FE1BC078",
						"Started": "325C862448704C94E7F3B58A1ACFE7ED",
						"Ongoing": "BDDC31D64373A109685B00935FEC0123",
						"Canceled": "EB45BF41449789FDB5CA2DAEB4DA4162",
						"Completed": "B0BCD6C54FBE5E4E5B0E81869D631B81",
						"ActionValue": "3B35E9684B72D2159BA083AF57480EF5",
						"ElapsedSeconds": "3C98DE5A41C40A4685A923A08B8C1E13",
						"TriggeredSeconds": "E4AFF7F142606917FEA8A4B2BDD5A5AF",
						"InputAction": "8D8AAF054B8D89CF923FA7B0EF07660D"
					}
				},
				{
					"uid": "41B3AD424F3A7D3ED142E3A72544E89F",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 2688,
					"pos_y": -768,
					"node_guid": "41B3AD424F3A7D3ED142E3A72544E89F",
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
						"execute": "DEC9322F40C9E2FB468C9C9609B52B5A",
						"then_0": "3D31AAB24755F658CCC8AAAD2DA2A1A6",
						"then_1": "9707C9E7455E4041BACE4FA6186F570B"
					}
				},
				{
					"uid": "0E54B2894299B727DFE36FB8A787513B",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -1888,
					"node_guid": "0E54B2894299B727DFE36FB8A787513B",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "INPUT Sprint Triggered",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=1.000000,G=0.500000,B=0.200000,A=1.000000)",
						"Duration": "1.5",
						"Key": "None"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetSystemLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "D8FD3D8C456179FB0B644CBC79793AD7",
						"then": "3EFC1EB2458EEB2FE3E3ECADB4A05741",
						"self": "6576616F4F8956F8A4AE70A6C475520B",
						"WorldContextObject": "0945D46C4469E94266B39FADFD237F5D",
						"InString": "B676267E45250619A7C925B8A242159A",
						"bPrintToScreen": "0A1C3C7E4374BF8514A5C1B5E04D5C91",
						"bPrintToLog": "ED1C3D674CD9CE4778DE19B233C8875D",
						"TextColor": "5DB8EB44475F46D19B2B04B7C9E96C8E",
						"Duration": "C0C4D9CB40766DE745EE5CA0D6FF5B3D",
						"Key": "C00494AE4AA9ABC809B7D1ADC3264C58"
					}
				},
				{
					"uid": "529BEA8B493E8C7DD5E7B481CDC1D20B",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3072,
					"pos_y": -1888,
					"node_guid": "529BEA8B493E8C7DD5E7B481CDC1D20B",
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
						"execute": "321211D54B304C45BFCF228256795C06",
						"then_0": "87ED614C48BCB165F99C2BB93A3551BE",
						"then_1": "1BDA092B46B96BB307A972BFE33076C2"
					}
				},
				{
					"uid": "5991E5C9439717146F1E5A86EA99EA98",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -1664,
					"node_guid": "5991E5C9439717146F1E5A86EA99EA98",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "INPUT Sprint Completed",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=1.000000,G=0.500000,B=0.200000,A=1.000000)",
						"Duration": "1.5",
						"Key": "None"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetSystemLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "2D5895254AC5F7DD53B12E828DD9CC19",
						"then": "8CF733D947D9D153AF821898035E0497",
						"self": "37E02DAD429D4F65B5D3F7BB15FD0672",
						"WorldContextObject": "5CD2632247B19B0B9C222ABBAB06B3D2",
						"InString": "B41DB1FD4082EB88D066D7AE2F767EE4",
						"bPrintToScreen": "51A736A842A851F4872F6E9D3ECD5075",
						"bPrintToLog": "5B39E4774900885D520B7EA4FE2A5271",
						"TextColor": "B2B8AE6E4DFDF79220DD09ADFD1BA1AA",
						"Duration": "95D3C7334914F80B15349CB664AC1741",
						"Key": "937F089A40720724B8B8369D71BC90B8"
					}
				},
				{
					"uid": "B2857CFD45AAD2A662175C93797AD267",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3072,
					"pos_y": -1664,
					"node_guid": "B2857CFD45AAD2A662175C93797AD267",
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
						"execute": "4300393D4F8FC9BDCE355C9EE4E696AE",
						"then_0": "8A8352CD47889411AE41A9B11008EE32",
						"then_1": "C009326A48667F30887258BFD9BF68D9"
					}
				},
				{
					"uid": "EF34A8C64DFFDE3C429E13926383E176",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -1440,
					"node_guid": "EF34A8C64DFFDE3C429E13926383E176",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "INPUT Walk Triggered",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=0.600000,G=1.000000,B=0.400000,A=1.000000)",
						"Duration": "1.5",
						"Key": "None"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetSystemLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "A5406EF64230B23BD463F7B10625480C",
						"then": "C11B74574D8886C44AAC9A8A15540EF9",
						"self": "82529E16442B938A472EF8B15E8E2806",
						"WorldContextObject": "1F99AFC147978122720B20A9CB688B5A",
						"InString": "7620876241F22B214E688ABA93DD4F77",
						"bPrintToScreen": "11F139804CBCF505F6DB9199AF0084CB",
						"bPrintToLog": "92FD39E84CB4AAD88E88DF8D9C83247C",
						"TextColor": "8FB7F34340CE70530226BEA5BA7EDC45",
						"Duration": "2F772CE947AB5DA01A168C93517C0EF8",
						"Key": "A39A5DE74AFA83DF5F03DEA759ABA69F"
					}
				},
				{
					"uid": "6EA57B1A401BFF1565A4EC9543DEA94E",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3072,
					"pos_y": -1440,
					"node_guid": "6EA57B1A401BFF1565A4EC9543DEA94E",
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
						"execute": "F3C563A14593D44EFC34F4905416C2A1",
						"then_0": "493E647648D13ECE86514E9D375327E4",
						"then_1": "0F0F5515415709F24AE7F993B889C6CE"
					}
				},
				{
					"uid": "C49F46E844DB8F33335E3B9755FEC9D3",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -1216,
					"node_guid": "C49F46E844DB8F33335E3B9755FEC9D3",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "INPUT Walk Completed",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=0.600000,G=1.000000,B=0.400000,A=1.000000)",
						"Duration": "1.5",
						"Key": "None"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetSystemLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "84B9FC854C3300BFA78441904C2BCFBD",
						"then": "82585BA34146393FF9ED72991D70B65B",
						"self": "FECD15624A552BBC4FBAC6AD38A18FFB",
						"WorldContextObject": "54A13E174BC227D1795924B5FB9C6035",
						"InString": "5909585445DB6FB852DF45A0535C8B83",
						"bPrintToScreen": "840F998D46C72B37D3A922902D12B62E",
						"bPrintToLog": "76F8BAA2433ABAE6AD9558952DBC0062",
						"TextColor": "DB59250B4A111396B98A37B48FEE66FA",
						"Duration": "B35932E7449C90BD0206D49772001F79",
						"Key": "8C9172A94ADA60335898F18CE8D6E383"
					}
				},
				{
					"uid": "CD6EF32947C90633A9061DA3BADE1060",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3072,
					"pos_y": -1216,
					"node_guid": "CD6EF32947C90633A9061DA3BADE1060",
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
						"execute": "C8D6407D446AAE28DFAD5DA32AAC0554",
						"then_0": "489FDFE247ABE592CE348B95DC5E9FAA",
						"then_1": "50341EEC4161E22981D864BF8D34EE5C"
					}
				},
				{
					"uid": "C190A2314807D4A3991D3792E4093FB5",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -992,
					"node_guid": "C190A2314807D4A3991D3792E4093FB5",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "INPUT Dash Triggered",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=1.000000,G=0.250000,B=0.250000,A=1.000000)",
						"Duration": "1.5",
						"Key": "None"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetSystemLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "4E5469ED4090299C4B60349203B9FFF6",
						"then": "4C62FA7D40061A3927E4B691F31B13DE",
						"self": "6E769DB445AFEDF6D2D838832A5247A1",
						"WorldContextObject": "0C3CA8F64128F18092402BAC1CE6F125",
						"InString": "02BEF51C4E5C3F882E3972A17FFF4142",
						"bPrintToScreen": "4CA06846490110167A7B0AB9037FF871",
						"bPrintToLog": "609857794FF2A12EB781A0B1EE09D97D",
						"TextColor": "B4FB1F054026E70C9E18078B2C43315A",
						"Duration": "ED0F07AD49217467E1F274B3CF6DE3F6",
						"Key": "27DB84984857E683E0E58C9705538011"
					}
				},
				{
					"uid": "85CECB8A4CAC362DA5DA00B1AF463455",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3072,
					"pos_y": -992,
					"node_guid": "85CECB8A4CAC362DA5DA00B1AF463455",
					"member_name": "SprintHeld",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"SprintHeld": "true"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "9F31F78A4A40BD507E7C7CA5006C7200",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "60D56F4642B8EE2E7449FFA1A02DED8E",
						"then": "660CA0A847B986934FFB368652BB7416",
						"SprintHeld": "1CF6CEE44806AF4390DC1BAF22236D1C",
						"Output_Get": "0C64C0AE439FF0682085898FF0684E80",
						"self": "24BA28F24BE95D50FA9813A64FFD6308"
					}
				},
				{
					"uid": "F96D6A504046C29CEB27DFB57D5BCBE0",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3072,
					"pos_y": -768,
					"node_guid": "F96D6A504046C29CEB27DFB57D5BCBE0",
					"member_name": "SprintHeld",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"SprintHeld": "false"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "9F31F78A4A40BD507E7C7CA5006C7200",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "AE7A351D4A1A1905B3EB19BA333B8B38",
						"then": "CDB6394E4DB99AB26D56408AAA311176",
						"SprintHeld": "8C1ADAC8472D969AD85CFA8C47D19B29",
						"Output_Get": "74FDC8FD4F043F1F6ADD448E49FB7947",
						"self": "CF5C33F64A62EA5A80390E8A7D3FB4F7"
					}
				},
				{
					"uid": "A12DCAD44F1A5281FA933C88C47E2A17",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3456,
					"pos_y": -1888,
					"node_guid": "A12DCAD44F1A5281FA933C88C47E2A17",
					"member_name": "SprintHeld",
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
						"VariableGuid": "9F31F78A4A40BD507E7C7CA5006C7200",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"SprintHeld": "2D9CC0BD4EB8965F9E8034B4E12435A2",
						"self": "40C45F4A430D04B54D5AE38B167E88BC"
					}
				},
				{
					"uid": "98C262414122A92EBC7462851CAEBC08",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -1664,
					"node_guid": "98C262414122A92EBC7462851CAEBC08",
					"member_name": "WalkHeld",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"WalkHeld": "true"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "07A4229E4132B31F2DC5EEAA64D991EE",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "0FD20C834F67AB93607660BCF5BE8F22",
						"then": "10691C164121F883FF618A872D25FDD7",
						"WalkHeld": "73E976264C9472776B8EB5B45084CFA5",
						"Output_Get": "451D40684151E0E6282886A8B2818A54",
						"self": "234B911B46C0F36D316E8CB515ACA0A6"
					}
				},
				{
					"uid": "F3DF158E457105B19B9A448256518837",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -1440,
					"node_guid": "F3DF158E457105B19B9A448256518837",
					"member_name": "WalkHeld",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"WalkHeld": "false"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "07A4229E4132B31F2DC5EEAA64D991EE",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "C3CAC3904ACA28A9044BEE9F676B0550",
						"then": "10992EAA4C33D3342F5846B0A6659A63",
						"WalkHeld": "1329623746DB525351C4B7B7267B4741",
						"Output_Get": "CE5ED2A24E9F1BF4CB25AFBF9BA252EC",
						"self": "D972F55A4331A9C08F96DC8DABEC2F50"
					}
				},
				{
					"uid": "A2D01B0B4B4FC0035D7C6F93ADF8F95D",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3456,
					"pos_y": -1216,
					"node_guid": "A2D01B0B4B4FC0035D7C6F93ADF8F95D",
					"member_name": "WalkHeld",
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
						"VariableGuid": "07A4229E4132B31F2DC5EEAA64D991EE",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"WalkHeld": "609F82ED424ECA976DFD7F876B91EC28",
						"self": "E284EA55485C7063D60CF9A6394A8F42"
					}
				},
				{
					"uid": "3B3FAF0549B02C313E52E1A02B51DAC3",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -992,
					"node_guid": "3B3FAF0549B02C313E52E1A02B51DAC3",
					"member_name": "MoveForwardAxis",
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
						"VariableGuid": "3276CAA44F83D198FB619691B063EC97",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "CBA8B39D4974C0918170F585F463FB5D",
						"then": "8F6A95664106689335D927AB9EC2CF4A",
						"MoveForwardAxis": "C6C2B9354B495AD077D14A8BBE18AD4D",
						"Output_Get": "61207D32469F3A087B41B68EB1AFF5D1",
						"self": "BFEB1F54431592765896D68A926AFCA0"
					}
				},
				{
					"uid": "4EACD1AD456E55AFCE80E5BD311CA687",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -768,
					"node_guid": "4EACD1AD456E55AFCE80E5BD311CA687",
					"member_name": "MoveForwardAxis",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"MoveForwardAxis": "0.0"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "3276CAA44F83D198FB619691B063EC97",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "A53099E841B85FB2CDB85A9D7A353F08",
						"then": "803718E44323C0F3C0C7028910399EAF",
						"MoveForwardAxis": "859FF7BA472646DB46EE8EB231DC2372",
						"Output_Get": "C834656C4784835EDE07729186F25948",
						"self": "3B76780A4047723FEC76B88B4980FF02"
					}
				},
				{
					"uid": "BFEB71234900636751CA898500B2F99B",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3840,
					"pos_y": -1888,
					"node_guid": "BFEB71234900636751CA898500B2F99B",
					"member_name": "MoveForwardAxis",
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
						"VariableGuid": "3276CAA44F83D198FB619691B063EC97",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "B57AB8654A8144854C26DAB1034DCDF3",
						"then": "CE476C4E4CE7F464F1F893B64C9005B9",
						"MoveForwardAxis": "451B6B0A43BCFE328AA8F7909DBFBB69",
						"Output_Get": "FCB1A93F49074A3DF3035FBA297480E3",
						"self": "8E39B8B94DCDFF4268FE63A3666D8305"
					}
				},
				{
					"uid": "5C6D74F44B66522A52202C8ADA247A61",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3840,
					"pos_y": -1664,
					"node_guid": "5C6D74F44B66522A52202C8ADA247A61",
					"member_name": "MoveForwardAxis",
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
						"VariableGuid": "3276CAA44F83D198FB619691B063EC97",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"MoveForwardAxis": "FB12D28E4C2C6006A3B890A2EF35ED4B",
						"self": "4CF5A9FA49F7B5441850CFBFC76B358B"
					}
				},
				{
					"uid": "027F15194F46215B6FCDEA88E6EABD01",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3840,
					"pos_y": -1440,
					"node_guid": "027F15194F46215B6FCDEA88E6EABD01",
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
						"execute": "B2349057430D05E9DBE42D8194CF1637",
						"then_0": "235FD75049B38C95E7706B9273BB02E5",
						"then_1": "E90CFE404D96D21246CA98997619D4D4"
					}
				},
				{
					"uid": "7808A76F4471448FCDCCB298C00EE60B",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1456,
					"pos_y": -1600,
					"node_guid": "7808A76F4471448FCDCCB298C00EE60B",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "INPUT Move Triggered",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=0.350000,G=0.850000,B=1.000000,A=1.000000)",
						"Duration": "0.25",
						"Key": "None"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetSystemLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "64876ADD4FF873CF01CF159F2DEFFEE6",
						"then": "0BD9F591435A390E99305AABD5C710DC",
						"self": "9B22F2BE49B4B8A0865633A7C62E9E52",
						"WorldContextObject": "4052F2574597EDE9708A1B8AD21DE9DB",
						"InString": "FFB8C1F64ED02633FB437E8ED87D2914",
						"bPrintToScreen": "D588082043B9DF1069CD9588E103E9C0",
						"bPrintToLog": "B330CFF247A7F07317F235BD97F658A8",
						"TextColor": "51283E9C4E08D743CB8F08B0607E12F7",
						"Duration": "9103942F4808F3C6FA5536AFBD1C0C2E",
						"Key": "545D48C84D63BD76D4F06791A09E661E"
					}
				},
				{
					"uid": "02CEA5F944E4EE17B4906EAB91E7B98C",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3840,
					"pos_y": -1216,
					"node_guid": "02CEA5F944E4EE17B4906EAB91E7B98C",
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
						"execute": "6B7AE24D4B208E538DEADD91BCFE3232",
						"then_0": "7BE83A0F4EB6E5A9B5D27DA577942B0B",
						"then_1": "01C25C2B4E70B76010B86C85427AA6F6"
					}
				},
				{
					"uid": "E6FAC1D8458363BFDE38C5B1A2BBE11B",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1456,
					"pos_y": -1232,
					"node_guid": "E6FAC1D8458363BFDE38C5B1A2BBE11B",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "INPUT Move Completed",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=0.350000,G=0.850000,B=1.000000,A=1.000000)",
						"Duration": "0.75",
						"Key": "None"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetSystemLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "D0A5234E4C671EFEF89296BDB66F526E",
						"then": "26EC2740422C9E928C1C4FBE5C77A363",
						"self": "256BE7C646DA73D4A7D4C0B8F241CB9E",
						"WorldContextObject": "DC1F3FB64CB85F3B21A569AF5DEE043E",
						"InString": "579FABF04E8D014AA8E5E0BECDE183D6",
						"bPrintToScreen": "95E7960D4F50FA54D13911A54A32C845",
						"bPrintToLog": "99293486479397461C7E50B8B4EC0FF9",
						"TextColor": "6EF116C841D35ED244CDDBAC293A03BC",
						"Duration": "3B211A8C4761B0F69BE307A21E40467E",
						"Key": "FE10B9E246978CEB555981A40E7D2872"
					}
				},
				{
					"uid": "912B97044EF275F073A9208F43031BAB",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3840,
					"pos_y": -992,
					"node_guid": "912B97044EF275F073A9208F43031BAB",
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
						"execute": "76C3948C42549EA72A8DA69219878483",
						"then_0": "D9792F3F41BD8D1C7E4EE88D07C52B76",
						"then_1": "AE82A4914EEADD32D7299BBB870F490E"
					}
				},
				{
					"uid": "293C0DCC4461471A00BECCB2B3D11AEC",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2368,
					"pos_y": -1520,
					"node_guid": "293C0DCC4461471A00BECCB2B3D11AEC",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "INPUT Look Triggered",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=1.000000,G=0.650000,B=0.250000,A=1.000000)",
						"Duration": "0.25",
						"Key": "None"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetSystemLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "69DD2A074A5A0624E3CE52BBCE51FF34",
						"then": "8AEAD13F438092F44EAE93B0E0226F9A",
						"self": "475BE9D148DE3E27B1245B8DFD0397D5",
						"WorldContextObject": "D176DEB5492A256B9473C784A101A4CF",
						"InString": "09BCD9E442F0024E63943F81AC12C3F3",
						"bPrintToScreen": "BD26679947CB0758B95CF7965898F804",
						"bPrintToLog": "D7DAC58B4AF78B464D1CC2BEC5012C22",
						"TextColor": "85057E8045F4DDBD03CD1583A0CF8A52",
						"Duration": "777AD480420397ADF432D4A89335CCB8",
						"Key": "EB6207974C1F94155649CFAAB6DDEA8C"
					}
				},
				{
					"uid": "D7F6092E465B98DC94533C8F21158C0C",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3840,
					"pos_y": -768,
					"node_guid": "D7F6092E465B98DC94533C8F21158C0C",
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
						"execute": "11FBC62E4886BD59B6DA4A9257E9535E",
						"then_0": "08AC0CF54290589CE89484B443471810",
						"then_1": "ED1159C04AA6988CC0E59892A317ECEF"
					}
				},
				{
					"uid": "2BC1BC7947C18E85DDB36E814DA279C5",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2368,
					"pos_y": -1008,
					"node_guid": "2BC1BC7947C18E85DDB36E814DA279C5",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "INPUT MouseLook Triggered",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=1.000000,G=0.650000,B=0.250000,A=1.000000)",
						"Duration": "0.25",
						"Key": "None"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.KismetSystemLibrary"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "60AD428C4E17C4DDB676DC881784E17D",
						"then": "520B650B4A92D51F0696699B61F478E8",
						"self": "284890F842FE58EFF96F82AB53762304",
						"WorldContextObject": "4FD33E4D473ACF001AAAC9BF66AD9544",
						"InString": "CAB997D14EF647CF7E529792C1925F04",
						"bPrintToScreen": "819351A54929015671686C96B73348FD",
						"bPrintToLog": "50F8EDA84DCAAC8D469F7989A7C9FE61",
						"TextColor": "C4F4D6C94F1AD7C782CC51824370AD63",
						"Duration": "330808254FD97079A2486E98185B1C46",
						"Key": "81B7137A46A218102D4396AB00C514AE"
					}
				},
				{
					"uid": "A1192EC54044ED5180D649B91578AEAB",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 4224,
					"pos_y": -1888,
					"node_guid": "A1192EC54044ED5180D649B91578AEAB",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Greater_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "0.1"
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
						"A": "92ADB56A49C8DF37869F6299C1A82BA8",
						"B": "4408FF0542B6EDB665B72E8D3DBA622C",
						"ReturnValue": "33496AE144F5AC96AB2E31B7DB0D2F14",
						"ErrorTolerance": "2B9069BC4441D6CD5AA2A6976281073C"
					}
				},
				{
					"uid": "92867DB14118A10D967B09822A5D598E",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 4224,
					"pos_y": -1664,
					"node_guid": "92867DB14118A10D967B09822A5D598E",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Less_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "-0.1"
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
						"A": "81F25BE54912081018856FA475DF294B",
						"B": "AC21D0214614F45734C94DA12C77D14A",
						"ReturnValue": "22DE794E4BEF29CC9FCE2091E67EB782",
						"ErrorTolerance": "1EFDAD554FDE1E22BA7778B314210126"
					}
				},
				{
					"uid": "C03B6132426AC95634B1229C8B031D4F",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -1440,
					"node_guid": "C03B6132426AC95634B1229C8B031D4F",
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
						"execute": "29E7A7D142FF78265DE539A9658EF1B9",
						"Condition": "C900328A4A88576483DC27B2663DB416",
						"True": "103ED9004F8F2A90E53EF4A85D2C43E7",
						"False": "14E40042498737BEDB0C9CBCF40096E3"
					}
				},
				{
					"uid": "96A0E4244C5A3B04FD1F6BBE6903EB5A",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -1216,
					"node_guid": "96A0E4244C5A3B04FD1F6BBE6903EB5A",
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
						"execute": "933F1F5E4123BC3694C27EB95D4E7712",
						"Condition": "F5DA52AA41D3422E93F2EBB38E3081D8",
						"True": "3BA2EAFD45B5F4A53B373393D9E50439",
						"False": "19B37E424A2EAB6DB0ADEC93FEAA4873"
					}
				},
				{
					"uid": "6E852226405BFD95958708922DC0133A",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -992,
					"node_guid": "6E852226405BFD95958708922DC0133A",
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
						"execute": "590242074DCB402B58B7BC963A73A63D",
						"Condition": "343F25B64A2FD0631CBC37BD894A04D0",
						"True": "AD525CF74C3D83999BE5A7B9B32594F0",
						"False": "0625AE424D4285AD6FBEC39356F37859"
					}
				},
				{
					"uid": "42976754477DA0C822AD7C95C9B43FE0",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -768,
					"node_guid": "42976754477DA0C822AD7C95C9B43FE0",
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
						"execute": "21AE4F2940ABB873CC7779B12486DC64",
						"Condition": "28ACDF6249D5156B35C3E5AB683D9B2F",
						"True": "FD6E2621422736A4B5F5BCACDB409636",
						"False": "63CEF08348017AB5D38201B75C96466F"
					}
				},
				{
					"uid": "42B511EE4464CAC43AF387B4F508D10D",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4608,
					"pos_y": -1888,
					"node_guid": "42B511EE4464CAC43AF387B4F508D10D",
					"member_name": "MaxWalkSpeed",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"MaxWalkSpeed": "800"
					},
					"node_props":
					{
						"VariableScope": "External",
						"VariableOwnerClass": "/Script/Engine.CharacterMovementComponent",
						"VariableType": "real/float",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "6408180C4D89FD773001278FFC768024",
						"then": "7E50196747E7AF952C69E296B5C95C1A",
						"MaxWalkSpeed": "BCC00EA14A0871A8ABAAD98C26EB4A06",
						"Output_Get": "543D303A4559048FC78FDD86D201B005",
						"self": "929C4764403D6C46A5D236805A05242D"
					}
				},
				{
					"uid": "0EEB2CDA4E2E4ADD8098B99AFC770A89",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4608,
					"pos_y": -1664,
					"node_guid": "0EEB2CDA4E2E4ADD8098B99AFC770A89",
					"member_name": "MaxWalkSpeed",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"MaxWalkSpeed": "250"
					},
					"node_props":
					{
						"VariableScope": "External",
						"VariableOwnerClass": "/Script/Engine.CharacterMovementComponent",
						"VariableType": "real/float",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "540E46F547D083038B807EA6218B3B77",
						"then": "2AF652184EFC53BAF98ED98D8798B841",
						"MaxWalkSpeed": "9084A9964B6C5711BFF190B02749EABE",
						"Output_Get": "5874DB104AF046ABE8172391033C05D9",
						"self": "9B034ACA4DE1BA681077ADA3C126800A"
					}
				},
				{
					"uid": "0E3A26BC4D9EFE857651C0BE6E62030F",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4608,
					"pos_y": -1440,
					"node_guid": "0E3A26BC4D9EFE857651C0BE6E62030F",
					"member_name": "MaxWalkSpeed",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"MaxWalkSpeed": "500"
					},
					"node_props":
					{
						"VariableScope": "External",
						"VariableOwnerClass": "/Script/Engine.CharacterMovementComponent",
						"VariableType": "real/float",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "BF12F56543A26A5E9FA35DA1CE80B77E",
						"then": "E4F594BC48B5A70B4004CEAE51F98007",
						"MaxWalkSpeed": "8D3CFF66461438B87FC0DB956849D1F8",
						"Output_Get": "795CBAA840DE009B5113B7B7253C11F9",
						"self": "27EE399440A564B788B88F8736A54D6E"
					}
				},
				{
					"uid": "80D428924DC1043DC6E105A9F82AF175",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4608,
					"pos_y": -1216,
					"node_guid": "80D428924DC1043DC6E105A9F82AF175",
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
						"execute": "FD4835B94E07D814FDC40A8D25A05090",
						"Condition": "7036C21A4B77B07ECC909989FB858BC0",
						"True": "A556BF164EA6F3FC32EC549764F77EB3",
						"False": "F6668F5641242A78499C0C9ECB7D23D0"
					}
				},
				{
					"uid": "60EBF36342DBE38180ED00B8EC01398D",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4608,
					"pos_y": -992,
					"node_guid": "60EBF36342DBE38180ED00B8EC01398D",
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
						"execute": "B929D2684495607529239299BAD904C7",
						"Condition": "834DAD8E41C210C078434180F993DF2B",
						"True": "0E264445448A1655C0F8D0B2A74E4CAC",
						"False": "76AA879C401195CEEC00B69C117DB77D"
					}
				},
				{
					"uid": "E7500ECA4E57A5232E1BF7A234FE0F03",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4608,
					"pos_y": -768,
					"node_guid": "E7500ECA4E57A5232E1BF7A234FE0F03",
					"member_name": "",
					"function_ref": "GetActorForwardVector",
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
						"self": "F32693464F80E9D4D3FE019E17288C77",
						"ReturnValue": "F475F97E4722D05A5CFFD8AB7B6AAF96"
					}
				},
				{
					"uid": "F9FE4CBF4DA57356F87833B747AB7E30",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4992,
					"pos_y": -1888,
					"node_guid": "F9FE4CBF4DA57356F87833B747AB7E30",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Multiply_VectorFloat",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"B": "650"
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
						"self": "4883F0BF407E88A509C0E986460450FC",
						"A": "F9FAF3DD449AC622208A8C8CFB1876F9",
						"B": "F71A1D4E497930752E3B3288C45BDB66",
						"ReturnValue": "F929D62942B36636EEC30CB65E1F44D0"
					}
				},
				{
					"uid": "FD7BECEF4E1CBB4032780A9357424AB3",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4992,
					"pos_y": -1664,
					"node_guid": "FD7BECEF4E1CBB4032780A9357424AB3",
					"member_name": "",
					"function_ref": "K2_GetActorLocation",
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
						"self": "602C16B34CE1FD2D2C6E0DB00F6D3A5D",
						"ReturnValue": "C56260424C58C0B19747BFBF398B3F02"
					}
				},
				{
					"uid": "80F12ABC4C88150C58B5DAB337EA9123",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 4992,
					"pos_y": -1440,
					"node_guid": "80F12ABC4C88150C58B5DAB337EA9123",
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
						"A": "159298A34EDE0BB198E40FA0DA971F49",
						"B": "916DA1134A6862594938FF8D23B35B30",
						"ReturnValue": "2DA6E8E2462C1B23D1C5788E83526DCD"
					}
				},
				{
					"uid": "EA0B554A43151F0F7289B792D9478E3F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4992,
					"pos_y": -1216,
					"node_guid": "EA0B554A43151F0F7289B792D9478E3F",
					"member_name": "",
					"function_ref": "K2_SetActorLocation",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"bSweep": "false",
						"bTeleport": "true"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "ABB522C244774029EF28BB958C96C3C1",
						"then": "BAD5E890406407B30AF4A0AA346D7F3D",
						"self": "432C8F9142DB52D4C094178DA603F82D",
						"NewLocation": "93763F614CD799CD1D5326AB3CFB95FA",
						"bSweep": "BE0A33E54786CE53AA6C3FA167FDEAEC",
						"SweepHitResult": "D3D5F2FF4D293753435AD786EB8065E7",
						"bTeleport": "CE5A50A34DB139C5EF52739AD848E533",
						"ReturnValue": "372FB3BA4D79BB33977F95B9D48F9DFD"
					}
				},
				{
					"uid": "962D439140465D0B6FA6D18EB86F868B",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4992,
					"pos_y": -992,
					"node_guid": "962D439140465D0B6FA6D18EB86F868B",
					"member_name": "DashBlurElapsed",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"DashBlurElapsed": "0.0"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "C25758C84C04B62520E29E93C6722119",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "50FEEF1F47DB5C0D7F4C52B31433ED3C",
						"then": "2E5CC6554467F7DCAB622F9CD3CD70D9",
						"DashBlurElapsed": "8D9672A148661BE37EFB6AA558E39FD0",
						"Output_Get": "4F0E22F54D22216B7C1C5FBEF7E407C3",
						"self": "6CEE68CD4B4B79359C0AEAAF4F943381"
					}
				},
				{
					"uid": "68DEB88043CF780CBB7A10AEFF380780",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4992,
					"pos_y": -768,
					"node_guid": "68DEB88043CF780CBB7A10AEFF380780",
					"member_name": "DashBlurActive",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"DashBlurActive": "true"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "94B0438540B17F17EBE0CFBAA7C7E382",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "3CE8985E4BC1A0F6462E55936259EEED",
						"then": "F47741424B877C24671DDE97FB382B92",
						"DashBlurActive": "6A59FBC940B19F8461574883004FE7F3",
						"Output_Get": "ED045EB14BAE6B90864711A389D3FF23",
						"self": "41A5805444FB039C08FF8EBB56319D8E"
					}
				},
				{
					"uid": "7FD6DDBB4E926A29023974A7B10DB70B",
					"node_class": "K2Node_VariableSet",
					"pos_x": 5376,
					"pos_y": -1888,
					"node_guid": "7FD6DDBB4E926A29023974A7B10DB70B",
					"member_name": "PostProcessBlendWeight",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"PostProcessBlendWeight": "1"
					},
					"node_props":
					{
						"VariableScope": "External",
						"VariableOwnerClass": "/Script/Engine.CameraComponent",
						"VariableType": "real/float",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "E01CF8F24BD19B09AB3FE8AD3AE28208",
						"then": "88738D4442D38095BC943AB430B56D0B",
						"PostProcessBlendWeight": "50B1743E4B6E442776F57D972FDD06FB",
						"Output_Get": "F9C2A56941A385239D9A65870A6DC56C",
						"self": "F7A122D94D553A8946855A838EC5479B"
					}
				},
				{
					"uid": "C6D444E943F4A9F9CBB7C2BD60118A5E",
					"node_class": "K2Node_VariableGet",
					"pos_x": 5376,
					"pos_y": -1664,
					"node_guid": "C6D444E943F4A9F9CBB7C2BD60118A5E",
					"member_name": "DashBlurActive",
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
						"VariableGuid": "94B0438540B17F17EBE0CFBAA7C7E382",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"DashBlurActive": "A3475487446F0C40B6D1EF806DE0ED08",
						"self": "09639A6541BC62B3EA22938001B66A2C"
					}
				},
				{
					"uid": "E68CFD7D424EE24460AB23B2AC90F89B",
					"node_class": "K2Node_VariableGet",
					"pos_x": 5376,
					"pos_y": -1440,
					"node_guid": "E68CFD7D424EE24460AB23B2AC90F89B",
					"member_name": "DashBlurElapsed",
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
						"VariableGuid": "C25758C84C04B62520E29E93C6722119",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"DashBlurElapsed": "1C6886F14CA67EAFE817AF9030ACC44D",
						"self": "C27F7DBD444A9AD64FE64690B667081F"
					}
				},
				{
					"uid": "A9E525F04A163CFA691A299F211D5F2A",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 5376,
					"pos_y": -1216,
					"node_guid": "A9E525F04A163CFA691A299F211D5F2A",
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
						"execute": "4E09746441C603DD5EC90695003DF827",
						"Condition": "1C85404149EAD5CA7D9ED3926E86D73F",
						"True": "6EEA0CFF416E5A6F1306FD81B0DADCA3",
						"False": "D53B622E4A9FEDB04841C886F5976480"
					}
				},
				{
					"uid": "F12E3AA343B92C2B9E690C8264D394A5",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 5376,
					"pos_y": -992,
					"node_guid": "F12E3AA343B92C2B9E690C8264D394A5",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Add_DoubleDouble",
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
						"A": "D59A39674B77D6A0AB04FCB4A34321F6",
						"B": "9DF81D734DA13159BCBD0B847A1C5AB6",
						"ReturnValue": "CA093D6F44669A6A8C69DC89A1CF0819"
					}
				},
				{
					"uid": "E7F71E58415E57149DB30D847746AF16",
					"node_class": "K2Node_VariableSet",
					"pos_x": 5376,
					"pos_y": -768,
					"node_guid": "E7F71E58415E57149DB30D847746AF16",
					"member_name": "DashBlurElapsed",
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
						"VariableGuid": "C25758C84C04B62520E29E93C6722119",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "B004993842CC3A2CEF2594A22F6E8D52",
						"then": "58C2D880476E6BEA135577B229A79C95",
						"DashBlurElapsed": "32F11E8F459B8062C0065CB9DD9B2CEE",
						"Output_Get": "2C0337FC41A693E81EA629925279C960",
						"self": "A54372FF44D55B63988688B00AB7C420"
					}
				},
				{
					"uid": "8D5B80FE42079E64D52778A02A2BA294",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 5760,
					"pos_y": -1888,
					"node_guid": "8D5B80FE42079E64D52778A02A2BA294",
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
						"execute": "8D439AF54EB46734705E02AB6E8DE174",
						"Condition": "91195CFC435A3FFF37941D9AE2739BA9",
						"True": "FBFF76F242803C214C85608E9E87D919",
						"False": "4E9E21BC463BAF005153B08774E3C42F"
					}
				},
				{
					"uid": "ABCA7C3248F96BE3EDFFDC88C611E3F4",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 5760,
					"pos_y": -1664,
					"node_guid": "ABCA7C3248F96BE3EDFFDC88C611E3F4",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Greater_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "0.25"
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
						"A": "CDED130D45D72B287B5275B9C4E77A9F",
						"B": "53B92B474797D1A998038595E57A09A9",
						"ReturnValue": "5119887B4270CB4EEC43C5997C9E95E1",
						"ErrorTolerance": "EFBFBED44D6AA2F04FE0438068680B07"
					}
				},
				{
					"uid": "C92CCF1549FC8E51861D5B8EFB732539",
					"node_class": "K2Node_VariableSet",
					"pos_x": 5760,
					"pos_y": -1440,
					"node_guid": "C92CCF1549FC8E51861D5B8EFB732539",
					"member_name": "PostProcessBlendWeight",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"PostProcessBlendWeight": "0.0"
					},
					"node_props":
					{
						"VariableScope": "External",
						"VariableOwnerClass": "/Script/Engine.CameraComponent",
						"VariableType": "real/float",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "4334591542E87C53FCDBBE9FE486FD8F",
						"then": "CCB8DA744732F3588E5A74A26CBD228A",
						"PostProcessBlendWeight": "F9EE91554C45C15E7BB13FBFB1235E4C",
						"Output_Get": "6FFFD87B4FD09C3049AEDA969EEB563C",
						"self": "CD5F448F449C0BC1522007BC2107DF76"
					}
				},
				{
					"uid": "C889991E4F0FEC14BC50E98149660C40",
					"node_class": "K2Node_VariableSet",
					"pos_x": 5760,
					"pos_y": -1216,
					"node_guid": "C889991E4F0FEC14BC50E98149660C40",
					"member_name": "DashBlurActive",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"DashBlurActive": "false"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "94B0438540B17F17EBE0CFBAA7C7E382",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "33D2415D4D077538D7F751851FEA48DC",
						"then": "440FF77541401072162A75866992015A",
						"DashBlurActive": "96773BF8489E575720856F83A4B45E57",
						"Output_Get": "E545F6B841422764A17D4FA0CBA24D31",
						"self": "BC756FC54560CDD495ECC7B8455E8BB6"
					}
				},
				{
					"uid": "89E932D446752CF38DFD9E9039898DD1",
					"node_class": "K2Node_VariableGet",
					"pos_x": 5760,
					"pos_y": -992,
					"node_guid": "89E932D446752CF38DFD9E9039898DD1",
					"member_name": "FollowCamera",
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
						"VariableType": "object/CameraComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"FollowCamera": "CDCCBFF44192AD743AF5BDB4761DD7F4",
						"self": "16D253D84D254985CB1DA3AF37C945F8"
					}
				}
			],
			"connections": [
				{
					"src_node": "DAFB45F74C4D6664B76ABC94C385D62E",
					"src_pin": "Started",
					"dst_node": "06C24ADE466CF6C43D91B9965E878C23",
					"dst_pin": "execute"
				},
				{
					"src_node": "DAFB45F74C4D6664B76ABC94C385D62E",
					"src_pin": "Completed",
					"dst_node": "58358D9040FDACA1FF6CFDA7E25B9A2E",
					"dst_pin": "execute"
				},
				{
					"src_node": "6D391B7D41AF51761B804FA33DB736E2",
					"src_pin": "then",
					"dst_node": "CBF4E04D480B013514BBC591D48EDD04",
					"dst_pin": "execute"
				},
				{
					"src_node": "3E9A8A5F48E1EB5CAB30D19E0A8ADD6F",
					"src_pin": "Triggered",
					"dst_node": "027F15194F46215B6FCDEA88E6EABD01",
					"dst_pin": "execute"
				},
				{
					"src_node": "3E9A8A5F48E1EB5CAB30D19E0A8ADD6F",
					"src_pin": "Completed",
					"dst_node": "02CEA5F944E4EE17B4906EAB91E7B98C",
					"dst_pin": "execute"
				},
				{
					"src_node": "3E9A8A5F48E1EB5CAB30D19E0A8ADD6F",
					"src_pin": "ActionValue_X",
					"dst_node": "4A5A6709457E2D4FFBF9A6AD5C85E3C9",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "3E9A8A5F48E1EB5CAB30D19E0A8ADD6F",
					"src_pin": "ActionValue_Y",
					"dst_node": "4A5A6709457E2D4FFBF9A6AD5C85E3C9",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "3E9A8A5F48E1EB5CAB30D19E0A8ADD6F",
					"src_pin": "ActionValue_Y",
					"dst_node": "3B3FAF0549B02C313E52E1A02B51DAC3",
					"dst_pin": "MoveForwardAxis"
				},
				{
					"src_node": "6B79392443000AFF2B05C696A3B7ACAC",
					"src_pin": "Triggered",
					"dst_node": "912B97044EF275F073A9208F43031BAB",
					"dst_pin": "execute"
				},
				{
					"src_node": "6B79392443000AFF2B05C696A3B7ACAC",
					"src_pin": "ActionValue_X",
					"dst_node": "3D877A6A4760173A5E9906A56B400A28",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "6B79392443000AFF2B05C696A3B7ACAC",
					"src_pin": "ActionValue_Y",
					"dst_node": "3D877A6A4760173A5E9906A56B400A28",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "C4830060419804548A5B669D018D8EE4",
					"src_pin": "then",
					"dst_node": "136BA5044494224ADEAACCA37F43BB47",
					"dst_pin": "execute"
				},
				{
					"src_node": "C2409BFF453577CDD828E89462D92842",
					"src_pin": "else",
					"dst_node": "76785ABD4CA32BFFF968579959FCA7EC",
					"dst_pin": "execute"
				},
				{
					"src_node": "136BA5044494224ADEAACCA37F43BB47",
					"src_pin": "else",
					"dst_node": "76785ABD4CA32BFFF968579959FCA7EC",
					"dst_pin": "execute"
				},
				{
					"src_node": "76785ABD4CA32BFFF968579959FCA7EC",
					"src_pin": "then",
					"dst_node": "5B17D2DD47DD5C4D86310F9C0471DE72",
					"dst_pin": "execute"
				},
				{
					"src_node": "76785ABD4CA32BFFF968579959FCA7EC",
					"src_pin": "else",
					"dst_node": "2C63399749C54C2EA86A4C9247B04BFD",
					"dst_pin": "execute"
				},
				{
					"src_node": "5B17D2DD47DD5C4D86310F9C0471DE72",
					"src_pin": "then",
					"dst_node": "6D2B9A9641640CF4A3226F8E34FDA892",
					"dst_pin": "execute"
				},
				{
					"src_node": "5B17D2DD47DD5C4D86310F9C0471DE72",
					"src_pin": "else",
					"dst_node": "2C63399749C54C2EA86A4C9247B04BFD",
					"dst_pin": "execute"
				},
				{
					"src_node": "6D2B9A9641640CF4A3226F8E34FDA892",
					"src_pin": "then",
					"dst_node": "2C63399749C54C2EA86A4C9247B04BFD",
					"dst_pin": "execute"
				},
				{
					"src_node": "06C24ADE466CF6C43D91B9965E878C23",
					"src_pin": "then_0",
					"dst_node": "50FC64034F50B02D04D8A0BAE4815529",
					"dst_pin": "execute"
				},
				{
					"src_node": "06C24ADE466CF6C43D91B9965E878C23",
					"src_pin": "then_1",
					"dst_node": "C2409BFF453577CDD828E89462D92842",
					"dst_pin": "execute"
				},
				{
					"src_node": "58358D9040FDACA1FF6CFDA7E25B9A2E",
					"src_pin": "then_0",
					"dst_node": "ECA2166F4BDE9F4A1330219140CF11FC",
					"dst_pin": "execute"
				},
				{
					"src_node": "58358D9040FDACA1FF6CFDA7E25B9A2E",
					"src_pin": "then_1",
					"dst_node": "CBF4E04D480B013514BBC591D48EDD04",
					"dst_pin": "execute"
				},
				{
					"src_node": "7F8F2FFB4938010CBD05C9B242E781FF",
					"src_pin": "then",
					"dst_node": "C13C11024CF8D13409F9EAA9432E89A8",
					"dst_pin": "execute"
				},
				{
					"src_node": "7F8F2FFB4938010CBD05C9B242E781FF",
					"src_pin": "Axis_X",
					"dst_node": "EB0F777149407B50A5FA8788481CFA2D",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "7F8F2FFB4938010CBD05C9B242E781FF",
					"src_pin": "Axis_Y",
					"dst_node": "EB0F777149407B50A5FA8788481CFA2D",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "E7F7B7E84EB45397AF2D549E188FB096",
					"src_pin": "Triggered",
					"dst_node": "D7F6092E465B98DC94533C8F21158C0C",
					"dst_pin": "execute"
				},
				{
					"src_node": "E7F7B7E84EB45397AF2D549E188FB096",
					"src_pin": "ActionValue_X",
					"dst_node": "B4454FEF4705261091FD0180CD18A57F",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "E7F7B7E84EB45397AF2D549E188FB096",
					"src_pin": "ActionValue_Y",
					"dst_node": "B4454FEF4705261091FD0180CD18A57F",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "524625D649A3283A671D7DB1CE75D308",
					"src_pin": "Started",
					"dst_node": "79875A674E7EE64507E10AA7BE36100F",
					"dst_pin": "execute"
				},
				{
					"src_node": "FA4E89FA47DC5FEB24D520AA8D160966",
					"src_pin": "then",
					"dst_node": "BFEB71234900636751CA898500B2F99B",
					"dst_pin": "execute"
				},
				{
					"src_node": "FA4E89FA47DC5FEB24D520AA8D160966",
					"src_pin": "Axis_X",
					"dst_node": "A9FA3C2147843A19B0CBE1A08E6DD48A",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "FA4E89FA47DC5FEB24D520AA8D160966",
					"src_pin": "Axis_Y",
					"dst_node": "A9FA3C2147843A19B0CBE1A08E6DD48A",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "FA4E89FA47DC5FEB24D520AA8D160966",
					"src_pin": "Axis_Y",
					"dst_node": "BFEB71234900636751CA898500B2F99B",
					"dst_pin": "MoveForwardAxis"
				},
				{
					"src_node": "303D3AA346225814C826768DBC755314",
					"src_pin": "then",
					"dst_node": "1F7E2F954012AE69FD97FB8FDAB5BFC3",
					"dst_pin": "execute"
				},
				{
					"src_node": "303D3AA346225814C826768DBC755314",
					"src_pin": "DeltaSeconds",
					"dst_node": "78DBA508458CCEDD2E0EFC8F3191279F",
					"dst_pin": "B"
				},
				{
					"src_node": "303D3AA346225814C826768DBC755314",
					"src_pin": "DeltaSeconds",
					"dst_node": "E38928AF41206A24A2C92598155127AB",
					"dst_pin": "A"
				},
				{
					"src_node": "303D3AA346225814C826768DBC755314",
					"src_pin": "DeltaSeconds",
					"dst_node": "F12E3AA343B92C2B9E690C8264D394A5",
					"dst_pin": "B"
				},
				{
					"src_node": "1F7E2F954012AE69FD97FB8FDAB5BFC3",
					"src_pin": "then_0",
					"dst_node": "1D39023F439CEB050745B6BB83F0220B",
					"dst_pin": "execute"
				},
				{
					"src_node": "1F7E2F954012AE69FD97FB8FDAB5BFC3",
					"src_pin": "then_1",
					"dst_node": "A9E525F04A163CFA691A299F211D5F2A",
					"dst_pin": "execute"
				},
				{
					"src_node": "1F7E2F954012AE69FD97FB8FDAB5BFC3",
					"src_pin": "then_2",
					"dst_node": "C03B6132426AC95634B1229C8B031D4F",
					"dst_pin": "execute"
				},
				{
					"src_node": "52A947BF44C136F96B64D9A80DAB105E",
					"src_pin": "else",
					"dst_node": "4A5A6709457E2D4FFBF9A6AD5C85E3C9",
					"dst_pin": "execute"
				},
				{
					"src_node": "E1F9F1F0407AC623022665BAE646A7E0",
					"src_pin": "else",
					"dst_node": "A9FA3C2147843A19B0CBE1A08E6DD48A",
					"dst_pin": "execute"
				},
				{
					"src_node": "453DEDA748988FF836CC89A390424010",
					"src_pin": "else",
					"dst_node": "3D877A6A4760173A5E9906A56B400A28",
					"dst_pin": "execute"
				},
				{
					"src_node": "C13C11024CF8D13409F9EAA9432E89A8",
					"src_pin": "else",
					"dst_node": "EB0F777149407B50A5FA8788481CFA2D",
					"dst_pin": "execute"
				},
				{
					"src_node": "6501FBA846395F48FD8C669A71329BBA",
					"src_pin": "else",
					"dst_node": "B4454FEF4705261091FD0180CD18A57F",
					"dst_pin": "execute"
				},
				{
					"src_node": "78DBA508458CCEDD2E0EFC8F3191279F",
					"src_pin": "ReturnValue",
					"dst_node": "B3519F664D40FA97DB951EB98039189A",
					"dst_pin": "FaceCameraPulseElapsed"
				},
				{
					"src_node": "78DBA508458CCEDD2E0EFC8F3191279F",
					"src_pin": "ReturnValue",
					"dst_node": "0D4CE3264B291E11247BE590560AF63B",
					"dst_pin": "A"
				},
				{
					"src_node": "0D4CE3264B291E11247BE590560AF63B",
					"src_pin": "ReturnValue",
					"dst_node": "18AD32C14660DD6342C8CD8339FBB03B",
					"dst_pin": "Condition"
				},
				{
					"src_node": "E38928AF41206A24A2C92598155127AB",
					"src_pin": "ReturnValue",
					"dst_node": "CF3249BB4BD0B684952080B470B1A59E",
					"dst_pin": "B"
				},
				{
					"src_node": "1D39023F439CEB050745B6BB83F0220B",
					"src_pin": "then",
					"dst_node": "B3519F664D40FA97DB951EB98039189A",
					"dst_pin": "execute"
				},
				{
					"src_node": "B3519F664D40FA97DB951EB98039189A",
					"src_pin": "then",
					"dst_node": "18AD32C14660DD6342C8CD8339FBB03B",
					"dst_pin": "execute"
				},
				{
					"src_node": "18AD32C14660DD6342C8CD8339FBB03B",
					"src_pin": "then",
					"dst_node": "600958D840D59FCEBA4394BC688E100E",
					"dst_pin": "execute"
				},
				{
					"src_node": "18AD32C14660DD6342C8CD8339FBB03B",
					"src_pin": "else",
					"dst_node": "F37349F240559D579F959EBBCABAD815",
					"dst_pin": "execute"
				},
				{
					"src_node": "79875A674E7EE64507E10AA7BE36100F",
					"src_pin": "then",
					"dst_node": "A80ECD994513B004C8B3A2886746AB39",
					"dst_pin": "execute"
				},
				{
					"src_node": "A80ECD994513B004C8B3A2886746AB39",
					"src_pin": "else",
					"dst_node": "0C922A584EB133271D1A2FA302F02CA5",
					"dst_pin": "execute"
				},
				{
					"src_node": "0C922A584EB133271D1A2FA302F02CA5",
					"src_pin": "then",
					"dst_node": "A66707DD4B55E2D31B33B69A988B81AA",
					"dst_pin": "execute"
				},
				{
					"src_node": "F633DAE74B42406013BE2D94915C8EAF",
					"src_pin": "ReturnValue",
					"dst_node": "76785ABD4CA32BFFF968579959FCA7EC",
					"dst_pin": "Condition"
				},
				{
					"src_node": "3282B9284F56A86616644186AD816348",
					"src_pin": "ReturnValue",
					"dst_node": "5B17D2DD47DD5C4D86310F9C0471DE72",
					"dst_pin": "Condition"
				},
				{
					"src_node": "D6729F434938D0D753B6559C5BB40A84",
					"src_pin": "ReturnValue",
					"dst_node": "6D2B9A9641640CF4A3226F8E34FDA892",
					"dst_pin": "self"
				},
				{
					"src_node": "5BC4D99145B621693F24C5BBBE96B6C8",
					"src_pin": "ReturnValue",
					"dst_node": "600958D840D59FCEBA4394BC688E100E",
					"dst_pin": "self"
				},
				{
					"src_node": "9C7192144D6D92C50DBB53B4A86C5AB9",
					"src_pin": "ReturnValue_Roll",
					"dst_node": "600958D840D59FCEBA4394BC688E100E",
					"dst_pin": "NewRotation_Roll"
				},
				{
					"src_node": "9C7192144D6D92C50DBB53B4A86C5AB9",
					"src_pin": "ReturnValue_Pitch",
					"dst_node": "600958D840D59FCEBA4394BC688E100E",
					"dst_pin": "NewRotation_Pitch"
				},
				{
					"src_node": "9C7192144D6D92C50DBB53B4A86C5AB9",
					"src_pin": "ReturnValue_Yaw",
					"dst_node": "CF3249BB4BD0B684952080B470B1A59E",
					"dst_pin": "A"
				},
				{
					"src_node": "CF3249BB4BD0B684952080B470B1A59E",
					"src_pin": "ReturnValue",
					"dst_node": "600958D840D59FCEBA4394BC688E100E",
					"dst_pin": "NewRotation_Yaw"
				},
				{
					"src_node": "A66707DD4B55E2D31B33B69A988B81AA",
					"src_pin": "then",
					"dst_node": "BCAC38584A06EDC348FB75808BE5334D",
					"dst_pin": "execute"
				},
				{
					"src_node": "FDB9BB074BE16821649F449C9E7ACF2E",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "1D39023F439CEB050745B6BB83F0220B",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FDB9BB074BE16821649F449C9E7ACF2E",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "C2409BFF453577CDD828E89462D92842",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FDB9BB074BE16821649F449C9E7ACF2E",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "136BA5044494224ADEAACCA37F43BB47",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FDB9BB074BE16821649F449C9E7ACF2E",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "52A947BF44C136F96B64D9A80DAB105E",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FDB9BB074BE16821649F449C9E7ACF2E",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "E1F9F1F0407AC623022665BAE646A7E0",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FDB9BB074BE16821649F449C9E7ACF2E",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "453DEDA748988FF836CC89A390424010",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FDB9BB074BE16821649F449C9E7ACF2E",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "C13C11024CF8D13409F9EAA9432E89A8",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FDB9BB074BE16821649F449C9E7ACF2E",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "6501FBA846395F48FD8C669A71329BBA",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FDB9BB074BE16821649F449C9E7ACF2E",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "A80ECD994513B004C8B3A2886746AB39",
					"dst_pin": "Condition"
				},
				{
					"src_node": "1C199F1B4FE672EA4A5FE98FC45E6DC3",
					"src_pin": "FaceCameraPulseElapsed",
					"dst_node": "78DBA508458CCEDD2E0EFC8F3191279F",
					"dst_pin": "A"
				},
				{
					"src_node": "E4CFF7AB42D064999856B0BEC0985224",
					"src_pin": "CharacterMovement",
					"dst_node": "0C922A584EB133271D1A2FA302F02CA5",
					"dst_pin": "self"
				},
				{
					"src_node": "E4CFF7AB42D064999856B0BEC0985224",
					"src_pin": "CharacterMovement",
					"dst_node": "F633DAE74B42406013BE2D94915C8EAF",
					"dst_pin": "self"
				},
				{
					"src_node": "E4CFF7AB42D064999856B0BEC0985224",
					"src_pin": "CharacterMovement",
					"dst_node": "42B511EE4464CAC43AF387B4F508D10D",
					"dst_pin": "self"
				},
				{
					"src_node": "E4CFF7AB42D064999856B0BEC0985224",
					"src_pin": "CharacterMovement",
					"dst_node": "0EEB2CDA4E2E4ADD8098B99AFC770A89",
					"dst_pin": "self"
				},
				{
					"src_node": "E4CFF7AB42D064999856B0BEC0985224",
					"src_pin": "CharacterMovement",
					"dst_node": "0E3A26BC4D9EFE857651C0BE6E62030F",
					"dst_pin": "self"
				},
				{
					"src_node": "1EBE673340F6BFDF555E1C9E5318C4BF",
					"src_pin": "Mesh",
					"dst_node": "D6729F434938D0D753B6559C5BB40A84",
					"dst_pin": "self"
				},
				{
					"src_node": "51B700BB4FF87D89D198E7820E8B2A77",
					"src_pin": "Triggered",
					"dst_node": "41B3AD424F3A7D3ED142E3A72544E89F",
					"dst_pin": "execute"
				},
				{
					"src_node": "51B700BB4FF87D89D198E7820E8B2A77",
					"src_pin": "Completed",
					"dst_node": "529BEA8B493E8C7DD5E7B481CDC1D20B",
					"dst_pin": "execute"
				},
				{
					"src_node": "5C8E089541D08F7E8BCB5AB18BDF0B04",
					"src_pin": "Triggered",
					"dst_node": "B2857CFD45AAD2A662175C93797AD267",
					"dst_pin": "execute"
				},
				{
					"src_node": "5C8E089541D08F7E8BCB5AB18BDF0B04",
					"src_pin": "Completed",
					"dst_node": "6EA57B1A401BFF1565A4EC9543DEA94E",
					"dst_pin": "execute"
				},
				{
					"src_node": "ED0D379444F48624AD8114B322470ABD",
					"src_pin": "Triggered",
					"dst_node": "CD6EF32947C90633A9061DA3BADE1060",
					"dst_pin": "execute"
				},
				{
					"src_node": "41B3AD424F3A7D3ED142E3A72544E89F",
					"src_pin": "then_0",
					"dst_node": "0E54B2894299B727DFE36FB8A787513B",
					"dst_pin": "execute"
				},
				{
					"src_node": "41B3AD424F3A7D3ED142E3A72544E89F",
					"src_pin": "then_1",
					"dst_node": "85CECB8A4CAC362DA5DA00B1AF463455",
					"dst_pin": "execute"
				},
				{
					"src_node": "529BEA8B493E8C7DD5E7B481CDC1D20B",
					"src_pin": "then_0",
					"dst_node": "5991E5C9439717146F1E5A86EA99EA98",
					"dst_pin": "execute"
				},
				{
					"src_node": "529BEA8B493E8C7DD5E7B481CDC1D20B",
					"src_pin": "then_1",
					"dst_node": "F96D6A504046C29CEB27DFB57D5BCBE0",
					"dst_pin": "execute"
				},
				{
					"src_node": "B2857CFD45AAD2A662175C93797AD267",
					"src_pin": "then_0",
					"dst_node": "EF34A8C64DFFDE3C429E13926383E176",
					"dst_pin": "execute"
				},
				{
					"src_node": "B2857CFD45AAD2A662175C93797AD267",
					"src_pin": "then_1",
					"dst_node": "98C262414122A92EBC7462851CAEBC08",
					"dst_pin": "execute"
				},
				{
					"src_node": "6EA57B1A401BFF1565A4EC9543DEA94E",
					"src_pin": "then_0",
					"dst_node": "C49F46E844DB8F33335E3B9755FEC9D3",
					"dst_pin": "execute"
				},
				{
					"src_node": "6EA57B1A401BFF1565A4EC9543DEA94E",
					"src_pin": "then_1",
					"dst_node": "F3DF158E457105B19B9A448256518837",
					"dst_pin": "execute"
				},
				{
					"src_node": "CD6EF32947C90633A9061DA3BADE1060",
					"src_pin": "then_0",
					"dst_node": "C190A2314807D4A3991D3792E4093FB5",
					"dst_pin": "execute"
				},
				{
					"src_node": "CD6EF32947C90633A9061DA3BADE1060",
					"src_pin": "then_1",
					"dst_node": "60EBF36342DBE38180ED00B8EC01398D",
					"dst_pin": "execute"
				},
				{
					"src_node": "A12DCAD44F1A5281FA933C88C47E2A17",
					"src_pin": "SprintHeld",
					"dst_node": "C03B6132426AC95634B1229C8B031D4F",
					"dst_pin": "Condition"
				},
				{
					"src_node": "A2D01B0B4B4FC0035D7C6F93ADF8F95D",
					"src_pin": "WalkHeld",
					"dst_node": "6E852226405BFD95958708922DC0133A",
					"dst_pin": "Condition"
				},
				{
					"src_node": "3B3FAF0549B02C313E52E1A02B51DAC3",
					"src_pin": "then",
					"dst_node": "52A947BF44C136F96B64D9A80DAB105E",
					"dst_pin": "execute"
				},
				{
					"src_node": "BFEB71234900636751CA898500B2F99B",
					"src_pin": "then",
					"dst_node": "E1F9F1F0407AC623022665BAE646A7E0",
					"dst_pin": "execute"
				},
				{
					"src_node": "5C6D74F44B66522A52202C8ADA247A61",
					"src_pin": "MoveForwardAxis",
					"dst_node": "A1192EC54044ED5180D649B91578AEAB",
					"dst_pin": "A"
				},
				{
					"src_node": "5C6D74F44B66522A52202C8ADA247A61",
					"src_pin": "MoveForwardAxis",
					"dst_node": "92867DB14118A10D967B09822A5D598E",
					"dst_pin": "A"
				},
				{
					"src_node": "027F15194F46215B6FCDEA88E6EABD01",
					"src_pin": "then_0",
					"dst_node": "7808A76F4471448FCDCCB298C00EE60B",
					"dst_pin": "execute"
				},
				{
					"src_node": "027F15194F46215B6FCDEA88E6EABD01",
					"src_pin": "then_1",
					"dst_node": "3B3FAF0549B02C313E52E1A02B51DAC3",
					"dst_pin": "execute"
				},
				{
					"src_node": "02CEA5F944E4EE17B4906EAB91E7B98C",
					"src_pin": "then_0",
					"dst_node": "E6FAC1D8458363BFDE38C5B1A2BBE11B",
					"dst_pin": "execute"
				},
				{
					"src_node": "02CEA5F944E4EE17B4906EAB91E7B98C",
					"src_pin": "then_1",
					"dst_node": "4EACD1AD456E55AFCE80E5BD311CA687",
					"dst_pin": "execute"
				},
				{
					"src_node": "912B97044EF275F073A9208F43031BAB",
					"src_pin": "then_0",
					"dst_node": "293C0DCC4461471A00BECCB2B3D11AEC",
					"dst_pin": "execute"
				},
				{
					"src_node": "912B97044EF275F073A9208F43031BAB",
					"src_pin": "then_1",
					"dst_node": "453DEDA748988FF836CC89A390424010",
					"dst_pin": "execute"
				},
				{
					"src_node": "D7F6092E465B98DC94533C8F21158C0C",
					"src_pin": "then_0",
					"dst_node": "2BC1BC7947C18E85DDB36E814DA279C5",
					"dst_pin": "execute"
				},
				{
					"src_node": "D7F6092E465B98DC94533C8F21158C0C",
					"src_pin": "then_1",
					"dst_node": "6501FBA846395F48FD8C669A71329BBA",
					"dst_pin": "execute"
				},
				{
					"src_node": "A1192EC54044ED5180D649B91578AEAB",
					"src_pin": "ReturnValue",
					"dst_node": "96A0E4244C5A3B04FD1F6BBE6903EB5A",
					"dst_pin": "Condition"
				},
				{
					"src_node": "A1192EC54044ED5180D649B91578AEAB",
					"src_pin": "ReturnValue",
					"dst_node": "42976754477DA0C822AD7C95C9B43FE0",
					"dst_pin": "Condition"
				},
				{
					"src_node": "A1192EC54044ED5180D649B91578AEAB",
					"src_pin": "ReturnValue",
					"dst_node": "60EBF36342DBE38180ED00B8EC01398D",
					"dst_pin": "Condition"
				},
				{
					"src_node": "92867DB14118A10D967B09822A5D598E",
					"src_pin": "ReturnValue",
					"dst_node": "80D428924DC1043DC6E105A9F82AF175",
					"dst_pin": "Condition"
				},
				{
					"src_node": "C03B6132426AC95634B1229C8B031D4F",
					"src_pin": "then",
					"dst_node": "96A0E4244C5A3B04FD1F6BBE6903EB5A",
					"dst_pin": "execute"
				},
				{
					"src_node": "C03B6132426AC95634B1229C8B031D4F",
					"src_pin": "else",
					"dst_node": "6E852226405BFD95958708922DC0133A",
					"dst_pin": "execute"
				},
				{
					"src_node": "96A0E4244C5A3B04FD1F6BBE6903EB5A",
					"src_pin": "then",
					"dst_node": "42B511EE4464CAC43AF387B4F508D10D",
					"dst_pin": "execute"
				},
				{
					"src_node": "96A0E4244C5A3B04FD1F6BBE6903EB5A",
					"src_pin": "else",
					"dst_node": "6E852226405BFD95958708922DC0133A",
					"dst_pin": "execute"
				},
				{
					"src_node": "6E852226405BFD95958708922DC0133A",
					"src_pin": "then",
					"dst_node": "42976754477DA0C822AD7C95C9B43FE0",
					"dst_pin": "execute"
				},
				{
					"src_node": "6E852226405BFD95958708922DC0133A",
					"src_pin": "else",
					"dst_node": "0E3A26BC4D9EFE857651C0BE6E62030F",
					"dst_pin": "execute"
				},
				{
					"src_node": "42976754477DA0C822AD7C95C9B43FE0",
					"src_pin": "then",
					"dst_node": "0EEB2CDA4E2E4ADD8098B99AFC770A89",
					"dst_pin": "execute"
				},
				{
					"src_node": "42976754477DA0C822AD7C95C9B43FE0",
					"src_pin": "else",
					"dst_node": "80D428924DC1043DC6E105A9F82AF175",
					"dst_pin": "execute"
				},
				{
					"src_node": "80D428924DC1043DC6E105A9F82AF175",
					"src_pin": "then",
					"dst_node": "0EEB2CDA4E2E4ADD8098B99AFC770A89",
					"dst_pin": "execute"
				},
				{
					"src_node": "80D428924DC1043DC6E105A9F82AF175",
					"src_pin": "else",
					"dst_node": "0E3A26BC4D9EFE857651C0BE6E62030F",
					"dst_pin": "execute"
				},
				{
					"src_node": "60EBF36342DBE38180ED00B8EC01398D",
					"src_pin": "then",
					"dst_node": "EA0B554A43151F0F7289B792D9478E3F",
					"dst_pin": "execute"
				},
				{
					"src_node": "E7500ECA4E57A5232E1BF7A234FE0F03",
					"src_pin": "ReturnValue",
					"dst_node": "F9FE4CBF4DA57356F87833B747AB7E30",
					"dst_pin": "A"
				},
				{
					"src_node": "F9FE4CBF4DA57356F87833B747AB7E30",
					"src_pin": "ReturnValue",
					"dst_node": "80F12ABC4C88150C58B5DAB337EA9123",
					"dst_pin": "B"
				},
				{
					"src_node": "FD7BECEF4E1CBB4032780A9357424AB3",
					"src_pin": "ReturnValue",
					"dst_node": "80F12ABC4C88150C58B5DAB337EA9123",
					"dst_pin": "A"
				},
				{
					"src_node": "80F12ABC4C88150C58B5DAB337EA9123",
					"src_pin": "ReturnValue",
					"dst_node": "EA0B554A43151F0F7289B792D9478E3F",
					"dst_pin": "NewLocation"
				},
				{
					"src_node": "EA0B554A43151F0F7289B792D9478E3F",
					"src_pin": "then",
					"dst_node": "962D439140465D0B6FA6D18EB86F868B",
					"dst_pin": "execute"
				},
				{
					"src_node": "962D439140465D0B6FA6D18EB86F868B",
					"src_pin": "then",
					"dst_node": "68DEB88043CF780CBB7A10AEFF380780",
					"dst_pin": "execute"
				},
				{
					"src_node": "68DEB88043CF780CBB7A10AEFF380780",
					"src_pin": "then",
					"dst_node": "7FD6DDBB4E926A29023974A7B10DB70B",
					"dst_pin": "execute"
				},
				{
					"src_node": "C6D444E943F4A9F9CBB7C2BD60118A5E",
					"src_pin": "DashBlurActive",
					"dst_node": "A9E525F04A163CFA691A299F211D5F2A",
					"dst_pin": "Condition"
				},
				{
					"src_node": "E68CFD7D424EE24460AB23B2AC90F89B",
					"src_pin": "DashBlurElapsed",
					"dst_node": "F12E3AA343B92C2B9E690C8264D394A5",
					"dst_pin": "A"
				},
				{
					"src_node": "A9E525F04A163CFA691A299F211D5F2A",
					"src_pin": "then",
					"dst_node": "E7F71E58415E57149DB30D847746AF16",
					"dst_pin": "execute"
				},
				{
					"src_node": "F12E3AA343B92C2B9E690C8264D394A5",
					"src_pin": "ReturnValue",
					"dst_node": "E7F71E58415E57149DB30D847746AF16",
					"dst_pin": "DashBlurElapsed"
				},
				{
					"src_node": "F12E3AA343B92C2B9E690C8264D394A5",
					"src_pin": "ReturnValue",
					"dst_node": "ABCA7C3248F96BE3EDFFDC88C611E3F4",
					"dst_pin": "A"
				},
				{
					"src_node": "E7F71E58415E57149DB30D847746AF16",
					"src_pin": "then",
					"dst_node": "8D5B80FE42079E64D52778A02A2BA294",
					"dst_pin": "execute"
				},
				{
					"src_node": "8D5B80FE42079E64D52778A02A2BA294",
					"src_pin": "then",
					"dst_node": "C92CCF1549FC8E51861D5B8EFB732539",
					"dst_pin": "execute"
				},
				{
					"src_node": "ABCA7C3248F96BE3EDFFDC88C611E3F4",
					"src_pin": "ReturnValue",
					"dst_node": "8D5B80FE42079E64D52778A02A2BA294",
					"dst_pin": "Condition"
				},
				{
					"src_node": "C92CCF1549FC8E51861D5B8EFB732539",
					"src_pin": "then",
					"dst_node": "C889991E4F0FEC14BC50E98149660C40",
					"dst_pin": "execute"
				},
				{
					"src_node": "89E932D446752CF38DFD9E9039898DD1",
					"src_pin": "FollowCamera",
					"dst_node": "7FD6DDBB4E926A29023974A7B10DB70B",
					"dst_pin": "self"
				},
				{
					"src_node": "89E932D446752CF38DFD9E9039898DD1",
					"src_pin": "FollowCamera",
					"dst_node": "C92CCF1549FC8E51861D5B8EFB732539",
					"dst_pin": "self"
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
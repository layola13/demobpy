# -*- coding: utf-8 -*-
"""
UE Blueprint Export
path:    /Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter_clone2.BP_ThirdPersonCharacter_clone2
Parent:  /Script/Engine.Character
Type:    Normal
Schema:  1
"""
import json

# bp contains the full Blueprint structure in a single LLM-readable Python file.
bp = json.loads(r'''{
	"path": "/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter_clone2.BP_ThirdPersonCharacter_clone2",
	"parent": "/Script/Engine.Character",
	"bp_type": "Normal",
	"name": "BP_ThirdPersonCharacter_clone2",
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
					"uid": "7C1DB1B04AB593AA24CE51A991640DC4",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": -128,
					"pos_y": -208,
					"node_guid": "7C1DB1B04AB593AA24CE51A991640DC4",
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
					"uid": "E06F064E492691A1CD1EB2B26D93ACCD",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 384,
					"pos_y": -1920,
					"node_guid": "E06F064E492691A1CD1EB2B26D93ACCD",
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
					"uid": "C384CE564E925BD1075DACB1ECCD0025",
					"node_class": "K2Node_CallFunction",
					"pos_x": 592,
					"pos_y": -1936,
					"node_guid": "C384CE564E925BD1075DACB1ECCD0025",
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
					"uid": "F35DF2D54C0642B72031B69908A162EA",
					"node_class": "K2Node_CallFunction",
					"pos_x": 960,
					"pos_y": -1936,
					"node_guid": "F35DF2D54C0642B72031B69908A162EA",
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
					"src_node": "E06F064E492691A1CD1EB2B26D93ACCD",
					"src_pin": "then",
					"dst_node": "C384CE564E925BD1075DACB1ECCD0025",
					"dst_pin": "execute"
				},
				{
					"src_node": "E06F064E492691A1CD1EB2B26D93ACCD",
					"src_pin": "X Axis",
					"dst_node": "C384CE564E925BD1075DACB1ECCD0025",
					"dst_pin": "Val"
				},
				{
					"src_node": "E06F064E492691A1CD1EB2B26D93ACCD",
					"src_pin": "Y Axis",
					"dst_node": "F35DF2D54C0642B72031B69908A162EA",
					"dst_pin": "Val"
				},
				{
					"src_node": "C384CE564E925BD1075DACB1ECCD0025",
					"src_pin": "then",
					"dst_node": "F35DF2D54C0642B72031B69908A162EA",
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
					"uid": "A43848F9449A0B3661F9CDAC0D5C9C03",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 384,
					"pos_y": -1088,
					"node_guid": "A43848F9449A0B3661F9CDAC0D5C9C03",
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
					"uid": "5008C0F8441BCA7CC8F38A86CA115268",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1232,
					"pos_y": -1184,
					"node_guid": "5008C0F8441BCA7CC8F38A86CA115268",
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
					"uid": "2E2A60A84B894AC75650F2837854133F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2160,
					"pos_y": -1184,
					"node_guid": "2E2A60A84B894AC75650F2837854133F",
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
					"uid": "F7D3E7D24EDC88DC847A98BE0348014B",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1472,
					"pos_y": -1111,
					"node_guid": "F7D3E7D24EDC88DC847A98BE0348014B",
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
					"uid": "84566F004567EF6F883E829B9F3432A1",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1776,
					"pos_y": -1102,
					"node_guid": "84566F004567EF6F883E829B9F3432A1",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::GetForwardVector",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"InRot": "0, 0, 0",
						"InRot_Roll": "0",
						"InRot_Pitch": "0"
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
					"uid": "7DA6999744127B29973C53B1C188FF19",
					"node_class": "K2Node_CallFunction",
					"pos_x": 864,
					"pos_y": -1101,
					"node_guid": "7DA6999744127B29973C53B1C188FF19",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::GetRightVector",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"InRot": "0, 0, 0",
						"InRot_Pitch": "0"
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
					"uid": "E4E7F221475ECB036C5A65B68A7F4D55",
					"node_class": "K2Node_CallFunction",
					"pos_x": 560,
					"pos_y": -1116,
					"node_guid": "E4E7F221475ECB036C5A65B68A7F4D55",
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
					"src_node": "A43848F9449A0B3661F9CDAC0D5C9C03",
					"src_pin": "then",
					"dst_node": "5008C0F8441BCA7CC8F38A86CA115268",
					"dst_pin": "execute"
				},
				{
					"src_node": "A43848F9449A0B3661F9CDAC0D5C9C03",
					"src_pin": "X Axis",
					"dst_node": "5008C0F8441BCA7CC8F38A86CA115268",
					"dst_pin": "ScaleValue"
				},
				{
					"src_node": "A43848F9449A0B3661F9CDAC0D5C9C03",
					"src_pin": "Y Axis",
					"dst_node": "2E2A60A84B894AC75650F2837854133F",
					"dst_pin": "ScaleValue"
				},
				{
					"src_node": "5008C0F8441BCA7CC8F38A86CA115268",
					"src_pin": "then",
					"dst_node": "2E2A60A84B894AC75650F2837854133F",
					"dst_pin": "execute"
				},
				{
					"src_node": "F7D3E7D24EDC88DC847A98BE0348014B",
					"src_pin": "ReturnValue_Yaw",
					"dst_node": "84566F004567EF6F883E829B9F3432A1",
					"dst_pin": "InRot_Yaw"
				},
				{
					"src_node": "84566F004567EF6F883E829B9F3432A1",
					"src_pin": "ReturnValue",
					"dst_node": "2E2A60A84B894AC75650F2837854133F",
					"dst_pin": "WorldDirection"
				},
				{
					"src_node": "7DA6999744127B29973C53B1C188FF19",
					"src_pin": "ReturnValue",
					"dst_node": "5008C0F8441BCA7CC8F38A86CA115268",
					"dst_pin": "WorldDirection"
				},
				{
					"src_node": "E4E7F221475ECB036C5A65B68A7F4D55",
					"src_pin": "ReturnValue_Roll",
					"dst_node": "7DA6999744127B29973C53B1C188FF19",
					"dst_pin": "InRot_Roll"
				},
				{
					"src_node": "E4E7F221475ECB036C5A65B68A7F4D55",
					"src_pin": "ReturnValue_Yaw",
					"dst_node": "7DA6999744127B29973C53B1C188FF19",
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
					"uid": "672F607A4180CE3E674E50851C9BD4FD",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -2800,
					"pos_y": -480,
					"node_guid": "672F607A4180CE3E674E50851C9BD4FD",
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
						"Triggered": "B7B60B5344C1C5CB577F04A742BFC34B",
						"Started": "D4E8BBEC4746978195FED48D92995A0D",
						"Ongoing": "1800672A42437F6F1BE085A08AC477AA",
						"Canceled": "A3525B5E44F4E7B9B846F59A52D211B4",
						"Completed": "A17C3B7C45933F157052C6BD50137CE4",
						"ActionValue": "4BD1B0604C046A3DC12237B4A2E8B37E",
						"ElapsedSeconds": "4B97622B472730B8F71B018F66DB6813",
						"TriggeredSeconds": "BDE8BB5E45F8AE5590D4E28E34B8B0DE",
						"InputAction": "B22E38C948588179BE4C28950DC9DD47"
					}
				},
				{
					"uid": "2A8CCA0540B2CA193C65B1A21B73D4DB",
					"node_class": "K2Node_Event",
					"pos_x": -2784,
					"pos_y": -160,
					"node_guid": "2A8CCA0540B2CA193C65B1A21B73D4DB",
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
						"OutputDelegate": "FB48555743B375F8DE994BBC9545BEAA",
						"then": "2D0FE5C74ECDD996819D18BF0D1D3A09"
					}
				},
				{
					"uid": "0FE0C8024BAC3003DCCAFFAC89E96257",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2416,
					"pos_y": -320,
					"node_guid": "0FE0C8024BAC3003DCCAFFAC89E96257",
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
						"execute": "E9F3CB0D43857DB7EDDC4388A5EE9F88",
						"then": "8542723347B2F1910A0CAA809389914C",
						"self": "28527DFE4928BBD77B4519B895D60014"
					}
				},
				{
					"uid": "3B6B61E04D04694B3B5FE1981B8BE352",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -1920,
					"pos_y": -1376,
					"node_guid": "3B6B61E04D04694B3B5FE1981B8BE352",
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
						"Triggered": "4BC2D6CA4510DFE2AC1B90A38A998369",
						"Started": "1B520C4B40BDDCABC14FE78E6497A812",
						"Ongoing": "D02A1A6341E2FCD1E5C807B74B60CE0A",
						"Canceled": "1CDA89BE429E6454564DCD84790C413F",
						"Completed": "6DE4378B40CCA901CEF726BB4AAD37E3",
						"ActionValue": "43BB319A4AAA1E04286D698586B8C224",
						"ActionValue_X": "F3E0685C4AACF28D77DF828CF00136E2",
						"ActionValue_Y": "CD54A48442593832D3F48DAA295588C7",
						"ElapsedSeconds": "EF134556441E35D392F0B8BBDB500CBC",
						"TriggeredSeconds": "E7E7144A4529EDF1EB52EE8963FD3BEB",
						"InputAction": "8A5DCF1E4A8FB45320B1D594AF3EC32D"
					}
				},
				{
					"uid": "5B08D4F74BE3E3E9C6966FB1DB8433E2",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -2832,
					"pos_y": -1360,
					"node_guid": "5B08D4F74BE3E3E9C6966FB1DB8433E2",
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
						"Triggered": "B1EF50454156D086B909188A5F9A053D",
						"Started": "08C14195457EB40F351723B2E5CFC92F",
						"Ongoing": "4151782F452EB68F848B56BC39727B4C",
						"Canceled": "CA5C340E4C39ED7EDFC0CDA3E7474938",
						"Completed": "D88FE03C4574D0A73FE0E682CF7CFFE7",
						"ActionValue": "4EAF307D4FCB31943393CC976A47BF15",
						"ActionValue_X": "756C309146B3498F06FA048BD9FAC0BA",
						"ActionValue_Y": "88DA8ED14F7B728F51E61C9F5784EA49",
						"ElapsedSeconds": "1C1818F74ADCF9E0CCBC0DBD8242F712",
						"TriggeredSeconds": "EAB524794DD2AE36524743BEEB162F40",
						"InputAction": "D82049DF426DAA4C50AD8DBF76D052D4"
					}
				},
				{
					"uid": "42FEBC3B4636E0ED4E1943BEA99FA891",
					"node_class": "K2Node_Event",
					"pos_x": -2784,
					"pos_y": -256,
					"node_guid": "42FEBC3B4636E0ED4E1943BEA99FA891",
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
						"OutputDelegate": "808A097745C863EC7AF8FE8712F992A0",
						"then": "5B51114047AD12FFBCC0B4B41D99E92B"
					}
				},
				{
					"uid": "20255EC0EE035BA6B0F88062942C058D",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 768,
					"pos_y": -1168,
					"node_guid": "20255EC0EE035BA6B0F88062942C058D",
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
						"execute": "023F23194059C598D1951BA424170970",
						"Condition": "A6C992BA46700CE7121385B73A91E99E",
						"True": "D7258DE846A8143ABB13138C19484BA0",
						"False": "6A5A167A405214453797768EC45C8A18"
					}
				},
				{
					"uid": "EAF91DD6199E57AEAC89F2765F8C5E65",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 768,
					"pos_y": -944,
					"node_guid": "EAF91DD6199E57AEAC89F2765F8C5E65",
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
						"execute": "10D1F0A742BDDE002FF89B8B44525FCB",
						"Condition": "B080539F4E6F7B0FD1F49C9230D83D95",
						"True": "4AD899ED4D64875A6A59D1AF5110CC1D",
						"False": "C1304EB84FBA127A5E68D5AAD2A74D08"
					}
				},
				{
					"uid": "7E4D19654508BF77F6503BBF9668421B",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "7E4D19654508BF77F6503BBF9668421B",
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
						"execute": "91AF4B064B300D1A6239DFBA7643FC4A",
						"Condition": "1BF8630247C4E5DE3CC361B4DC74D0B5",
						"True": "9EB5CC03484EF7B72FB2DF820D2698E6",
						"False": "54BCEF2B42DF7F5EBE9079AB0F61417E"
					}
				},
				{
					"uid": "C1001CAD46FBE4AA6CCBDBBF241F20D4",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "C1001CAD46FBE4AA6CCBDBBF241F20D4",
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
					"uid": "8FA809D3409D8406E5EB03A986881A47",
					"node_class": "K2Node_CallFunction",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "8FA809D3409D8406E5EB03A986881A47",
					"member_name": "",
					"function_ref": "/Script/Engine.AnimInstance::PlaySlotAnimationAsDynamicMontage",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"Asset": "/Game/Characters/Mannequins/Anims/Unarmed/Jump/MM_Jump.MM_Jump",
						"SlotNodeName": "DefaultSlot",
						"BlendInTime": "0.25",
						"BlendOutTime": "0.25",
						"InPlayRate": "1",
						"LoopCount": "1",
						"BlendOutTriggerTime": "-1",
						"InTimeToStartMontageAt": "0"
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
						"execute": "3AD519C54D827326AD7AB0969A052009",
						"then": "5A2F46A343C4DEF438A4C090EAAA7D0F",
						"self": "D493AEFB4B2884C5D1473FA057DB1B9C",
						"Asset": "B272C5E74717622DBB2BE99A05F2663A",
						"SlotNodeName": "9E2C0C9F45C10750028A81902EF97023",
						"BlendInTime": "8EE0206B49F18CE410BD23B95FCAF1C6",
						"BlendOutTime": "08CF8EDC490CF3A7905010891F08CA81",
						"InPlayRate": "CA7466B5478C7213E757BA9164BA2CC8",
						"LoopCount": "218C0153472F5AD409274BABBE7E7A36",
						"BlendOutTriggerTime": "3C8C9ABF424BCF62FC0FE2B72038F645",
						"InTimeToStartMontageAt": "C952AA4142972F74B508E4B34DB8D319",
						"ReturnValue": "BBA0CCA74922DD6DACD4E0BE3BD42030"
					}
				},
				{
					"uid": "3A428AA04ADB57ABD20A5E8626F235FA",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2416,
					"pos_y": -464,
					"node_guid": "3A428AA04ADB57ABD20A5E8626F235FA",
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
						"execute": "C6CD9F854AB7BF80D6877D83959B4031",
						"then": "0CCFEEE947A6D98BE1F74D9C17379027",
						"self": "F5248D9B48EC4381FD63CD8DAE1126D2"
					}
				},
				{
					"uid": "E7C95C0E485FFA3E6659FDBF0C342022",
					"node_class": "K2Node_Event",
					"pos_x": -2832,
					"pos_y": -1120,
					"node_guid": "E7C95C0E485FFA3E6659FDBF0C342022",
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
						"OutputDelegate": "086046374D5B594FDADB3AA703B46508",
						"then": "14C9AFC641A7007E58F66D8AD85BA5B2",
						"Axis": "EFB4469D49DBE414CF7F0C99CAC1010A",
						"Axis_X": "387BD3904D2F942F659D6F8345D9A989",
						"Axis_Y": "983CB5674C93F47E94772D9464D8C9AC"
					}
				},
				{
					"uid": "FEC5300047FDCC4FB7722BBE0EDE51EC",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -2832,
					"pos_y": -864,
					"node_guid": "FEC5300047FDCC4FB7722BBE0EDE51EC",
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
						"Triggered": "141297794B47BE2F8D9094B158B714A4",
						"Started": "265DC91E4FF2FAFD34072AAD5CA9C974",
						"Ongoing": "C3EAC56C4025FD8AE989D69AD8C5C0C5",
						"Canceled": "65A7D91B4AD1D5BC23D27381164748DB",
						"Completed": "76F7B68248A806163F348AA939027F52",
						"ActionValue": "E8A4A9CE48AF8970C3CFEA98F1F1312E",
						"ActionValue_X": "A0783AB14E4CB9CCFD7DBFAEAB33320B",
						"ActionValue_Y": "44EED8044B8272A8F4E61B9065020351",
						"ElapsedSeconds": "5C0C6D3748848D51B5D86C955B45CB99",
						"TriggeredSeconds": "982FA60F4DAA2C385BC96EBE05453693",
						"InputAction": "3BD4C9684E9807171832FFB75083085E"
					}
				},
				{
					"uid": "8B45E86DA9E75A91B4E61C72A4D9871A",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": 384,
					"pos_y": -1392,
					"node_guid": "8B45E86DA9E75A91B4E61C72A4D9871A",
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
						"Triggered": "D1F1080D4EFD7B9B1C53808D9A945925",
						"Started": "0B7D8A084552C76CE03DB488E1A8D08B",
						"Ongoing": "A581AF00404A3C5148E9799CCA2C56D2",
						"Canceled": "B33DD58C4236AFF54241DB99903446D7",
						"Completed": "F77CE813429FBD2E64FD9082D53EDFF1",
						"ActionValue": "3B7D343543E40D5813B196BB423BCE32",
						"ElapsedSeconds": "987727924D867AB18EF718BF3451C00B",
						"TriggeredSeconds": "06CD0686431E53EC3C774C81084170A6",
						"InputAction": "8838615A46EDEB1C3A40D4869CB5F548"
					}
				},
				{
					"uid": "40FFDD1C458680F3C5BF3EA3591E2F95",
					"node_class": "K2Node_Event",
					"pos_x": -1920,
					"pos_y": -1136,
					"node_guid": "40FFDD1C458680F3C5BF3EA3591E2F95",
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
						"OutputDelegate": "1F1C0C2B4BF1922752727E834061362D",
						"then": "9B246F914AAB2FB17D40BCA46C80BFDD",
						"Axis": "40EAFF5A44F60457ECE682879A2C271F",
						"Axis_X": "4502714E461CC35A34D0B9BAED9903C7",
						"Axis_Y": "DFAB197C40B5D80B62B6B6A3B5BE6E64"
					}
				},
				{
					"uid": "B93D7A5AD1D656B9B739BDBB2733C628",
					"node_class": "K2Node_Event",
					"pos_x": 384,
					"pos_y": -1168,
					"node_guid": "B93D7A5AD1D656B9B739BDBB2733C628",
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
						"OutputDelegate": "3AE229C04CA39D9BB6DB51A1C9A44CA5",
						"then": "2E6972504A197242D6110B994750040F",
						"DeltaSeconds": "9EE1A5BB47CE7213B6CD599F485D6846"
					}
				},
				{
					"uid": "48C85CACEAE95193B4F723A8B0BD9328",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 2304,
					"pos_y": -1760,
					"node_guid": "48C85CACEAE95193B4F723A8B0BD9328",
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
						"execute": "B6BE01A844F75AFEC91782B1D3241A93",
						"then_0": "E5906C5A49F13EC823B3C78BBC592C73",
						"then_1": "5DA083B44EE614307FEBDAA154D9A719"
					}
				},
				{
					"uid": "AE11053826A95DD8A6B17514E1153B55",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 768,
					"pos_y": -720,
					"node_guid": "AE11053826A95DD8A6B17514E1153B55",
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
						"execute": "2779C39D472B62C48660DCAF748FD655",
						"Condition": "FA7FF41F4AFAD058E026D4B66F1D70A6",
						"True": "C9FE490649E523693B4DFD835DF037DD",
						"False": "9A8C602D423BAA5FB90062A98AEAF8DE"
					}
				},
				{
					"uid": "8E77327F4858D781E3BB62A0757A0809",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1536,
					"pos_y": -1392,
					"node_guid": "8E77327F4858D781E3BB62A0757A0809",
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
						"execute": "208CCD534F6C6C0F6BAA08B1B16B9D16",
						"then": "61B060D544FC3EB1D297F9838A2BB3BE",
						"self": "A4E95E6F4D36DD7B37C313B1E7CC68FE",
						"X Axis": "49ABFF0947A58C9EC2E9FCA338BF598B",
						"Y Axis": "3742790149665C1CD0BE7298091F5C7F"
					}
				},
				{
					"uid": "48C43DF4791151079508A30A1638A486",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 768,
					"pos_y": -496,
					"node_guid": "48C43DF4791151079508A30A1638A486",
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
						"execute": "1FA056684D7ABBCA9A1F69B1BABC550D",
						"Condition": "9565525A4E08EDDA4798109ACF5B457C",
						"True": "F515718E47B56B5F02C741ACC6CE1F22",
						"False": "80AD130F4998B4A4E18F92911811B3AD"
					}
				},
				{
					"uid": "1589FD8F4AFF67A3FC8155A18EDAE329",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1536,
					"pos_y": -1136,
					"node_guid": "1589FD8F4AFF67A3FC8155A18EDAE329",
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
						"execute": "02234014461B4A92979465B6416A089C",
						"then": "B9E266204DA37F9DB7300DA1A7C2DB10",
						"self": "4F1B308A4D4FF5EEFA9DE0BB7F1866EA",
						"X Axis": "9BEB878F41B60B9046CEAB8439E9BD80",
						"Y Axis": "BB1D4FA54208C024AEB7D1B1DC642ECA"
					}
				},
				{
					"uid": "1B3096817B3559E3957CD0EE703E21ED",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 768,
					"pos_y": -272,
					"node_guid": "1B3096817B3559E3957CD0EE703E21ED",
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
						"execute": "01A10EE04D5BD8F7F2DF6EB4940A9283",
						"Condition": "C6C4CBFA456BFB9AEC5A8FA4FAD97592",
						"True": "13926B21447E7D7BF90EE4B3DD58023D",
						"False": "BED96739400948934E7E62B0185A91DD"
					}
				},
				{
					"uid": "53628BE94A88FB35700F8B92EE822156",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2464,
					"pos_y": -1376,
					"node_guid": "53628BE94A88FB35700F8B92EE822156",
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
						"execute": "6B101A72437CC886A67AE9AFDDF351AD",
						"then": "ADB8EED94F9B045C9E65C18D34D3F8BE",
						"self": "24C4A96E461884F8C54EC1BE0A60B7DE",
						"X Axis": "568BE1AF4A0EA4911D330DAA8F2DB5AC",
						"Y Axis": "C021CFA34BB7418E49CF959FE84EDD76"
					}
				},
				{
					"uid": "970292D4BCFB500EAB41ED6854CB01EA",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 1152,
					"pos_y": -1392,
					"node_guid": "970292D4BCFB500EAB41ED6854CB01EA",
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
						"execute": "4C9C7C7A42CF8AC596979D833F3379D7",
						"Condition": "16DDC7BA482017F5DC4B709FFFBE9D91",
						"True": "D0D3D43D48ADDB8775BDA581E475EAB5",
						"False": "DB5A425F4E54F9707AA47E8C08BDA133"
					}
				},
				{
					"uid": "C491FBE241B25C2F41B8C6A2DD7E715A",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2464,
					"pos_y": -1120,
					"node_guid": "C491FBE241B25C2F41B8C6A2DD7E715A",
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
						"execute": "6B101A72437CC886A67AE9AFDDF351AD",
						"then": "ADB8EED94F9B045C9E65C18D34D3F8BE",
						"self": "24C4A96E461884F8C54EC1BE0A60B7DE",
						"X Axis": "568BE1AF4A0EA4911D330DAA8F2DB5AC",
						"Y Axis": "C021CFA34BB7418E49CF959FE84EDD76"
					}
				},
				{
					"uid": "EE232D0230B35588B9DE198B93EA1AAE",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 1152,
					"pos_y": -1168,
					"node_guid": "EE232D0230B35588B9DE198B93EA1AAE",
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
						"execute": "ADA24AF443EFE4C7A00D7F95B8ADDD2B",
						"Condition": "2E836D99445E5FB12C888FB6DA19AD8C",
						"True": "7B8159F04F4817F758318D85B27F44A1",
						"False": "A310DADF426AE44FC2F9E299C21B95D9"
					}
				},
				{
					"uid": "997BB34B47B05D63DD84FEBE9AC56559",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2464,
					"pos_y": -880,
					"node_guid": "997BB34B47B05D63DD84FEBE9AC56559",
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
						"execute": "6B101A72437CC886A67AE9AFDDF351AD",
						"then": "ADB8EED94F9B045C9E65C18D34D3F8BE",
						"self": "24C4A96E461884F8C54EC1BE0A60B7DE",
						"X Axis": "568BE1AF4A0EA4911D330DAA8F2DB5AC",
						"Y Axis": "C021CFA34BB7418E49CF959FE84EDD76"
					}
				},
				{
					"uid": "838311B9B47A5CCEA58B1B2149E88AB9",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 384,
					"pos_y": -944,
					"node_guid": "838311B9B47A5CCEA58B1B2149E88AB9",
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
						"A": "4FBA21AE4A15927FC6850996DF24710A",
						"B": "DC0A2A1D40B2468D1F9519BBFC777D92",
						"ReturnValue": "9A9895034903FEA397F4D5A7D369F4AC"
					}
				},
				{
					"uid": "56F1E04CFD8951DFA2E514453FF44BBB",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 384,
					"pos_y": -720,
					"node_guid": "56F1E04CFD8951DFA2E514453FF44BBB",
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
						"A": "DCA925E74672DD30E435D0913641EB2B",
						"B": "9047963D4206631CE01E36B592D9AF16",
						"ReturnValue": "9C8312A245DFABEB06B3538D2AEF3154",
						"ErrorTolerance": "6E4BB6CD44A7D0487BF345A3949EAE8F"
					}
				},
				{
					"uid": "7AE36E837BD7557D9877A2A46630ADBC",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 384,
					"pos_y": -496,
					"node_guid": "7AE36E837BD7557D9877A2A46630ADBC",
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
						"A": "4CA956004D84418C8D7BB5A9091D2B93",
						"B": "38463B4B4137FBC2F56B05B0D031A289",
						"ReturnValue": "C0E70FAC4CEC487055A0788BA6A284E1"
					}
				},
				{
					"uid": "645A75ADA6405B5599EADAC8E9BFB5D0",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 384,
					"pos_y": -272,
					"node_guid": "645A75ADA6405B5599EADAC8E9BFB5D0",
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
					"uid": "601CBD98042C5E8D89BF1570D4A39431",
					"node_class": "K2Node_VariableSet",
					"pos_x": 1920,
					"pos_y": -944,
					"node_guid": "601CBD98042C5E8D89BF1570D4A39431",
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
						"VariableGuid": "052F36E0479F59D5B60E108339C0B5CC",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "841110134791A979B774788453BC3B91",
						"then": "D12D22F34A754D557C9A51877BBD6A68",
						"FaceCameraPulseElapsed": "D8DA951440F264A0FE4657B53BA3282E",
						"Output_Get": "8E9B38D4460459861953B7ABDCA63D2D",
						"self": "7661291F41DCCF23FFDAD98E370B15B9"
					}
				},
				{
					"uid": "803FF14B38AD523D9FF66E42659EBF71",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 768,
					"pos_y": -1392,
					"node_guid": "803FF14B38AD523D9FF66E42659EBF71",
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
					"uid": "466D6C780CA155E9AD98B6B848800FE6",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -720,
					"node_guid": "466D6C780CA155E9AD98B6B848800FE6",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "V PRESSED: IA_FaceCamera",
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
						"execute": "FE2480ED4910B66FFFF850B35083E454",
						"then": "CBE9CAED4994CAAB9D40568150D4CD47",
						"self": "4D8F592A4EF4EFA4321F459DEDAE4246",
						"WorldContextObject": "8D089290476437CB4913F8886751FB7A",
						"InString": "FDB91F1D4331C09187BE7B946B278056",
						"bPrintToScreen": "D3BEA9C54027689D4E8B248BB3A15FB0",
						"bPrintToLog": "68C028FF40CB3A58B4264AB1F29B5D47",
						"TextColor": "930678DC496B73A11C38C3BB44A64367",
						"Duration": "334A38DA4F655F0B814927874562E834",
						"Key": "A67630A4497191216C6DB58DFF6AE5EF"
					}
				},
				{
					"uid": "AD92A2988AE1586B82AD38BAA12F4E51",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 1152,
					"pos_y": -944,
					"node_guid": "AD92A2988AE1586B82AD38BAA12F4E51",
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
						"execute": "FDF6AECC4339299F3D2F7692B6F5BA21",
						"Condition": "A2DC8C334FAFEBE5BB89C88630041CA1",
						"True": "F61701E84290EA44AA147A9A929483C0",
						"False": "3B9C4DB949CFBFCF6F4DAA87DF1196EE"
					}
				},
				{
					"uid": "8E684EECCAEB5A588DEEA4B52C79EB58",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1152,
					"pos_y": -720,
					"node_guid": "8E684EECCAEB5A588DEEA4B52C79EB58",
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
						"execute": "29E646FC45E797FC3FBA61BC06571F81",
						"then": "0C14DB4B46CEB78D5545A4BF354874D3",
						"self": "E6AA8FD34D694187D64C3FABD1C8679E"
					}
				},
				{
					"uid": "0C16A0DC49A5E2FDCEB07FB4EE64AFC2",
					"node_class": "K2Node_CallFunction",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "0C16A0DC49A5E2FDCEB07FB4EE64AFC2",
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
						"self": "D572A5F14D4B9B478E9361A813002207",
						"ReturnValue": "885E47B84D1094DE61E1A7B218CB5BD1"
					}
				},
				{
					"uid": "7E7F8D4844326E1CA688F4B386586C94",
					"node_class": "K2Node_CallFunction",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "7E7F8D4844326E1CA688F4B386586C94",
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
						"self": "7A0C390C42209C75D2857486012B0EAA",
						"ReturnValue": "CC1BAE98425B382E154E98BA80C657E2"
					}
				},
				{
					"uid": "F2B9782448388BC90D46B5BAF7AC7329",
					"node_class": "K2Node_CallFunction",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "F2B9782448388BC90D46B5BAF7AC7329",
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
						"self": "60AF603244A405ADD09A5CB9CFE89C87",
						"ReturnValue": "FCF40C5B496CC39687F6938D84B28834"
					}
				},
				{
					"uid": "DEDC79745C1D549CAB4681EDAC161DEB",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1152,
					"pos_y": -496,
					"node_guid": "DEDC79745C1D549CAB4681EDAC161DEB",
					"member_name": "",
					"function_ref": "AddControllerYawInput",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"Val": "0"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "AD3EBDE54AB265B5BC094D9B40655EFF",
						"then": "306CA4AD400646DF7605FB95BDEBB435",
						"self": "EBEF70844A4DBD486905C689100E02AE",
						"Val": "14DD094445A88D3A943A1DAC2C0B8F1F"
					}
				},
				{
					"uid": "B894633929665F7F84442BB90FAB3237",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1152,
					"pos_y": -272,
					"node_guid": "B894633929665F7F84442BB90FAB3237",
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
						"self": "0C338CDE4830EF19ECD55D8464666123",
						"ReturnValue": "37D293C541F2B8D207C2279489D6AB30"
					}
				},
				{
					"uid": "0FEA78F2C6DE55449CC8E3041E3D77F1",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -1392,
					"node_guid": "0FEA78F2C6DE55449CC8E3041E3D77F1",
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
						"self": "3104EB714DC2C24304369EAC6BC872F9",
						"ReturnValue": "3B2314684F59D4E7DB1E76B96A38D434",
						"ReturnValue_Roll": "897D6FC94DD8B620678BBF96076E1ECD",
						"ReturnValue_Pitch": "6EA93E4E4D830686DAA00BA44C98719F",
						"ReturnValue_Yaw": "280D37804643B33FF2BF3493B199515D"
					}
				},
				{
					"uid": "1873E349D96B515EBB20798A20680717",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 1536,
					"pos_y": -1168,
					"node_guid": "1873E349D96B515EBB20798A20680717",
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
						"A": "3F7FC54F417A59290DEB18BDE8914B27",
						"B": "128BE858438B6790CFDA3DA76805B547",
						"ReturnValue": "F498D49A402064E9DA5AD3BBA643279E"
					}
				},
				{
					"uid": "E4479D62A7BF5F8AB1AEC54DD88FA2C5",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -944,
					"node_guid": "E4479D62A7BF5F8AB1AEC54DD88FA2C5",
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
						"execute": "7DB7D7D64888488E34AC54B551D59E59",
						"then": "B5396840462483703C1E93B2376405DF",
						"self": "9F3B852E4DA3D1B26711FCBE1BF19B1C",
						"NewRotation": "397693C14F1B879630AF67BE15C9037F",
						"NewRotation_Roll": "C3E7C04B49CF1BF1AC0EB78F1F09FEEB",
						"NewRotation_Pitch": "7E4D4EF448CAC9C22BCC27B8315AEC37",
						"NewRotation_Yaw": "0DB94E2B413B13210A397782A360AC46"
					}
				},
				{
					"uid": "56B1A0064562586F928B6E39E4664838",
					"node_class": "K2Node_VariableSet",
					"pos_x": 1536,
					"pos_y": -272,
					"node_guid": "56B1A0064562586F928B6E39E4664838",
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
						"VariableGuid": "2E0C630C44EC91F65B33BD8CF7AE289D",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "29AEE3C24D459EF0BFF2A6B56D38B93E",
						"then": "FE8389D0491A005CDD4F7A9048983DCD",
						"FaceCameraPulseActive": "CCCBB42749EE89C948CA249654115CC5",
						"Output_Get": "B83E00A64368D044C441A48464CB7985",
						"self": "CF19E9624F457D7F780E4FB98FD61277"
					}
				},
				{
					"uid": "26382E4E80085BEEA9297E7D2483F6CB",
					"node_class": "K2Node_VariableSet",
					"pos_x": 1920,
					"pos_y": -1168,
					"node_guid": "26382E4E80085BEEA9297E7D2483F6CB",
					"member_name": "FaceCameraPulseElapsed",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"FaceCameraPulseElapsed": "0"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "052F36E0479F59D5B60E108339C0B5CC",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "297A0DAB4B71DB141C02099FA80B730B",
						"then": "A2F625CD423F13F8B9843CAF1536AF11",
						"FaceCameraPulseElapsed": "A234E65B47F1BF54DFDF998C290F4475",
						"Output_Get": "587A899C4A11B1D97D40EFBF3CBD4339",
						"self": "D2684FB14CE81D998540FCA1A8317956"
					}
				},
				{
					"uid": "8984B17955445903835FDBA989A9D47D",
					"node_class": "K2Node_VariableSet",
					"pos_x": 1536,
					"pos_y": -496,
					"node_guid": "8984B17955445903835FDBA989A9D47D",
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
						"VariableGuid": "2E0C630C44EC91F65B33BD8CF7AE289D",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "2FA3C5904D9D2986AD9801B08442426D",
						"then": "52A63BB4482F8700F45328ABC9A093C5",
						"FaceCameraPulseActive": "48A777E34C09D67B55DEA1897F9CB6C0",
						"Output_Get": "1AE6FD074E8FE825745713AF69BCA521",
						"self": "268DC0D14F2DDAD530197CAAD251CB9F"
					}
				},
				{
					"uid": "42BDE8D4A57756CA8355DC4DD32D7EC8",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1920,
					"pos_y": -1392,
					"node_guid": "42BDE8D4A57756CA8355DC4DD32D7EC8",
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
						"VariableGuid": "2E0C630C44EC91F65B33BD8CF7AE289D",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"FaceCameraPulseActive": "E4EA00114CF0B9CBBD2C5E9138365FD1",
						"self": "C4A4DB7647B5FD1032DC7BA649D53125"
					}
				},
				{
					"uid": "4CD4A33E28565F2AB9753CD02AC969B6",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1920,
					"pos_y": -720,
					"node_guid": "4CD4A33E28565F2AB9753CD02AC969B6",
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
						"VariableGuid": "052F36E0479F59D5B60E108339C0B5CC",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"FaceCameraPulseElapsed": "6B372914425C8DA6BEF6E0888334E486",
						"self": "EC567CE24AE3B91BEE11DABC791D92DB"
					}
				},
				{
					"uid": "396444A64783755269B59884DB4DA08C",
					"node_class": "K2Node_VariableGet",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "396444A64783755269B59884DB4DA08C",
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
						"CharacterMovement": "06FD81714E1DFAF62957BA9852E1139E",
						"self": "C1F2A3F549B8D96E302D29824EC4045C"
					}
				},
				{
					"uid": "318D920D4673092AB63D9A94F4043E75",
					"node_class": "K2Node_VariableGet",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "318D920D4673092AB63D9A94F4043E75",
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
						"Mesh": "D7E91BAD4A05EB2D5BFBD8B924E3CAED",
						"self": "41D2B616460B945F231DCBA74D49DFC8"
					}
				},
				{
					"uid": "A2693C4DAC065FA8A8DF0226A962F610",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -3200,
					"pos_y": -1760,
					"node_guid": "A2693C4DAC065FA8A8DF0226A962F610",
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
						"Triggered": "8296C751437318C0D8B086804C47A622",
						"Started": "747780D74F22D76B256CADB0F68D40BF",
						"Ongoing": "6CE13B7945C92BFBA06EF0958EC22E3F",
						"Canceled": "3E09588F479FCF7EB8ED0F9F60FA4106",
						"Completed": "B0F3B45C44F070F429C7FEBE6456A2C2",
						"ActionValue": "12F4F9374B6AAC378E96AFABE4B285FD",
						"ElapsedSeconds": "0F768994427CC3DCD80E128C349D7984",
						"TriggeredSeconds": "4B2F27FB4D5A9F500A6AC192E9A8A6DC",
						"InputAction": "9475EC71458354D93603FC8CF9C20D7A"
					}
				},
				{
					"uid": "153CDEF0F9D35D48A2B8846F9DC24560",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -3200,
					"pos_y": -1536,
					"node_guid": "153CDEF0F9D35D48A2B8846F9DC24560",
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
						"Triggered": "2ED2DE864F87E88862A433AED28BDAC4",
						"Started": "B5E4D8AF4D9CF6408EE2EF9D5921B38D",
						"Ongoing": "B40E36124F6173E0500769A2462DB47C",
						"Canceled": "6D9A0CFC465527D49FB12486C926A2DE",
						"Completed": "DC6D33B445378AF022F684B45EABF544",
						"ActionValue": "F4327E63411B1C479BE9C5852E897434",
						"ElapsedSeconds": "521E6D90432A702AF1784C9D235FB32C",
						"TriggeredSeconds": "FA7A57304DA28C9557E1D182C2B4581D",
						"InputAction": "751823744686D16BC7FCA6B6A617D542"
					}
				},
				{
					"uid": "17870B014D165AD5BE0E8346ECFEBADD",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -3200,
					"pos_y": -1312,
					"node_guid": "17870B014D165AD5BE0E8346ECFEBADD",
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
						"Triggered": "78B7C43A46B309AD8316688C62D177F0",
						"Started": "EF97FD6543C49607FD936FA31C2D7386",
						"Ongoing": "C65BF24F4822608C14000185D1F4DBA2",
						"Canceled": "B0C461884947F04712A349BF4A803278",
						"Completed": "F518D00F4C2278C5309B1A8C491E7482",
						"ActionValue": "7AA0FC484E31B91DB195B096D091FDE9",
						"ElapsedSeconds": "466F36EA4CAA38310BAC929D290EF5ED",
						"TriggeredSeconds": "E19F392F4C7A3C31C44329932AB304DF",
						"InputAction": "ADFE8653465BC4E799E709A8E8CE0B21"
					}
				},
				{
					"uid": "F46C4E6768D152AA8CFC3A83E7C6CB95",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2304,
					"pos_y": -1536,
					"node_guid": "F46C4E6768D152AA8CFC3A83E7C6CB95",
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
						"VariableGuid": "A7B665B44453D5B1627CCDA7E377AE41",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "788A5DC84FA7C0553E06BEA51CB83827",
						"then": "91D329C24B9A48717B418C9990CA2161",
						"SprintHeld": "76FAA6D341A99F2D1165C8A4B73B640F",
						"Output_Get": "E2D5613645BF79BA17C4D3A4D8488BD5",
						"self": "A5752B8D4A0C87894A35D2940BAC3243"
					}
				},
				{
					"uid": "A30A5F0C0EA15F7695D3841D5D557641",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2304,
					"pos_y": -1312,
					"node_guid": "A30A5F0C0EA15F7695D3841D5D557641",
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
						"VariableGuid": "A7B665B44453D5B1627CCDA7E377AE41",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "CC2792954C600CE613F71CBF8CFE36CE",
						"then": "6FC111C64461444B79298F962692DA63",
						"SprintHeld": "755949764542D81EEA8BEE967C7A7DA5",
						"Output_Get": "78866A584ACC16F2333628B43EB067FF",
						"self": "23C8BC684CAA49F2B0A1A4A8EB4D4625"
					}
				},
				{
					"uid": "B61C94FA1F145727823BB1EE4C8E3548",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2304,
					"pos_y": -1088,
					"node_guid": "B61C94FA1F145727823BB1EE4C8E3548",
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
						"VariableGuid": "A7B665B44453D5B1627CCDA7E377AE41",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"SprintHeld": "99F1F993474CE5DD64104DBE92CD4996",
						"self": "0119D12443DDCE30F5B6EBA7B3B0D7C0"
					}
				},
				{
					"uid": "64C3EF877750556E99E5C81D090C2D9B",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2304,
					"pos_y": -864,
					"node_guid": "64C3EF877750556E99E5C81D090C2D9B",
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
						"VariableGuid": "07E7797944B6BAB2643FCDBA2FEC98DE",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "1846D3F344491932BDB656B84FAFEC11",
						"then": "20DFC5514E448F966D29AD8B8B7A9582",
						"WalkHeld": "4F2471FE481ED11219C26DA2E5C76335",
						"Output_Get": "2BB9452E4D9594C831F22BBE882008BD",
						"self": "A7265C2B4ADCC29F897ED6B918F28475"
					}
				},
				{
					"uid": "B75170E8193856B5929C31E321D048F2",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2304,
					"pos_y": -640,
					"node_guid": "B75170E8193856B5929C31E321D048F2",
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
						"VariableGuid": "07E7797944B6BAB2643FCDBA2FEC98DE",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "B20D35F841568E9DFED9C995DCE21F3D",
						"then": "A705AC37496696816517A78B399AA176",
						"WalkHeld": "7BDF233740151799349046A6FA9140EC",
						"Output_Get": "7520B3A649D75BD718508781E2F290D0",
						"self": "72E46F644AC42A8257744DBB349F4150"
					}
				},
				{
					"uid": "66F1B55EA6675B5BB95C85BB94039708",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -1760,
					"node_guid": "66F1B55EA6675B5BB95C85BB94039708",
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
						"VariableGuid": "07E7797944B6BAB2643FCDBA2FEC98DE",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"WalkHeld": "6A8FF29546AB16527FB4368E481859CA",
						"self": "4AEEFBBF493DD2A7F4A9F6A7169E3FB6"
					}
				},
				{
					"uid": "7CEBD4A6F957543FA73464BD301F0C6E",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2688,
					"pos_y": -1536,
					"node_guid": "7CEBD4A6F957543FA73464BD301F0C6E",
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
						"VariableGuid": "C9FE145D4765F83FCD5D81AB202F452B",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "220D5DB141109ADBE503769A91BABEE3",
						"then": "C4E421E44493DE72C1F4C3A30298C297",
						"MoveForwardAxis": "5AC2EEF648032021DA383FA9C58553EF",
						"Output_Get": "5A9372484EEE585009C73383765437D7",
						"self": "48BF999142CA9DB84CF07597D03F2FC0"
					}
				},
				{
					"uid": "12FE36F59E805F639A26EBF3783ABC4D",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2688,
					"pos_y": -1312,
					"node_guid": "12FE36F59E805F639A26EBF3783ABC4D",
					"member_name": "MoveForwardAxis",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"MoveForwardAxis": "0"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "C9FE145D4765F83FCD5D81AB202F452B",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "3B63AE92425FA82B1D0C07A86368818E",
						"then": "EEB4913A4463D98E5FBB48858C2D8108",
						"MoveForwardAxis": "4CAE67D340BD8F64295AB3AE9B9C296F",
						"Output_Get": "B4D8FA624D51979E9811F0BA382971E5",
						"self": "A0EF699F4349F4897CA3E4B02F14297A"
					}
				},
				{
					"uid": "15110022720A5D32BD0962F00E577A8D",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2688,
					"pos_y": -1088,
					"node_guid": "15110022720A5D32BD0962F00E577A8D",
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
						"VariableGuid": "C9FE145D4765F83FCD5D81AB202F452B",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "651709194C2F57531988FCBDAC8D0153",
						"then": "D37FE81B4D3B269053B44B8FBB7EF21B",
						"MoveForwardAxis": "C0E5ABCE4C15AF779525FB99AF805032",
						"Output_Get": "9AC6DEDE4D1C92E1AF1B5EAE05275009",
						"self": "A2628F224239423802100C87D943AA9F"
					}
				},
				{
					"uid": "8DF42A90D80E5EA3AD4CD2DF5FA2BAF0",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -864,
					"node_guid": "8DF42A90D80E5EA3AD4CD2DF5FA2BAF0",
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
						"VariableGuid": "C9FE145D4765F83FCD5D81AB202F452B",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"MoveForwardAxis": "DA31ABDD4D1538DEFBD68FA898795941",
						"self": "0FC1BD544DDCF89C255341A11C442C0A"
					}
				},
				{
					"uid": "BC45414046BC5E548A163D1994A96981",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 2688,
					"pos_y": -640,
					"node_guid": "BC45414046BC5E548A163D1994A96981",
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
						"A": "2AA2F49C4C676957582535A86A6735FE",
						"B": "B525D92141A833B2B576B4985C7568E3",
						"ReturnValue": "180A0A534D3D08A007A8678F451146D3",
						"ErrorTolerance": "AC432CCD47832A7C6AD7C5B0F3EA650F"
					}
				},
				{
					"uid": "40024DDD6AFE5405803097E9C27DB033",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3072,
					"pos_y": -1760,
					"node_guid": "40024DDD6AFE5405803097E9C27DB033",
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
						"A": "BE898C2B49A9708392234FA58DF3693F",
						"B": "E75018BB4AD5EA6723899390B7D1D395",
						"ReturnValue": "8201F0534F2DB27CCC018AB0AFC4BFA3",
						"ErrorTolerance": "F42AB22944C9C0E2FDB90DB5C998CAE5"
					}
				},
				{
					"uid": "B554E340145B59DB8FF83CCB0D657401",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 3072,
					"pos_y": -1536,
					"node_guid": "B554E340145B59DB8FF83CCB0D657401",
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
						"execute": "D6ED5F39466D6CBD62ECF6BEF7B348F5",
						"Condition": "BFBF7A304230D846349DE9BD5192043C",
						"True": "157107004548B8E475EC40A9D3E572B5",
						"False": "157E005642733F46A8857A8269264C7B"
					}
				},
				{
					"uid": "BFA48CD670535F1F97F492E4ACF2B491",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 3072,
					"pos_y": -1312,
					"node_guid": "BFA48CD670535F1F97F492E4ACF2B491",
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
						"execute": "B08ADDB844739A71D03A37AC976FF94D",
						"Condition": "6007FF09480C0167F6F1C0B6154560FF",
						"True": "64A77EC745E47229554B7AB7AFB5582D",
						"False": "7A468BB046F2C8C9D315AB86DAF14616"
					}
				},
				{
					"uid": "3D087DDCD96B52579F74652CB91E36BE",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 3072,
					"pos_y": -1088,
					"node_guid": "3D087DDCD96B52579F74652CB91E36BE",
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
						"execute": "8AEB674643DA721E4133D59059EB4F8A",
						"Condition": "5278800844760CEADAA568B0CD35AEF5",
						"True": "46E6852D4442C773F7FE71888C92BFB4",
						"False": "47F734CB4BFCA42FF8F546855FCBAC1C"
					}
				},
				{
					"uid": "A3CA22527BFF5090B33BFF95FA3D642A",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 3072,
					"pos_y": -864,
					"node_guid": "A3CA22527BFF5090B33BFF95FA3D642A",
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
						"execute": "4EE82B434327E637489262971F94FCFE",
						"Condition": "471473A54E139731986AF3A2FCE234B7",
						"True": "6183BDE7472E6AFF1BFC729F311464FD",
						"False": "989DAD5747F772189CA887BCF640B9B4"
					}
				},
				{
					"uid": "0403B5F9C7A35E0CAE961B9BB6C2C6FE",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3072,
					"pos_y": -640,
					"node_guid": "0403B5F9C7A35E0CAE961B9BB6C2C6FE",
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
						"execute": "9E5DA8BE4AA7ABEFA9DD16B5372177D9",
						"then": "2A66ECF14E7878A9A020ED8C5FA21A4D",
						"MaxWalkSpeed": "1152562149B1A13DE57013BFF303727B",
						"Output_Get": "3BD3FDF440791C584CE8C2B6E5C96046",
						"self": "343F17DE424539E697C77C85F187A148"
					}
				},
				{
					"uid": "780B01C2F93C503787D09B7FAB0B8872",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -1760,
					"node_guid": "780B01C2F93C503787D09B7FAB0B8872",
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
						"execute": "A5FC25C24E8FDF45FDE525BEBDC72B02",
						"then": "6D5B67C842D33102D05EF4854883568E",
						"MaxWalkSpeed": "CAF186BE465DC35A3CD3FEB66F591D0C",
						"Output_Get": "93020A574C95425BBC2E14A6D9169DEE",
						"self": "67E7D3514AEE29CCBA3D648013D27B49"
					}
				},
				{
					"uid": "73E2A75534115C78917AD36E5AFDCC95",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -1536,
					"node_guid": "73E2A75534115C78917AD36E5AFDCC95",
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
						"execute": "8B81B6FD45F0F7B0A328F3870405A179",
						"then": "A3E2DCC6432FD91C4B66DB93432B5DFC",
						"MaxWalkSpeed": "3DBCA6AA43FA2071E3116998B3740922",
						"Output_Get": "AAE8630445B37151E6D56C97C238B9FF",
						"self": "5CD5FD9C4BBBF8455660D897BD379787"
					}
				},
				{
					"uid": "BD9C2D7671A056988CD62DCCF53C8EB8",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 3456,
					"pos_y": -1312,
					"node_guid": "BD9C2D7671A056988CD62DCCF53C8EB8",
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
						"execute": "25F086CD41A301497CAE6CAF3942FF81",
						"Condition": "8798934046083B6BA46A8CA7599EF3F0",
						"True": "BC799D5C4F15E563ED06939746DFBF7B",
						"False": "21C5763647FFE9D611162EA7139F1CED"
					}
				},
				{
					"uid": "33F9ED31A8A953E9A5F501184E0C5F24",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 3456,
					"pos_y": -1088,
					"node_guid": "33F9ED31A8A953E9A5F501184E0C5F24",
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
						"execute": "4E68AE36495EC7233337C680ED4A7409",
						"Condition": "7EACDF03444532C62E2017A8695FD161",
						"True": "54578B5E49B42D56BD9EE0A2504709D4",
						"False": "F9B6149F4424FAD689FBFDA90ABF38D8"
					}
				},
				{
					"uid": "B611ECE393285B58B3D6C2340853AF84",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3456,
					"pos_y": -864,
					"node_guid": "B611ECE393285B58B3D6C2340853AF84",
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
						"self": "681D43D9420666201C3E79B29B06B4CA",
						"ReturnValue": "B21288854A3B73C1C46CAB939A52D371"
					}
				},
				{
					"uid": "ABDFE7AC1FA958B4A5F0E337876F1C52",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3456,
					"pos_y": -640,
					"node_guid": "ABDFE7AC1FA958B4A5F0E337876F1C52",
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
						"self": "3888828E4C3A67C8DCA5CA845725D356",
						"A": "37F51851486633B3A55E8DBC5E92E143",
						"B": "CFC9BCC34A4AD8DFDA88C8A71A4DB93F",
						"ReturnValue": "7FE259434E3BB999DBFBDF81421962C9"
					}
				},
				{
					"uid": "826DBDFD03FB5DE58DF1E9206492A175",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3840,
					"pos_y": -1760,
					"node_guid": "826DBDFD03FB5DE58DF1E9206492A175",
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
						"self": "CDFE2F854EF26C0B8FDEFBA6D4111D1D",
						"ReturnValue": "5D063714462E61B3A46B2CA213B4FCD0"
					}
				},
				{
					"uid": "51FF778150495874B0D0C8E5839BDB53",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 3840,
					"pos_y": -1536,
					"node_guid": "51FF778150495874B0D0C8E5839BDB53",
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
						"A": "DE8965214A63E9DC131DA79F46CCF2A8",
						"B": "B38784C94C0DD3F0577C579BEF548F06",
						"ReturnValue": "F508A5C44B83D5273127F788EC1B73E1"
					}
				},
				{
					"uid": "EC1E10EE7C675AC7A108999B3F24AD53",
					"node_class": "K2Node_CallFunction",
					"pos_x": 3840,
					"pos_y": -1312,
					"node_guid": "EC1E10EE7C675AC7A108999B3F24AD53",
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
						"execute": "43F7CC404ED9F3225D96FDADA8D1E690",
						"then": "87FAB36D47B9CD320C466F87DE65DBFE",
						"self": "B410202C458D9B64AA48479DF26C290B",
						"NewLocation": "7C81CD2C43496587F2B4C2975878A7AA",
						"bSweep": "AA40AAFB468D499198800E8B3BD9A38B",
						"SweepHitResult": "F50B37064752C204D0ED079B08F7091C",
						"bTeleport": "90205A114B630FDF926422957FA2EEAA",
						"ReturnValue": "2B5ECD9A4D3953D8BF4282B98A724AED"
					}
				},
				{
					"uid": "6AB8970F3C8159859262CC03A0D31425",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3840,
					"pos_y": -1088,
					"node_guid": "6AB8970F3C8159859262CC03A0D31425",
					"member_name": "DashBlurElapsed",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"DashBlurElapsed": "0"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "9C47CB3249462034598518B282805403",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "CDF0B4064490CD93812C2EAA5288827A",
						"then": "B45E3BDC404205D7ED49AE9071171D83",
						"DashBlurElapsed": "CD1ED589447082EEB7E4DA889B7F4440",
						"Output_Get": "B9D0A0024B71C9E4048B37BB69A2709B",
						"self": "EB7777104FB61DE5EEBBB8870D6FBBA5"
					}
				},
				{
					"uid": "D5110DAB08B754A0BAD9093364CD2264",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3840,
					"pos_y": -864,
					"node_guid": "D5110DAB08B754A0BAD9093364CD2264",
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
						"VariableGuid": "10643B50428F45625A55E1BD4DDAFEF5",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "078F779744592682293DB5A01D9801D5",
						"then": "478B9CD340759044C65D00A315F87EBA",
						"DashBlurActive": "3247D06B45B872365805EF9EACA161CE",
						"Output_Get": "583F63A7485EB79511A779B521A46D5D",
						"self": "0E3683F848EF2842F820EA943F77B2DF"
					}
				},
				{
					"uid": "00E5D476DC11520D9BE56CE250B33AEF",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3840,
					"pos_y": -640,
					"node_guid": "00E5D476DC11520D9BE56CE250B33AEF",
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
						"execute": "A1EE632241755FE82E1D65A15E2E3B8B",
						"then": "2579151E4C112596064D0A88C533E33C",
						"PostProcessBlendWeight": "11D8DE1944EDC822A18EFA9B04C8CDB2",
						"Output_Get": "EA3C0A2F441A0BBB1FEF2CAEAF1C7D63",
						"self": "90D3B3A14B917C61A9871A9DA292B8B9"
					}
				},
				{
					"uid": "B875A9E61A3C58BF988FDBAEEF4FDE04",
					"node_class": "K2Node_VariableGet",
					"pos_x": 4224,
					"pos_y": -1760,
					"node_guid": "B875A9E61A3C58BF988FDBAEEF4FDE04",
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
						"VariableGuid": "10643B50428F45625A55E1BD4DDAFEF5",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"DashBlurActive": "03F4F02542A51B665C9980B999B2EA5D",
						"self": "6DDDC88E4C620922CBFF3EB4DA2D34CA"
					}
				},
				{
					"uid": "94CA7209CEAC5EEA9A0EBFD7749575C8",
					"node_class": "K2Node_VariableGet",
					"pos_x": 4224,
					"pos_y": -1536,
					"node_guid": "94CA7209CEAC5EEA9A0EBFD7749575C8",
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
						"VariableGuid": "9C47CB3249462034598518B282805403",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"DashBlurElapsed": "7FFF564E4BDA330DC634258E7C8A28EA",
						"self": "5C13A62841A730B7620C738835E156BA"
					}
				},
				{
					"uid": "51B6949B2A5454269E2F5B52DA56528B",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -1312,
					"node_guid": "51B6949B2A5454269E2F5B52DA56528B",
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
						"execute": "49597FC24233B625B0EA309A57D87ECA",
						"Condition": "417B1B89466944E9D82EA1B71F2397FC",
						"True": "FA079BE94E2A13EE811A8D98CCDDB9F3",
						"False": "6C0A7DD84F88AC7C57E0189C4EE54DA3"
					}
				},
				{
					"uid": "DBEAB760BD18508EAE7F764CEF74D229",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 4224,
					"pos_y": -1088,
					"node_guid": "DBEAB760BD18508EAE7F764CEF74D229",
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
						"A": "CE3FBF79437CF71FC4EC37A4A5C39C5E",
						"B": "F82894D047B6A54128352A9924E5BC47",
						"ReturnValue": "101D2233403B1CCBC09A7FAAB39E1AE7"
					}
				},
				{
					"uid": "565B8ABCDE555B0EAC3BAEF54BC7BFC6",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4224,
					"pos_y": -864,
					"node_guid": "565B8ABCDE555B0EAC3BAEF54BC7BFC6",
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
						"VariableGuid": "9C47CB3249462034598518B282805403",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "F301670B47D39A64CBBA5D97E7863212",
						"then": "BEF94CE04EDBA9D19BF46DA6BEB86DA0",
						"DashBlurElapsed": "6AD68E244671D2DA097FAAB727AC2E8F",
						"Output_Get": "D78E87A446DA13B1AA1294A58D30B732",
						"self": "905EA95447E670CDABAC0185535CC661"
					}
				},
				{
					"uid": "A5FB8AFAA27A5F519560D24D7C502C0C",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -640,
					"node_guid": "A5FB8AFAA27A5F519560D24D7C502C0C",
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
						"execute": "065A879349F2D37C51048B8861C40B1F",
						"Condition": "9A04E81C45903CE4ACBD79AA27615573",
						"True": "36AE0CC24FFB6D6D092FF3850E4455AD",
						"False": "23F295454B3A59DEE55C35BE298440E6"
					}
				},
				{
					"uid": "72D9439F03C6577BA655391CF792D963",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 4608,
					"pos_y": -1760,
					"node_guid": "72D9439F03C6577BA655391CF792D963",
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
						"A": "78A578E94267D04E7D1FB0AC294A1E43",
						"B": "7A9A05B84148C17D74ACB78016927D4B",
						"ReturnValue": "561FDC394B35797C5E78419854691706",
						"ErrorTolerance": "17E22B014BD608B96FC7439B695DD0BC"
					}
				},
				{
					"uid": "0EE3F547A591584DA29E1FB649096C56",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4608,
					"pos_y": -1536,
					"node_guid": "0EE3F547A591584DA29E1FB649096C56",
					"member_name": "PostProcessBlendWeight",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"PostProcessBlendWeight": "0"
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
						"execute": "BD440DCF46868B93ED702C93ABB18BC3",
						"then": "C0E34D6640BF82540F4D16B0C1D725A5",
						"PostProcessBlendWeight": "FCB6297D4AAF097D1EDD2DAB45603790",
						"Output_Get": "3A74DD4F4D2CCFDC458BB0B5B7353087",
						"self": "47397BA04C24EFCDA92E679DBCB3AC6D"
					}
				},
				{
					"uid": "B5B8CFA425795AA68B727754A3D7AEA2",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4608,
					"pos_y": -1312,
					"node_guid": "B5B8CFA425795AA68B727754A3D7AEA2",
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
						"VariableGuid": "10643B50428F45625A55E1BD4DDAFEF5",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "604F1D0A447FE143DAAA63931A7FC6E8",
						"then": "4AE2B72B47F3F656B607EFB76E1ABC53",
						"DashBlurActive": "8FF60A164242F30AFEFE97A663FD59A5",
						"Output_Get": "EA4E2CE24DF2E52BAE8DD4B96C09CEBA",
						"self": "553A73B046A3EDB25B98A795CADE4738"
					}
				},
				{
					"uid": "8B07EE66AB8D5EC080D52443D22A59F0",
					"node_class": "K2Node_VariableGet",
					"pos_x": 4608,
					"pos_y": -1088,
					"node_guid": "8B07EE66AB8D5EC080D52443D22A59F0",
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
						"FollowCamera": "CFAF42AE42088EEE5B8557A467D4E1C1",
						"self": "EF726BAD490BBCCDEA78E0B8513BD1BA"
					}
				}
			],
			"connections": [
				{
					"src_node": "672F607A4180CE3E674E50851C9BD4FD",
					"src_pin": "Started",
					"dst_node": "20255EC0EE035BA6B0F88062942C058D",
					"dst_pin": "execute"
				},
				{
					"src_node": "672F607A4180CE3E674E50851C9BD4FD",
					"src_pin": "Completed",
					"dst_node": "0FE0C8024BAC3003DCCAFFAC89E96257",
					"dst_pin": "execute"
				},
				{
					"src_node": "2A8CCA0540B2CA193C65B1A21B73D4DB",
					"src_pin": "then",
					"dst_node": "0FE0C8024BAC3003DCCAFFAC89E96257",
					"dst_pin": "execute"
				},
				{
					"src_node": "3B6B61E04D04694B3B5FE1981B8BE352",
					"src_pin": "Triggered",
					"dst_node": "7CEBD4A6F957543FA73464BD301F0C6E",
					"dst_pin": "execute"
				},
				{
					"src_node": "3B6B61E04D04694B3B5FE1981B8BE352",
					"src_pin": "Completed",
					"dst_node": "12FE36F59E805F639A26EBF3783ABC4D",
					"dst_pin": "execute"
				},
				{
					"src_node": "3B6B61E04D04694B3B5FE1981B8BE352",
					"src_pin": "ActionValue_X",
					"dst_node": "8E77327F4858D781E3BB62A0757A0809",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "3B6B61E04D04694B3B5FE1981B8BE352",
					"src_pin": "ActionValue_Y",
					"dst_node": "8E77327F4858D781E3BB62A0757A0809",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "3B6B61E04D04694B3B5FE1981B8BE352",
					"src_pin": "ActionValue_Y",
					"dst_node": "7CEBD4A6F957543FA73464BD301F0C6E",
					"dst_pin": "MoveForwardAxis"
				},
				{
					"src_node": "5B08D4F74BE3E3E9C6966FB1DB8433E2",
					"src_pin": "Triggered",
					"dst_node": "1B3096817B3559E3957CD0EE703E21ED",
					"dst_pin": "execute"
				},
				{
					"src_node": "5B08D4F74BE3E3E9C6966FB1DB8433E2",
					"src_pin": "ActionValue_X",
					"dst_node": "53628BE94A88FB35700F8B92EE822156",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "5B08D4F74BE3E3E9C6966FB1DB8433E2",
					"src_pin": "ActionValue_Y",
					"dst_node": "53628BE94A88FB35700F8B92EE822156",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "42FEBC3B4636E0ED4E1943BEA99FA891",
					"src_pin": "then",
					"dst_node": "EAF91DD6199E57AEAC89F2765F8C5E65",
					"dst_pin": "execute"
				},
				{
					"src_node": "20255EC0EE035BA6B0F88062942C058D",
					"src_pin": "else",
					"dst_node": "7E4D19654508BF77F6503BBF9668421B",
					"dst_pin": "execute"
				},
				{
					"src_node": "EAF91DD6199E57AEAC89F2765F8C5E65",
					"src_pin": "else",
					"dst_node": "7E4D19654508BF77F6503BBF9668421B",
					"dst_pin": "execute"
				},
				{
					"src_node": "7E4D19654508BF77F6503BBF9668421B",
					"src_pin": "then",
					"dst_node": "C1001CAD46FBE4AA6CCBDBBF241F20D4",
					"dst_pin": "execute"
				},
				{
					"src_node": "7E4D19654508BF77F6503BBF9668421B",
					"src_pin": "else",
					"dst_node": "3A428AA04ADB57ABD20A5E8626F235FA",
					"dst_pin": "execute"
				},
				{
					"src_node": "C1001CAD46FBE4AA6CCBDBBF241F20D4",
					"src_pin": "then",
					"dst_node": "8FA809D3409D8406E5EB03A986881A47",
					"dst_pin": "execute"
				},
				{
					"src_node": "C1001CAD46FBE4AA6CCBDBBF241F20D4",
					"src_pin": "else",
					"dst_node": "3A428AA04ADB57ABD20A5E8626F235FA",
					"dst_pin": "execute"
				},
				{
					"src_node": "8FA809D3409D8406E5EB03A986881A47",
					"src_pin": "then",
					"dst_node": "3A428AA04ADB57ABD20A5E8626F235FA",
					"dst_pin": "execute"
				},
				{
					"src_node": "E7C95C0E485FFA3E6659FDBF0C342022",
					"src_pin": "then",
					"dst_node": "970292D4BCFB500EAB41ED6854CB01EA",
					"dst_pin": "execute"
				},
				{
					"src_node": "E7C95C0E485FFA3E6659FDBF0C342022",
					"src_pin": "Axis_X",
					"dst_node": "C491FBE241B25C2F41B8C6A2DD7E715A",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "E7C95C0E485FFA3E6659FDBF0C342022",
					"src_pin": "Axis_Y",
					"dst_node": "C491FBE241B25C2F41B8C6A2DD7E715A",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "FEC5300047FDCC4FB7722BBE0EDE51EC",
					"src_pin": "Triggered",
					"dst_node": "EE232D0230B35588B9DE198B93EA1AAE",
					"dst_pin": "execute"
				},
				{
					"src_node": "FEC5300047FDCC4FB7722BBE0EDE51EC",
					"src_pin": "ActionValue_X",
					"dst_node": "997BB34B47B05D63DD84FEBE9AC56559",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "FEC5300047FDCC4FB7722BBE0EDE51EC",
					"src_pin": "ActionValue_Y",
					"dst_node": "997BB34B47B05D63DD84FEBE9AC56559",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "8B45E86DA9E75A91B4E61C72A4D9871A",
					"src_pin": "Started",
					"dst_node": "466D6C780CA155E9AD98B6B848800FE6",
					"dst_pin": "execute"
				},
				{
					"src_node": "40FFDD1C458680F3C5BF3EA3591E2F95",
					"src_pin": "then",
					"dst_node": "15110022720A5D32BD0962F00E577A8D",
					"dst_pin": "execute"
				},
				{
					"src_node": "40FFDD1C458680F3C5BF3EA3591E2F95",
					"src_pin": "Axis_X",
					"dst_node": "1589FD8F4AFF67A3FC8155A18EDAE329",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "40FFDD1C458680F3C5BF3EA3591E2F95",
					"src_pin": "Axis_Y",
					"dst_node": "1589FD8F4AFF67A3FC8155A18EDAE329",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "40FFDD1C458680F3C5BF3EA3591E2F95",
					"src_pin": "Axis_Y",
					"dst_node": "15110022720A5D32BD0962F00E577A8D",
					"dst_pin": "MoveForwardAxis"
				},
				{
					"src_node": "B93D7A5AD1D656B9B739BDBB2733C628",
					"src_pin": "then",
					"dst_node": "48C85CACEAE95193B4F723A8B0BD9328",
					"dst_pin": "execute"
				},
				{
					"src_node": "B93D7A5AD1D656B9B739BDBB2733C628",
					"src_pin": "DeltaSeconds",
					"dst_node": "838311B9B47A5CCEA58B1B2149E88AB9",
					"dst_pin": "B"
				},
				{
					"src_node": "B93D7A5AD1D656B9B739BDBB2733C628",
					"src_pin": "DeltaSeconds",
					"dst_node": "7AE36E837BD7557D9877A2A46630ADBC",
					"dst_pin": "A"
				},
				{
					"src_node": "B93D7A5AD1D656B9B739BDBB2733C628",
					"src_pin": "DeltaSeconds",
					"dst_node": "DBEAB760BD18508EAE7F764CEF74D229",
					"dst_pin": "B"
				},
				{
					"src_node": "48C85CACEAE95193B4F723A8B0BD9328",
					"src_pin": "then_0",
					"dst_node": "B554E340145B59DB8FF83CCB0D657401",
					"dst_pin": "execute"
				},
				{
					"src_node": "48C85CACEAE95193B4F723A8B0BD9328",
					"src_pin": "then_1",
					"dst_node": "51B6949B2A5454269E2F5B52DA56528B",
					"dst_pin": "execute"
				},
				{
					"src_node": "AE11053826A95DD8A6B17514E1153B55",
					"src_pin": "else",
					"dst_node": "8E77327F4858D781E3BB62A0757A0809",
					"dst_pin": "execute"
				},
				{
					"src_node": "48C43DF4791151079508A30A1638A486",
					"src_pin": "else",
					"dst_node": "1589FD8F4AFF67A3FC8155A18EDAE329",
					"dst_pin": "execute"
				},
				{
					"src_node": "1B3096817B3559E3957CD0EE703E21ED",
					"src_pin": "else",
					"dst_node": "53628BE94A88FB35700F8B92EE822156",
					"dst_pin": "execute"
				},
				{
					"src_node": "970292D4BCFB500EAB41ED6854CB01EA",
					"src_pin": "else",
					"dst_node": "C491FBE241B25C2F41B8C6A2DD7E715A",
					"dst_pin": "execute"
				},
				{
					"src_node": "EE232D0230B35588B9DE198B93EA1AAE",
					"src_pin": "else",
					"dst_node": "997BB34B47B05D63DD84FEBE9AC56559",
					"dst_pin": "execute"
				},
				{
					"src_node": "838311B9B47A5CCEA58B1B2149E88AB9",
					"src_pin": "ReturnValue",
					"dst_node": "601CBD98042C5E8D89BF1570D4A39431",
					"dst_pin": "FaceCameraPulseElapsed"
				},
				{
					"src_node": "838311B9B47A5CCEA58B1B2149E88AB9",
					"src_pin": "ReturnValue",
					"dst_node": "56F1E04CFD8951DFA2E514453FF44BBB",
					"dst_pin": "A"
				},
				{
					"src_node": "56F1E04CFD8951DFA2E514453FF44BBB",
					"src_pin": "ReturnValue",
					"dst_node": "803FF14B38AD523D9FF66E42659EBF71",
					"dst_pin": "Condition"
				},
				{
					"src_node": "7AE36E837BD7557D9877A2A46630ADBC",
					"src_pin": "ReturnValue",
					"dst_node": "1873E349D96B515EBB20798A20680717",
					"dst_pin": "B"
				},
				{
					"src_node": "645A75ADA6405B5599EADAC8E9BFB5D0",
					"src_pin": "then",
					"dst_node": "601CBD98042C5E8D89BF1570D4A39431",
					"dst_pin": "execute"
				},
				{
					"src_node": "601CBD98042C5E8D89BF1570D4A39431",
					"src_pin": "then",
					"dst_node": "803FF14B38AD523D9FF66E42659EBF71",
					"dst_pin": "execute"
				},
				{
					"src_node": "803FF14B38AD523D9FF66E42659EBF71",
					"src_pin": "then",
					"dst_node": "E4479D62A7BF5F8AB1AEC54DD88FA2C5",
					"dst_pin": "execute"
				},
				{
					"src_node": "803FF14B38AD523D9FF66E42659EBF71",
					"src_pin": "else",
					"dst_node": "56B1A0064562586F928B6E39E4664838",
					"dst_pin": "execute"
				},
				{
					"src_node": "466D6C780CA155E9AD98B6B848800FE6",
					"src_pin": "then",
					"dst_node": "AD92A2988AE1586B82AD38BAA12F4E51",
					"dst_pin": "execute"
				},
				{
					"src_node": "AD92A2988AE1586B82AD38BAA12F4E51",
					"src_pin": "else",
					"dst_node": "8E684EECCAEB5A588DEEA4B52C79EB58",
					"dst_pin": "execute"
				},
				{
					"src_node": "8E684EECCAEB5A588DEEA4B52C79EB58",
					"src_pin": "then",
					"dst_node": "26382E4E80085BEEA9297E7D2483F6CB",
					"dst_pin": "execute"
				},
				{
					"src_node": "0C16A0DC49A5E2FDCEB07FB4EE64AFC2",
					"src_pin": "ReturnValue",
					"dst_node": "7E4D19654508BF77F6503BBF9668421B",
					"dst_pin": "Condition"
				},
				{
					"src_node": "7E7F8D4844326E1CA688F4B386586C94",
					"src_pin": "ReturnValue",
					"dst_node": "C1001CAD46FBE4AA6CCBDBBF241F20D4",
					"dst_pin": "Condition"
				},
				{
					"src_node": "F2B9782448388BC90D46B5BAF7AC7329",
					"src_pin": "ReturnValue",
					"dst_node": "8FA809D3409D8406E5EB03A986881A47",
					"dst_pin": "self"
				},
				{
					"src_node": "B894633929665F7F84442BB90FAB3237",
					"src_pin": "ReturnValue",
					"dst_node": "E4479D62A7BF5F8AB1AEC54DD88FA2C5",
					"dst_pin": "self"
				},
				{
					"src_node": "0FEA78F2C6DE55449CC8E3041E3D77F1",
					"src_pin": "ReturnValue_Roll",
					"dst_node": "E4479D62A7BF5F8AB1AEC54DD88FA2C5",
					"dst_pin": "NewRotation_Roll"
				},
				{
					"src_node": "0FEA78F2C6DE55449CC8E3041E3D77F1",
					"src_pin": "ReturnValue_Pitch",
					"dst_node": "E4479D62A7BF5F8AB1AEC54DD88FA2C5",
					"dst_pin": "NewRotation_Pitch"
				},
				{
					"src_node": "0FEA78F2C6DE55449CC8E3041E3D77F1",
					"src_pin": "ReturnValue_Yaw",
					"dst_node": "1873E349D96B515EBB20798A20680717",
					"dst_pin": "A"
				},
				{
					"src_node": "1873E349D96B515EBB20798A20680717",
					"src_pin": "ReturnValue",
					"dst_node": "E4479D62A7BF5F8AB1AEC54DD88FA2C5",
					"dst_pin": "NewRotation_Yaw"
				},
				{
					"src_node": "26382E4E80085BEEA9297E7D2483F6CB",
					"src_pin": "then",
					"dst_node": "8984B17955445903835FDBA989A9D47D",
					"dst_pin": "execute"
				},
				{
					"src_node": "42BDE8D4A57756CA8355DC4DD32D7EC8",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "645A75ADA6405B5599EADAC8E9BFB5D0",
					"dst_pin": "Condition"
				},
				{
					"src_node": "42BDE8D4A57756CA8355DC4DD32D7EC8",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "20255EC0EE035BA6B0F88062942C058D",
					"dst_pin": "Condition"
				},
				{
					"src_node": "42BDE8D4A57756CA8355DC4DD32D7EC8",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "EAF91DD6199E57AEAC89F2765F8C5E65",
					"dst_pin": "Condition"
				},
				{
					"src_node": "42BDE8D4A57756CA8355DC4DD32D7EC8",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "AE11053826A95DD8A6B17514E1153B55",
					"dst_pin": "Condition"
				},
				{
					"src_node": "42BDE8D4A57756CA8355DC4DD32D7EC8",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "48C43DF4791151079508A30A1638A486",
					"dst_pin": "Condition"
				},
				{
					"src_node": "42BDE8D4A57756CA8355DC4DD32D7EC8",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "1B3096817B3559E3957CD0EE703E21ED",
					"dst_pin": "Condition"
				},
				{
					"src_node": "42BDE8D4A57756CA8355DC4DD32D7EC8",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "970292D4BCFB500EAB41ED6854CB01EA",
					"dst_pin": "Condition"
				},
				{
					"src_node": "42BDE8D4A57756CA8355DC4DD32D7EC8",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "EE232D0230B35588B9DE198B93EA1AAE",
					"dst_pin": "Condition"
				},
				{
					"src_node": "42BDE8D4A57756CA8355DC4DD32D7EC8",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "AD92A2988AE1586B82AD38BAA12F4E51",
					"dst_pin": "Condition"
				},
				{
					"src_node": "4CD4A33E28565F2AB9753CD02AC969B6",
					"src_pin": "FaceCameraPulseElapsed",
					"dst_node": "838311B9B47A5CCEA58B1B2149E88AB9",
					"dst_pin": "A"
				},
				{
					"src_node": "396444A64783755269B59884DB4DA08C",
					"src_pin": "CharacterMovement",
					"dst_node": "8E684EECCAEB5A588DEEA4B52C79EB58",
					"dst_pin": "self"
				},
				{
					"src_node": "396444A64783755269B59884DB4DA08C",
					"src_pin": "CharacterMovement",
					"dst_node": "0C16A0DC49A5E2FDCEB07FB4EE64AFC2",
					"dst_pin": "self"
				},
				{
					"src_node": "396444A64783755269B59884DB4DA08C",
					"src_pin": "CharacterMovement",
					"dst_node": "0403B5F9C7A35E0CAE961B9BB6C2C6FE",
					"dst_pin": "self"
				},
				{
					"src_node": "396444A64783755269B59884DB4DA08C",
					"src_pin": "CharacterMovement",
					"dst_node": "780B01C2F93C503787D09B7FAB0B8872",
					"dst_pin": "self"
				},
				{
					"src_node": "396444A64783755269B59884DB4DA08C",
					"src_pin": "CharacterMovement",
					"dst_node": "73E2A75534115C78917AD36E5AFDCC95",
					"dst_pin": "self"
				},
				{
					"src_node": "318D920D4673092AB63D9A94F4043E75",
					"src_pin": "Mesh",
					"dst_node": "F2B9782448388BC90D46B5BAF7AC7329",
					"dst_pin": "self"
				},
				{
					"src_node": "A2693C4DAC065FA8A8DF0226A962F610",
					"src_pin": "Triggered",
					"dst_node": "F46C4E6768D152AA8CFC3A83E7C6CB95",
					"dst_pin": "execute"
				},
				{
					"src_node": "A2693C4DAC065FA8A8DF0226A962F610",
					"src_pin": "Completed",
					"dst_node": "A30A5F0C0EA15F7695D3841D5D557641",
					"dst_pin": "execute"
				},
				{
					"src_node": "153CDEF0F9D35D48A2B8846F9DC24560",
					"src_pin": "Triggered",
					"dst_node": "64C3EF877750556E99E5C81D090C2D9B",
					"dst_pin": "execute"
				},
				{
					"src_node": "153CDEF0F9D35D48A2B8846F9DC24560",
					"src_pin": "Completed",
					"dst_node": "B75170E8193856B5929C31E321D048F2",
					"dst_pin": "execute"
				},
				{
					"src_node": "17870B014D165AD5BE0E8346ECFEBADD",
					"src_pin": "Triggered",
					"dst_node": "33F9ED31A8A953E9A5F501184E0C5F24",
					"dst_pin": "execute"
				},
				{
					"src_node": "B61C94FA1F145727823BB1EE4C8E3548",
					"src_pin": "SprintHeld",
					"dst_node": "B554E340145B59DB8FF83CCB0D657401",
					"dst_pin": "Condition"
				},
				{
					"src_node": "66F1B55EA6675B5BB95C85BB94039708",
					"src_pin": "WalkHeld",
					"dst_node": "3D087DDCD96B52579F74652CB91E36BE",
					"dst_pin": "Condition"
				},
				{
					"src_node": "7CEBD4A6F957543FA73464BD301F0C6E",
					"src_pin": "then",
					"dst_node": "AE11053826A95DD8A6B17514E1153B55",
					"dst_pin": "execute"
				},
				{
					"src_node": "15110022720A5D32BD0962F00E577A8D",
					"src_pin": "then",
					"dst_node": "48C43DF4791151079508A30A1638A486",
					"dst_pin": "execute"
				},
				{
					"src_node": "8DF42A90D80E5EA3AD4CD2DF5FA2BAF0",
					"src_pin": "MoveForwardAxis",
					"dst_node": "BC45414046BC5E548A163D1994A96981",
					"dst_pin": "A"
				},
				{
					"src_node": "8DF42A90D80E5EA3AD4CD2DF5FA2BAF0",
					"src_pin": "MoveForwardAxis",
					"dst_node": "40024DDD6AFE5405803097E9C27DB033",
					"dst_pin": "A"
				},
				{
					"src_node": "BC45414046BC5E548A163D1994A96981",
					"src_pin": "ReturnValue",
					"dst_node": "BFA48CD670535F1F97F492E4ACF2B491",
					"dst_pin": "Condition"
				},
				{
					"src_node": "BC45414046BC5E548A163D1994A96981",
					"src_pin": "ReturnValue",
					"dst_node": "A3CA22527BFF5090B33BFF95FA3D642A",
					"dst_pin": "Condition"
				},
				{
					"src_node": "BC45414046BC5E548A163D1994A96981",
					"src_pin": "ReturnValue",
					"dst_node": "33F9ED31A8A953E9A5F501184E0C5F24",
					"dst_pin": "Condition"
				},
				{
					"src_node": "40024DDD6AFE5405803097E9C27DB033",
					"src_pin": "ReturnValue",
					"dst_node": "BD9C2D7671A056988CD62DCCF53C8EB8",
					"dst_pin": "Condition"
				},
				{
					"src_node": "B554E340145B59DB8FF83CCB0D657401",
					"src_pin": "then",
					"dst_node": "BFA48CD670535F1F97F492E4ACF2B491",
					"dst_pin": "execute"
				},
				{
					"src_node": "B554E340145B59DB8FF83CCB0D657401",
					"src_pin": "else",
					"dst_node": "3D087DDCD96B52579F74652CB91E36BE",
					"dst_pin": "execute"
				},
				{
					"src_node": "BFA48CD670535F1F97F492E4ACF2B491",
					"src_pin": "then",
					"dst_node": "0403B5F9C7A35E0CAE961B9BB6C2C6FE",
					"dst_pin": "execute"
				},
				{
					"src_node": "BFA48CD670535F1F97F492E4ACF2B491",
					"src_pin": "else",
					"dst_node": "3D087DDCD96B52579F74652CB91E36BE",
					"dst_pin": "execute"
				},
				{
					"src_node": "3D087DDCD96B52579F74652CB91E36BE",
					"src_pin": "then",
					"dst_node": "A3CA22527BFF5090B33BFF95FA3D642A",
					"dst_pin": "execute"
				},
				{
					"src_node": "3D087DDCD96B52579F74652CB91E36BE",
					"src_pin": "else",
					"dst_node": "73E2A75534115C78917AD36E5AFDCC95",
					"dst_pin": "execute"
				},
				{
					"src_node": "A3CA22527BFF5090B33BFF95FA3D642A",
					"src_pin": "then",
					"dst_node": "780B01C2F93C503787D09B7FAB0B8872",
					"dst_pin": "execute"
				},
				{
					"src_node": "A3CA22527BFF5090B33BFF95FA3D642A",
					"src_pin": "else",
					"dst_node": "BD9C2D7671A056988CD62DCCF53C8EB8",
					"dst_pin": "execute"
				},
				{
					"src_node": "BD9C2D7671A056988CD62DCCF53C8EB8",
					"src_pin": "then",
					"dst_node": "780B01C2F93C503787D09B7FAB0B8872",
					"dst_pin": "execute"
				},
				{
					"src_node": "BD9C2D7671A056988CD62DCCF53C8EB8",
					"src_pin": "else",
					"dst_node": "73E2A75534115C78917AD36E5AFDCC95",
					"dst_pin": "execute"
				},
				{
					"src_node": "33F9ED31A8A953E9A5F501184E0C5F24",
					"src_pin": "then",
					"dst_node": "EC1E10EE7C675AC7A108999B3F24AD53",
					"dst_pin": "execute"
				},
				{
					"src_node": "B611ECE393285B58B3D6C2340853AF84",
					"src_pin": "ReturnValue",
					"dst_node": "ABDFE7AC1FA958B4A5F0E337876F1C52",
					"dst_pin": "A"
				},
				{
					"src_node": "ABDFE7AC1FA958B4A5F0E337876F1C52",
					"src_pin": "ReturnValue",
					"dst_node": "51FF778150495874B0D0C8E5839BDB53",
					"dst_pin": "B"
				},
				{
					"src_node": "826DBDFD03FB5DE58DF1E9206492A175",
					"src_pin": "ReturnValue",
					"dst_node": "51FF778150495874B0D0C8E5839BDB53",
					"dst_pin": "A"
				},
				{
					"src_node": "51FF778150495874B0D0C8E5839BDB53",
					"src_pin": "ReturnValue",
					"dst_node": "EC1E10EE7C675AC7A108999B3F24AD53",
					"dst_pin": "NewLocation"
				},
				{
					"src_node": "EC1E10EE7C675AC7A108999B3F24AD53",
					"src_pin": "then",
					"dst_node": "6AB8970F3C8159859262CC03A0D31425",
					"dst_pin": "execute"
				},
				{
					"src_node": "6AB8970F3C8159859262CC03A0D31425",
					"src_pin": "then",
					"dst_node": "D5110DAB08B754A0BAD9093364CD2264",
					"dst_pin": "execute"
				},
				{
					"src_node": "D5110DAB08B754A0BAD9093364CD2264",
					"src_pin": "then",
					"dst_node": "00E5D476DC11520D9BE56CE250B33AEF",
					"dst_pin": "execute"
				},
				{
					"src_node": "B875A9E61A3C58BF988FDBAEEF4FDE04",
					"src_pin": "DashBlurActive",
					"dst_node": "51B6949B2A5454269E2F5B52DA56528B",
					"dst_pin": "Condition"
				},
				{
					"src_node": "94CA7209CEAC5EEA9A0EBFD7749575C8",
					"src_pin": "DashBlurElapsed",
					"dst_node": "DBEAB760BD18508EAE7F764CEF74D229",
					"dst_pin": "A"
				},
				{
					"src_node": "51B6949B2A5454269E2F5B52DA56528B",
					"src_pin": "then",
					"dst_node": "565B8ABCDE555B0EAC3BAEF54BC7BFC6",
					"dst_pin": "execute"
				},
				{
					"src_node": "DBEAB760BD18508EAE7F764CEF74D229",
					"src_pin": "ReturnValue",
					"dst_node": "565B8ABCDE555B0EAC3BAEF54BC7BFC6",
					"dst_pin": "DashBlurElapsed"
				},
				{
					"src_node": "DBEAB760BD18508EAE7F764CEF74D229",
					"src_pin": "ReturnValue",
					"dst_node": "72D9439F03C6577BA655391CF792D963",
					"dst_pin": "A"
				},
				{
					"src_node": "565B8ABCDE555B0EAC3BAEF54BC7BFC6",
					"src_pin": "then",
					"dst_node": "A5FB8AFAA27A5F519560D24D7C502C0C",
					"dst_pin": "execute"
				},
				{
					"src_node": "A5FB8AFAA27A5F519560D24D7C502C0C",
					"src_pin": "then",
					"dst_node": "0EE3F547A591584DA29E1FB649096C56",
					"dst_pin": "execute"
				},
				{
					"src_node": "72D9439F03C6577BA655391CF792D963",
					"src_pin": "ReturnValue",
					"dst_node": "A5FB8AFAA27A5F519560D24D7C502C0C",
					"dst_pin": "Condition"
				},
				{
					"src_node": "0EE3F547A591584DA29E1FB649096C56",
					"src_pin": "then",
					"dst_node": "B5B8CFA425795AA68B727754A3D7AEA2",
					"dst_pin": "execute"
				},
				{
					"src_node": "8B07EE66AB8D5EC080D52443D22A59F0",
					"src_pin": "FollowCamera",
					"dst_node": "00E5D476DC11520D9BE56CE250B33AEF",
					"dst_pin": "self"
				},
				{
					"src_node": "8B07EE66AB8D5EC080D52443D22A59F0",
					"src_pin": "FollowCamera",
					"dst_node": "0EE3F547A591584DA29E1FB649096C56",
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
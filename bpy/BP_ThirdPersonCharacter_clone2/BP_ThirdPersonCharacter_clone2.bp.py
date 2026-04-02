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
		},
		{
			"name": "SlowMoActive",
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
			"name": "SlowMoElapsed",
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
			"name": "SlowMoDuration",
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
			"name": "SlowMoTickScale",
			"type": "real/double",
			"container": "single",
			"default": "1.000000",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "SlowMoEndTime",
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
				"bUsePawnControlRotation": "True"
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
				"PostProcessSettings": "(bOverride_MotionBlurAmount=True,bOverride_MotionBlurMax=True,bOverride_MotionBlurTargetFPS=True,MotionBlurAmount=1.000000,MotionBlurMax=32.000000,MotionBlurTargetFPS=15)"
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
					"uid": "2A8CCA0540B2CA193C65B1A21B73D4DB",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -2784,
					"pos_y": -160,
					"node_guid": "2A8CCA0540B2CA193C65B1A21B73D4DB",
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
						"Triggered": "2ACA486F417757022977C4A6ACD5ADA9",
						"Started": "A455FE214E45B65060D19296070EFA51",
						"Ongoing": "33FD48EF423E339FD4FA5785A985C01A",
						"Canceled": "FEE88E36404E27348A707A80010ACD9C",
						"Completed": "9152E8794584F638A1EBEC8FF17B16E6",
						"ActionValue": "E5C0644B46579FB3BE3F07A4AA6EE234",
						"ElapsedSeconds": "E0AFF6AD46DBF1CAD65779A5D4EF2175",
						"TriggeredSeconds": "DFEE6DEA44F04450BD33F6A881738DC5",
						"InputAction": "5D8228F843B2975B38B5D6B87FEE6A88"
					}
				},
				{
					"uid": "0FE0C8024BAC3003DCCAFFAC89E96257",
					"node_class": "K2Node_Event",
					"pos_x": -2416,
					"pos_y": -320,
					"node_guid": "0FE0C8024BAC3003DCCAFFAC89E96257",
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
						"OutputDelegate": "212951194160E0F72E30B787D3082D5D",
						"then": "8542723347B2F1910A0CAA809389914C"
					}
				},
				{
					"uid": "42FEBC3B4636E0ED4E1943BEA99FA891",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2784,
					"pos_y": -256,
					"node_guid": "42FEBC3B4636E0ED4E1943BEA99FA891",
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
						"execute": "AEEE538147391C67C45924BD0FF9F15F",
						"then": "5B51114047AD12FFBCC0B4B41D99E92B",
						"self": "5C74D8BD46C01D745F52A690DCB171E2"
					}
				},
				{
					"uid": "20255EC0EE035BA6B0F88062942C058D",
					"node_class": "K2Node_EnhancedInputAction",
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
						"InputAction": "/Game/Input/Actions/IA_Move.IA_Move"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Triggered": "0C16A4C84F0E57C60AF62E9B8BA57061",
						"Started": "59BBE4114E7265BEBC8252954544B7AD",
						"Ongoing": "88F9F42D4BBBADAD0A82BCAAFE365858",
						"Canceled": "F0BECF5243BB971E5713B0990DE93718",
						"Completed": "A5214734453A94921985E08194A0E3D0",
						"ActionValue": "3AE999584844FE17FF6F8E813D706D18",
						"ActionValue_X": "4AEAB4814CDBEEE011A95D8105AD5DFF",
						"ActionValue_Y": "8D97897F46B0B15C6D5E4089A43470B6",
						"ElapsedSeconds": "A67876E849C6E1C973CC1987AFC246BA",
						"TriggeredSeconds": "CC17B6384A4B8959F06C20A2EF901C56",
						"InputAction": "E43524B146A64849991348B23F6ACAC1"
					}
				},
				{
					"uid": "EAF91DD6199E57AEAC89F2765F8C5E65",
					"node_class": "K2Node_EnhancedInputAction",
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
						"InputAction": "/Game/Input/Actions/IA_Look.IA_Look"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Triggered": "AEB29F884CAE248071E0DEA3FA9E249D",
						"Started": "1946E49D492174E3A11C8383FFE63897",
						"Ongoing": "F9FFA6A54EDDF67EC2A707BC667A20C9",
						"Canceled": "90FE66D540F87A859249189EE476686D",
						"Completed": "7169D6DE41D2ED70F0FA6695B581546F",
						"ActionValue": "3F1E8C9D49E5F6551330C48147280BA0",
						"ActionValue_X": "D89092CF434640865B0CE6BE7EE8DB90",
						"ActionValue_Y": "BE34B77F4E5A71A326274C9040CE80D1",
						"ElapsedSeconds": "274C886A40E49E0E9235DCADB5D98985",
						"TriggeredSeconds": "CC07BA37407B9147BDD9048EE33A2C90",
						"InputAction": "3A63D9794D17EF8C26E5F6A52C53B36C"
					}
				},
				{
					"uid": "7E4D19654508BF77F6503BBF9668421B",
					"node_class": "K2Node_Event",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "7E4D19654508BF77F6503BBF9668421B",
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
						"OutputDelegate": "54C08D56486115E42A73D6B0027B3C9D",
						"then": "9EB5CC03484EF7B72FB2DF820D2698E6"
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
					"node_class": "K2Node_IfThenElse",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "8FA809D3409D8406E5EB03A986881A47",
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
						"Condition": "A9B7D6EB4CDD060C12010296A8420453",
						"True": "5A2F46A343C4DEF438A4C090EAAA7D0F",
						"False": "574D052541BCAA88B3B9FE809BB6F6A7"
					}
				},
				{
					"uid": "3A428AA04ADB57ABD20A5E8626F235FA",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -2416,
					"pos_y": -464,
					"node_guid": "3A428AA04ADB57ABD20A5E8626F235FA",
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
						"Condition": "876A3C094189D6F637288DB0A6EB106D",
						"True": "0CCFEEE947A6D98BE1F74D9C17379027",
						"False": "0D62ECA64613D05DD0575081A37D3D52"
					}
				},
				{
					"uid": "5B3CDFF2E37557D6A9BA9AAA55C310FD",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 2304,
					"pos_y": -1888,
					"node_guid": "5B3CDFF2E37557D6A9BA9AAA55C310FD",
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
						"execute": "275142D548FEC780BF82E1A5C5E0C952",
						"Condition": "EEF772D04968DCEEC7E0E6AA335A25C1",
						"True": "2E0E651C4744178928A61DB4A38DB54F",
						"False": "F09B129F43936F651CECDAA3E7D64234"
					}
				},
				{
					"uid": "FCAF1E240E065ACCBDC54BAFC1830041",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2304,
					"pos_y": -1664,
					"node_guid": "FCAF1E240E065ACCBDC54BAFC1830041",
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
						"execute": "514CF25B43A0FE02F474FBB90924B175",
						"then": "29677314453A918488E5FAAE9F035883",
						"self": "0745D4214799CA02280CBBB36AC683A9",
						"Asset": "D6FB631343490016A5C05187DC736CB3",
						"SlotNodeName": "E86376824FB8AF7082DF69A50F91EBB0",
						"BlendInTime": "09491072492AE49525059D8A3C03CB05",
						"BlendOutTime": "45CA83074788D31C054FD082A885ACE3",
						"InPlayRate": "C2220F924C1B768FBABB80984D1082F9",
						"LoopCount": "C00303D74502F8BD597835822B4CA0A4",
						"BlendOutTriggerTime": "87ACC86D467BB6C986E7BC9FE1FFF0CE",
						"InTimeToStartMontageAt": "A65BBCB847B153FBADDF959CD8CA8B83",
						"ReturnValue": "FAF8FB6D474EF0696B28689B4009FDC0"
					}
				},
				{
					"uid": "E7C95C0E485FFA3E6659FDBF0C342022",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2832,
					"pos_y": -1120,
					"node_guid": "E7C95C0E485FFA3E6659FDBF0C342022",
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
						"execute": "76F2E9684E1D06D3BBB924B622E7AB5D",
						"then": "14C9AFC641A7007E58F66D8AD85BA5B2",
						"self": "C6E5B1E0484415DFA62BCAA306891404"
					}
				},
				{
					"uid": "40FFDD1C458680F3C5BF3EA3591E2F95",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": -1920,
					"pos_y": -1136,
					"node_guid": "40FFDD1C458680F3C5BF3EA3591E2F95",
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
						"execute": "AC7282D5483FD4998FCFCBB8CDACF07C",
						"then_0": "9B246F914AAB2FB17D40BCA46C80BFDD",
						"then_1": "ACCA5F0D44DB8CF5CC7FB3956943D38C"
					}
				},
				{
					"uid": "B93D7A5AD1D656B9B739BDBB2733C628",
					"node_class": "K2Node_CallFunction",
					"pos_x": 384,
					"pos_y": -1168,
					"node_guid": "B93D7A5AD1D656B9B739BDBB2733C628",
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
						"execute": "2FFEB9BC4931C4DF84FEF9A2892AAE74",
						"then": "2E6972504A197242D6110B994750040F",
						"self": "86BC77E748D83A89B6368AB8BBAE7377",
						"WorldContextObject": "6B5EE03D4EEFFC51397809A00657629C",
						"InString": "946431AF49D0F48E647821A9DB6E789F",
						"bPrintToScreen": "583EF2244BA8CC67C8CD0DB3E64B43AB",
						"bPrintToLog": "09069D2A482483E90C70FEAE07AB1AA2",
						"TextColor": "1D05BEC745624ED3F549C9846B67D9EB",
						"Duration": "16986A81448444BE9103A4A92FC7D6C3",
						"Key": "D053E3FE40E1CAAC5A42B3BAF302952B"
					}
				},
				{
					"uid": "B357BFCBDCC754678D574CC4B9CB238D",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 2304,
					"pos_y": -1440,
					"node_guid": "B357BFCBDCC754678D574CC4B9CB238D",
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
						"execute": "19223C8B44BB8EC5535E1BAAA491A0F5",
						"then_0": "2A169D114765484B9ECCBA92152ED521",
						"then_1": "FF8D697C4E3301874CC351BB60523E87"
					}
				},
				{
					"uid": "AE11053826A95DD8A6B17514E1153B55",
					"node_class": "K2Node_CallFunction",
					"pos_x": 768,
					"pos_y": -720,
					"node_guid": "AE11053826A95DD8A6B17514E1153B55",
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
						"self": "E5FBCE53463AC8355252BFB6BFB98353",
						"WorldContextObject": "8DB26D984657CAADD46037AB54A49246",
						"InString": "5B36E32C44CC882D564CB1AE035B074E",
						"bPrintToScreen": "F971954A4A12606E6C8077B7C7DB5BC5",
						"bPrintToLog": "797B2C4D4BA2344D7421998749EB8A3D",
						"TextColor": "F9227F5D46C784E8FDD7E0BBDDD1678F",
						"Duration": "C334933844DEDAF5BEA446AA8F052DE5",
						"Key": "2114EC45451448B4EC4854AC73D81B49"
					}
				},
				{
					"uid": "8E77327F4858D781E3BB62A0757A0809",
					"node_class": "K2Node_Event",
					"pos_x": -1536,
					"pos_y": -1392,
					"node_guid": "8E77327F4858D781E3BB62A0757A0809",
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
						"OutputDelegate": "D7B702224C2F262DA4E976BCA8F9B3FE",
						"then": "61B060D544FC3EB1D297F9838A2BB3BE",
						"Axis": "D90192AB44000D01A403AC9470054CF0",
						"Axis_X": "9540466D4195EA04116581932458A65D",
						"Axis_Y": "F0F5C26145E7D0B30DD53E95E1D00031"
					}
				},
				{
					"uid": "48C43DF4791151079508A30A1638A486",
					"node_class": "K2Node_EnhancedInputAction",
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
						"InputAction": "/Game/Input/Actions/IA_MouseLook.IA_MouseLook"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Triggered": "1975DDA5455136F6560B36BC1B14A141",
						"Started": "9EAA0F384DF7A9164C36EBB96DBD5D07",
						"Ongoing": "22ADE5EB4F8ACDB55CF0D0B6C0CD665C",
						"Canceled": "4595B9B84FF9E736E955F7A6CA09EFC9",
						"Completed": "3109E3794649AE93A2AAFA95C556CEBE",
						"ActionValue": "B380124E4C81C2A82EE3A4B92EAFF59D",
						"ActionValue_X": "CB1D3FAC43406AC75121A6A6CE11505A",
						"ActionValue_Y": "1C32FD224D59433DD3B0A587BFECA16A",
						"ElapsedSeconds": "EE40A2DD43647008E5EFFDA7B2848453",
						"TriggeredSeconds": "8BD6DB814B4728835D8FADA3CC9537BE",
						"InputAction": "2B168D3248A53F9BF4275C8B1727DD40"
					}
				},
				{
					"uid": "1589FD8F4AFF67A3FC8155A18EDAE329",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -1536,
					"pos_y": -1136,
					"node_guid": "1589FD8F4AFF67A3FC8155A18EDAE329",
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
						"Triggered": "DF347D11463FAABD96228F94F77CAA7D",
						"Started": "BBDD24B643878F7A20DA9F9F89E4F2F7",
						"Ongoing": "7DA4CF7C49DE76327CBA4BA4744E88A3",
						"Canceled": "AE3ABD604D84BE065281D0A5FF837F5E",
						"Completed": "665A42944BC6164169D3DBB2E84EBAB0",
						"ActionValue": "7213D6E2421AEB80FFCBC7A00690D69A",
						"ElapsedSeconds": "71F3D9BA4A0077ECA749B39962368479",
						"TriggeredSeconds": "63E9E9F041924C410E13CB97A610CBD8",
						"InputAction": "D3E2E00847AE05C0E39A6D8A6FE11B36"
					}
				},
				{
					"uid": "1B3096817B3559E3957CD0EE703E21ED",
					"node_class": "K2Node_Event",
					"pos_x": 768,
					"pos_y": -272,
					"node_guid": "1B3096817B3559E3957CD0EE703E21ED",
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
						"OutputDelegate": "E74A96AF4A114AD58360FB9916705308",
						"then": "13926B21447E7D7BF90EE4B3DD58023D",
						"Axis": "B93EA61946E8CA1686514594FE2B5D89",
						"Axis_X": "B20AA3B049AC1C65E9E94C9917FF712F",
						"Axis_Y": "EB9546F24F89E1245CF207AD09F99053"
					}
				},
				{
					"uid": "53628BE94A88FB35700F8B92EE822156",
					"node_class": "K2Node_Event",
					"pos_x": -2464,
					"pos_y": -1376,
					"node_guid": "53628BE94A88FB35700F8B92EE822156",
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
						"OutputDelegate": "61A81F004F34239898E7959FBDE3DEE8",
						"then": "ADB8EED94F9B045C9E65C18D34D3F8BE",
						"DeltaSeconds": "79CF60B74FF9AE92CD7D59A8115FAD39"
					}
				},
				{
					"uid": "970292D4BCFB500EAB41ED6854CB01EA",
					"node_class": "K2Node_ExecutionSequence",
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
					},
					"pin_ids":
					{
						"execute": "4C9C7C7A42CF8AC596979D833F3379D7",
						"then_0": "D0D3D43D48ADDB8775BDA581E475EAB5",
						"then_1": "4DB08BE544319DE084D62A91A5A99D21",
						"then_2": "6EC65B1C43E67C27D26F899D17D36B77",
						"then_3": "93F11FA9474E68F401AA5DB1459E4E60"
					}
				},
				{
					"uid": "C491FBE241B25C2F41B8C6A2DD7E715A",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -2464,
					"pos_y": -1120,
					"node_guid": "C491FBE241B25C2F41B8C6A2DD7E715A",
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
						"Condition": "62F76BCF434B9AD968DFC9821AAF2092",
						"True": "ADB8EED94F9B045C9E65C18D34D3F8BE",
						"False": "67B46C4E4B4440CE5813A7ACEE0401AC"
					}
				},
				{
					"uid": "EE232D0230B35588B9DE198B93EA1AAE",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1152,
					"pos_y": -1168,
					"node_guid": "EE232D0230B35588B9DE198B93EA1AAE",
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
						"self": "058EDBE0440C7BF1625948A4FAEC6A30",
						"X Axis": "3CB442EB4EE2D1CF3C41A89B1E87046D",
						"Y Axis": "32398CA4474F1F35E7C7D5AF29ED0627"
					}
				},
				{
					"uid": "997BB34B47B05D63DD84FEBE9AC56559",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -2464,
					"pos_y": -880,
					"node_guid": "997BB34B47B05D63DD84FEBE9AC56559",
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
						"Condition": "BE6009574C70B6AF7FD1D2AD2BD1EB35",
						"True": "ADB8EED94F9B045C9E65C18D34D3F8BE",
						"False": "52A455BE49C9A72CE88296A9B6E203A0"
					}
				},
				{
					"uid": "838311B9B47A5CCEA58B1B2149E88AB9",
					"node_class": "K2Node_CallFunction",
					"pos_x": 384,
					"pos_y": -944,
					"node_guid": "838311B9B47A5CCEA58B1B2149E88AB9",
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
						"execute": "0C6660F6418CA3D516591E9DF136DDA8",
						"then": "AF4B2A744BCD6E888306F2BD1D1D2593",
						"self": "E98868C046EDD67A356341B2FA7BAD1E",
						"X Axis": "33BEDAA942AC1034445EF18461118ED9",
						"Y Axis": "86D2954E499FFFF6D314E4A431E66AFC"
					}
				},
				{
					"uid": "56F1E04CFD8951DFA2E514453FF44BBB",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 384,
					"pos_y": -720,
					"node_guid": "56F1E04CFD8951DFA2E514453FF44BBB",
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
						"execute": "C83757D6464B9BCE4BE62BB3C309502D",
						"Condition": "9606B3CF43C05A94E461798967DCE322",
						"True": "AAC9B4E8421D77AE87F10794055FAEAD",
						"False": "4E7DC334442925941CF1C0A989C6F67E"
					}
				},
				{
					"uid": "7AE36E837BD7557D9877A2A46630ADBC",
					"node_class": "K2Node_CallFunction",
					"pos_x": 384,
					"pos_y": -496,
					"node_guid": "7AE36E837BD7557D9877A2A46630ADBC",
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
						"execute": "A96F18FA4184550ED973B6A574032AA1",
						"then": "344D0BBD4B8ECEFA69C1D7A4E169774C",
						"self": "E7FCEB43476FA6B12ACBB59EAE2DA96F",
						"X Axis": "8DBBFB9F46CDF84DA231A7A1DC763A17",
						"Y Axis": "D72839094BDF4909FC63E882AFADB9D9"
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
					"node_class": "K2Node_CallFunction",
					"pos_x": 1920,
					"pos_y": -944,
					"node_guid": "601CBD98042C5E8D89BF1570D4A39431",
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
						"X Axis": "E226D5E24AA52424C2C5BEB3C0054849",
						"Y Axis": "B5F6244F4DAE9EF16E591B8205BD2BD9"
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
					"uid": "AD92A2988AE1586B82AD38BAA12F4E51",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1152,
					"pos_y": -944,
					"node_guid": "AD92A2988AE1586B82AD38BAA12F4E51",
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
						"self": "CA281630442EB3549146A286D7E494C2",
						"X Axis": "47CE6FF844571EDEB9F2DF8A19E57729",
						"Y Axis": "EBF706FA45E3AFBB8C04559759CD7A76"
					}
				},
				{
					"uid": "8E684EECCAEB5A588DEEA4B52C79EB58",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 1152,
					"pos_y": -720,
					"node_guid": "8E684EECCAEB5A588DEEA4B52C79EB58",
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
						"A": "7FCB225745441991C072D2A458CACF05",
						"B": "75DF3A604C87457EC0B28AA5A871A40E",
						"ReturnValue": "E609C0644F3838D58746349393DCAEA0"
					}
				},
				{
					"uid": "0C16A0DC49A5E2FDCEB07FB4EE64AFC2",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "0C16A0DC49A5E2FDCEB07FB4EE64AFC2",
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
						"A": "DCC2996043875D9D417755A37C8558CE",
						"B": "217058C247ADD77754E1409B14A80B88",
						"ReturnValue": "885E47B84D1094DE61E1A7B218CB5BD1",
						"ErrorTolerance": "8026F00A4D726E49E3C26F81B1BFD8BF"
					}
				},
				{
					"uid": "7E7F8D4844326E1CA688F4B386586C94",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "7E7F8D4844326E1CA688F4B386586C94",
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
						"A": "C28BEE9247FE56413AE5169DC4830009",
						"B": "824E0B7F4CDFAAA4850BFBB37F330BCE",
						"ReturnValue": "CC1BAE98425B382E154E98BA80C657E2"
					}
				},
				{
					"uid": "F2B9782448388BC90D46B5BAF7AC7329",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "F2B9782448388BC90D46B5BAF7AC7329",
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
						"execute": "BCEB8FAF4E93E72DD6F65EB382105491",
						"Condition": "31FB2BD94B81116F5316009726BD29D8",
						"True": "05A70724428FAB5B9BFCBD8326C51222",
						"False": "CACBBF1040B8B178FF6FE19ACEE27849"
					}
				},
				{
					"uid": "DEDC79745C1D549CAB4681EDAC161DEB",
					"node_class": "K2Node_VariableSet",
					"pos_x": 1152,
					"pos_y": -496,
					"node_guid": "DEDC79745C1D549CAB4681EDAC161DEB",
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
						"execute": "AD3EBDE54AB265B5BC094D9B40655EFF",
						"then": "306CA4AD400646DF7605FB95BDEBB435",
						"FaceCameraPulseElapsed": "ED762D85408307D318B0A7B6AECD0D30",
						"Output_Get": "EF20B13142EA00C9F1D7A6A38B52C8AB",
						"self": "EBEF70844A4DBD486905C689100E02AE"
					}
				},
				{
					"uid": "B894633929665F7F84442BB90FAB3237",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 1152,
					"pos_y": -272,
					"node_guid": "B894633929665F7F84442BB90FAB3237",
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
						"execute": "A8DB42C64A3BCD4A59BC80AE73C3BA3B",
						"Condition": "089A691D443EBED22F34F59498714830",
						"True": "DA25C2014BB88B1D3F77AB8CE56D5818",
						"False": "9884173B48509F9E3D3B7281DDD88605"
					}
				},
				{
					"uid": "0FEA78F2C6DE55449CC8E3041E3D77F1",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -1392,
					"node_guid": "0FEA78F2C6DE55449CC8E3041E3D77F1",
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
						"execute": "C1E963D84DD0ADB248CF8B95A9DF7B9A",
						"then": "E11EE0C64FE356AA787B2684FC0E167A",
						"self": "3104EB714DC2C24304369EAC6BC872F9",
						"WorldContextObject": "5F219E1D4EE285E085BAE7AAA4808B60",
						"InString": "292E0DD24C89C132405A30A767DCDF30",
						"bPrintToScreen": "28B0F92A49C4B8423FD889AEFFF3EB4C",
						"bPrintToLog": "FEDED6BD4CCB504DBD1282B0DB6DECD3",
						"TextColor": "6A2C12C5485412DA6468A2BF32E204FB",
						"Duration": "382AF2694E266155971335AAB0E01CFC",
						"Key": "C80BCEDD4F54B1CAAF3874B17863ED7A"
					}
				},
				{
					"uid": "1873E349D96B515EBB20798A20680717",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 1536,
					"pos_y": -1168,
					"node_guid": "1873E349D96B515EBB20798A20680717",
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
						"execute": "A9C9CA4D4BBAF45283650896D04C005F",
						"Condition": "4EAD2C6F4FCB7A60AE86E0A11968B2A6",
						"True": "5D8E865D42730F4B586D21949115068B",
						"False": "2FF7F5CB4CB1B0910CDDBEADBF262112"
					}
				},
				{
					"uid": "E4479D62A7BF5F8AB1AEC54DD88FA2C5",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -944,
					"node_guid": "E4479D62A7BF5F8AB1AEC54DD88FA2C5",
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
					"uid": "56B1A0064562586F928B6E39E4664838",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -272,
					"node_guid": "56B1A0064562586F928B6E39E4664838",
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
						"ReturnValue": "636728ED423DBD6FC3BD5898E1E94569"
					}
				},
				{
					"uid": "26382E4E80085BEEA9297E7D2483F6CB",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1920,
					"pos_y": -1168,
					"node_guid": "26382E4E80085BEEA9297E7D2483F6CB",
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
						"ReturnValue": "2C46FACC4F3A7C01C00476BE03839DBB"
					}
				},
				{
					"uid": "8984B17955445903835FDBA989A9D47D",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -496,
					"node_guid": "8984B17955445903835FDBA989A9D47D",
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
						"ReturnValue": "35F1EE184F6B364061C88DA220FDF939"
					}
				},
				{
					"uid": "42BDE8D4A57756CA8355DC4DD32D7EC8",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1920,
					"pos_y": -1392,
					"node_guid": "42BDE8D4A57756CA8355DC4DD32D7EC8",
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
						"execute": "16603D3F4141454442D9F59B9D204E5D",
						"then": "6C159E5D40993AC21E33C6BA3342F68E",
						"self": "C4A4DB7647B5FD1032DC7BA649D53125",
						"Val": "6356E78545864488185D86998A2C32FD"
					}
				},
				{
					"uid": "4CD4A33E28565F2AB9753CD02AC969B6",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1920,
					"pos_y": -720,
					"node_guid": "4CD4A33E28565F2AB9753CD02AC969B6",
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
						"ReturnValue": "21B75438469A708AB93EC3A7C7AA7DF6"
					}
				},
				{
					"uid": "396444A64783755269B59884DB4DA08C",
					"node_class": "K2Node_CallFunction",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "396444A64783755269B59884DB4DA08C",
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
						"ReturnValue": "8325876C4540396DD97C0692400D491E",
						"ReturnValue_Roll": "682C925444D910196056589785E12645",
						"ReturnValue_Pitch": "2F33ED3941794EFD2568B3AD3BB35BB7",
						"ReturnValue_Yaw": "E83E210B402AA4A0A285D5995EE1638C"
					}
				},
				{
					"uid": "318D920D4673092AB63D9A94F4043E75",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "318D920D4673092AB63D9A94F4043E75",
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
						"A": "742F9B1D4B1065DEAC9925B70A35269D",
						"B": "B2B0CE424EB0B5CF426FFAB9A752B6FE",
						"ReturnValue": "144AB5BD466C5CF93B6816A7C062DEFD"
					}
				},
				{
					"uid": "E044B2F5B9BA55D287065FF1A16EE247",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2304,
					"pos_y": -1216,
					"node_guid": "E044B2F5B9BA55D287065FF1A16EE247",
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
						"execute": "D83664854F5140E0763B0596E8C24D1B",
						"then": "24B01378450F0BD8583F92AAE3FF0027",
						"self": "37E09CF1477FB3307C00449D9E0492D1",
						"NewRotation": "80C62A044D3AD842CA2CE09406D8068D",
						"NewRotation_Roll": "8AF740474889A2E84E518C890107604D",
						"NewRotation_Pitch": "EE121CF64DA6183314955490CEA630C0",
						"NewRotation_Yaw": "EF84C8714C13BA9D50F5399352942A81"
					}
				},
				{
					"uid": "4A4151E0004453718950465AC5AFF7EC",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2304,
					"pos_y": -992,
					"node_guid": "4A4151E0004453718950465AC5AFF7EC",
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
						"execute": "6CB3FA40465081C19D7BA38741185699",
						"then": "FACBAA014699ED663719779FD94137AE",
						"FaceCameraPulseActive": "5952115D471CD42D478A568CF79FA32D",
						"Output_Get": "31FFE9094C26E9A714DC718DF16AD739",
						"self": "AB9E4CD04883B1120F26D4B6F5022CE8"
					}
				},
				{
					"uid": "E51760CD22D052C4BDCD7976CAD4EEB4",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2304,
					"pos_y": -768,
					"node_guid": "E51760CD22D052C4BDCD7976CAD4EEB4",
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
						"execute": "900AAD784ACA9E431A8A33854B658B16",
						"then": "9B05CC89499909C285DC199AEBE0DCEE",
						"FaceCameraPulseElapsed": "AB152BAC4F2F7E17BC127CA7648E4AF3",
						"Output_Get": "E3204DEA48F17F2C47247D96ADE0F4B4",
						"self": "CC8561E9497DD4F7A5DEB08AC0988747"
					}
				},
				{
					"uid": "8755BE8AA7E7581C83E562D6B67402C5",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2688,
					"pos_y": -1888,
					"node_guid": "8755BE8AA7E7581C83E562D6B67402C5",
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
						"execute": "C8B72A524A9462505488428BE7A43A61",
						"then": "A93561FB41293189CD914DB9C10369C7",
						"FaceCameraPulseActive": "3E2D0654460F5E6F859E3AB112D41EEA",
						"Output_Get": "B0C0EB574734AC4B7ACD4DB9D7053497",
						"self": "E0799D0041FB18D6A1866CB0DF39378F"
					}
				},
				{
					"uid": "FCF928F5C12954FD984610BFDC33385F",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -1664,
					"node_guid": "FCF928F5C12954FD984610BFDC33385F",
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
						"FaceCameraPulseActive": "F7EAB3294EDED046AED8F99A3ED3B306",
						"self": "DDA0EA1E4A3EC6E3A06557BD6B186443"
					}
				},
				{
					"uid": "CC75B63132405C978432BB9D10A2704A",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -1440,
					"node_guid": "CC75B63132405C978432BB9D10A2704A",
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
						"FaceCameraPulseElapsed": "76D7F19247EAC2F8971F029E7C461B83",
						"self": "938119E24BBB77F73D7A489108D14FC2"
					}
				},
				{
					"uid": "D6D3BB8C69A05E0AB95FE051029522D1",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -1216,
					"node_guid": "D6D3BB8C69A05E0AB95FE051029522D1",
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
						"CharacterMovement": "DB88F2D04C100B798F5B7EBD05E64758",
						"self": "209F809541C24B665551BCA6E68317A5"
					}
				},
				{
					"uid": "02F5F5412D81589F88E7B932DFC01F56",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -992,
					"node_guid": "02F5F5412D81589F88E7B932DFC01F56",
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
						"Mesh": "3D81F6A844F502598F48EC9BF70B4FD3",
						"self": "0D5BAA3A452ECB752FFA589AA264F88E"
					}
				},
				{
					"uid": "84488778144D5C329001BE03D55A29AC",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -3200,
					"pos_y": -1760,
					"node_guid": "84488778144D5C329001BE03D55A29AC",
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
						"Triggered": "E4CC27AF48B4C4E15C02EB817DDDA359",
						"Started": "E2441BE54057FC3B5986AA80F0E6177F",
						"Ongoing": "389F2EAD42394D1AF513B38D1E225D33",
						"Canceled": "81F3E8DC478EF3336ECC59A9C4D9B4C4",
						"Completed": "C851B6694AF1C88D2DC018A1B1993F3C",
						"ActionValue": "9F602E654342A6823E2FFC9D040E4B6B",
						"ElapsedSeconds": "BBB2B25D47BCBD72E2D4DBB96207787E",
						"TriggeredSeconds": "125D08EA4E3F66ED56DB5B97375CAB7C",
						"InputAction": "ECCB645F4BB4439ABBD4C384EE1950F4"
					}
				},
				{
					"uid": "153F5AB311685D5D9025A880C6FD79AF",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -3200,
					"pos_y": -1536,
					"node_guid": "153F5AB311685D5D9025A880C6FD79AF",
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
						"Triggered": "8D37AE6345BE4FB4261F988F77C6AFE9",
						"Started": "9C74A92B4E729607ED7702AEAF980932",
						"Ongoing": "B5BB0C724E19DB04389FE1AEFC4D1FFA",
						"Canceled": "EE548BCB4B6FBE0D79185F98EBB45904",
						"Completed": "7B76D40E4EC5F445A0288DB176F69948",
						"ActionValue": "F35DD0D74AF476FB4C5808ACAB965C09",
						"ElapsedSeconds": "9A5345154356D53C00431C8105A06F53",
						"TriggeredSeconds": "7A40590A4698CAD766FA52BA800EAF4C",
						"InputAction": "3239C1CC46DED50EAAC7CEB7D93A061A"
					}
				},
				{
					"uid": "6629CC9E8AB95160A35E32F108E9ECCC",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -3200,
					"pos_y": -1312,
					"node_guid": "6629CC9E8AB95160A35E32F108E9ECCC",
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
						"Triggered": "0366CD2B456012E50445F5A02C28568A",
						"Started": "5DE5E2414D4B613F44F197AFE894778D",
						"Ongoing": "96E3D9DA412F1B74B995ECA71D7F780C",
						"Canceled": "5FC7440646A97B644C19C8A58E5C4075",
						"Completed": "F2E0C77044904269825ED58E11E7E558",
						"ActionValue": "D6B9F5D444782905F36E29955D9EA73A",
						"ElapsedSeconds": "4D70993046455C63D06CF88C22C856D4",
						"TriggeredSeconds": "7A1B8BDC443FAD1EBEC5D3A7560602F5",
						"InputAction": "B7FC3EC34418407A85218A9A8E9ACBD7"
					}
				},
				{
					"uid": "C8E1C873D0BA57BE90B073B86D6A6A6D",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 2688,
					"pos_y": -768,
					"node_guid": "C8E1C873D0BA57BE90B073B86D6A6A6D",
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
						"execute": "99AB9B3E4E2F5BBAF3329486DCD03DE9",
						"then_0": "81C2C4A7468A9DEDD6A4BF99BA0E0F9C",
						"then_1": "0E8E724A4C8B1BD7856DE89781A7DB27"
					}
				},
				{
					"uid": "82FA855541EC5ECF9B0117D07A22A528",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -1888,
					"node_guid": "82FA855541EC5ECF9B0117D07A22A528",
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
						"execute": "C7598AF5484918F972D6D690DA8A76C6",
						"then": "9CC64B764676233B854A1CBF8C52299C",
						"self": "84FA465549811DA55A71F4A86A32D3BC",
						"WorldContextObject": "1743EAB2404B3C9E9DEE409B2BB00743",
						"InString": "8067BC6B424D23BDE87197A5719A477D",
						"bPrintToScreen": "A3F69C1A4F97DF60150F85BA249284A5",
						"bPrintToLog": "E24542484CADB09DE0D3488E36657884",
						"TextColor": "BBA33A634AEC546F2323E4BD3EA4AD54",
						"Duration": "9D12BD9643C8FE129C2C38A5C5A8D629",
						"Key": "A553F69147CBA74B4CF6EC991E65FC58"
					}
				},
				{
					"uid": "83D070E3D6D3539983F9722F6C3441A4",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3072,
					"pos_y": -1888,
					"node_guid": "83D070E3D6D3539983F9722F6C3441A4",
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
						"execute": "EF3439234501B0B5D5698E9E1B9E4055",
						"then_0": "FBA6BA0E45CA48A41C4FB09CAD4B3E0B",
						"then_1": "7E902D4543DF5B8C2ED4C6808EFBA29D"
					}
				},
				{
					"uid": "8F9E9BC137E7526BA24EF37C01BF4D46",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -1664,
					"node_guid": "8F9E9BC137E7526BA24EF37C01BF4D46",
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
						"execute": "6AB222D2422D94CD99F966AB6213A5C0",
						"then": "EF181A4F4FE4421B1158E298772474CE",
						"self": "C0081038405D1A4454F6AF9611539C0D",
						"WorldContextObject": "39BAB951403F992DF659C18AE8B7074D",
						"InString": "8D17369248F39688B621219BBA242583",
						"bPrintToScreen": "6DCFA514497DB2639916E4A91B1ABDE2",
						"bPrintToLog": "3DCCF8D24FAD66B10B67A5AD0D49EE1A",
						"TextColor": "228E99A545C9DA2A866973A878982F71",
						"Duration": "658C45C1462A7E8CDE04969ABCB4CBAD",
						"Key": "FE96B25549B9329301674B832468E902"
					}
				},
				{
					"uid": "C43FF6C7CBB05AB1B37F160B95888335",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3072,
					"pos_y": -1664,
					"node_guid": "C43FF6C7CBB05AB1B37F160B95888335",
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
						"execute": "F6B58B394ACB3FE4BB9520AE38E1C215",
						"then_0": "75DE6ED04A472D9EEE35549364CE5AC1",
						"then_1": "2C843384467D2428882923995E02AEEE"
					}
				},
				{
					"uid": "E6E57CD75C1A5E288AFDCBA2DFE1CA7B",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -1440,
					"node_guid": "E6E57CD75C1A5E288AFDCBA2DFE1CA7B",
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
						"execute": "FB73566B41ECFD615AEE1ABD934F8C58",
						"then": "4E1A454449671896C2C311B22B6A7866",
						"self": "3063696C4AD2447343058BA05B65C494",
						"WorldContextObject": "BB22D7E548AE69A0494E2C90C4FA7FF4",
						"InString": "367F226E48873DD0B75B41A82B951814",
						"bPrintToScreen": "8C874AB94B56A792343D9DB7F3BDEF6F",
						"bPrintToLog": "736D3E5140248EE61448DE936C473844",
						"TextColor": "0F7CFECA456582ED7E0D4F88B784DA02",
						"Duration": "F8E59CC14008C906ACA7C4934BBF058D",
						"Key": "288710894F67EBA8C6C72B9DE0CA64E0"
					}
				},
				{
					"uid": "0D51FE1F648553819FE46E448575AED7",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3072,
					"pos_y": -1440,
					"node_guid": "0D51FE1F648553819FE46E448575AED7",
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
						"execute": "CA3EE6B847B840FC955D44916811C6E9",
						"then_0": "773BCEDE4798BE54EEEFEBA6A4F8DF96",
						"then_1": "02AAC28D428AB7E17B53819E260430A3"
					}
				},
				{
					"uid": "236B30C9004755C89E1F05DC90B8D7E0",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -1216,
					"node_guid": "236B30C9004755C89E1F05DC90B8D7E0",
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
						"execute": "9D0F725340FDD27A1D0507BB9696616C",
						"then": "1453A6804696AEB6D37B66B46809E23B",
						"self": "5481F03441915A307A5EE7833FBFB6C5",
						"WorldContextObject": "E3FE727E45B77599E50272AA788F5EEB",
						"InString": "B02026E14398A082DB6120BF1E27CE54",
						"bPrintToScreen": "ED7B6E5048C6D2D126661CA3E6DC7DE6",
						"bPrintToLog": "777DFF784017CED813C9F599C0C4F38A",
						"TextColor": "A6E58485405342D57B840DA360836CEA",
						"Duration": "C420F62D44F4692448B971A8B0A8156C",
						"Key": "55247BAD42EA38CE9BD364B1E1201346"
					}
				},
				{
					"uid": "7DC62DEE2CCE509D908B939ADC67D422",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3072,
					"pos_y": -1216,
					"node_guid": "7DC62DEE2CCE509D908B939ADC67D422",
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
						"execute": "A354D9BC4D23EA4D90F143A42A49B0A1",
						"then_0": "D6EBE5CD400197E05C6CF09DE7B5CB4E",
						"then_1": "1BFE31394A153BF57D0CCFACB45EF338"
					}
				},
				{
					"uid": "9909972A8393509AAB42035947468E03",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -992,
					"node_guid": "9909972A8393509AAB42035947468E03",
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
						"execute": "3726B6B1435441D61315B5A371D7088F",
						"then": "6000112245B80D02FEF19692343D9ADA",
						"self": "CDE6698E4259F47615B2AE8B83DF2E49",
						"WorldContextObject": "904C27314D8F50B921F28DB0BDCF685A",
						"InString": "3BF575934FBDA5FB0977C6A50B41C473",
						"bPrintToScreen": "CA823E174EF6BAF6F9FA04A5A029CE30",
						"bPrintToLog": "3AC9D4AA4B9EE13D101780AE70F4528E",
						"TextColor": "3FB7C1034CAAAA165B0E539B9F16C46B",
						"Duration": "C038560A43059B73A325949146C9C1F3",
						"Key": "125C36A840FD78CFC6E3C89A83C29A10"
					}
				},
				{
					"uid": "E9C6B6E35FC0595DBCEE895AFA8C577C",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3072,
					"pos_y": -992,
					"node_guid": "E9C6B6E35FC0595DBCEE895AFA8C577C",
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
						"execute": "13723A704FFDEBB401E01F87506F1514",
						"then": "BB2B25AD4AE9B2665CFF028F94F4DB64",
						"SprintHeld": "DBA4C8D4403683EE175EA9AF16011483",
						"Output_Get": "79BB1D924780F7D588638BBF1E21F675",
						"self": "DA18427F4EFE80A64E5018973CB9A72F"
					}
				},
				{
					"uid": "83F42513ED3A5326A849BF77E32A7BE1",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3072,
					"pos_y": -768,
					"node_guid": "83F42513ED3A5326A849BF77E32A7BE1",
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
						"execute": "C58A3EF94ED865609DAA8E8F04372796",
						"then": "D9DB24B9417E5FBB24B466BB2B3AB134",
						"SprintHeld": "5768377248553AE94D4F79A469D3878B",
						"Output_Get": "6432F29649DBA7C7B5723F979CB874DB",
						"self": "E157E4BC48AC287391E1E1BFB98B4466"
					}
				},
				{
					"uid": "C0D6B99C01BB513D9F31A767C7CDEE3F",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3456,
					"pos_y": -1888,
					"node_guid": "C0D6B99C01BB513D9F31A767C7CDEE3F",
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
						"SprintHeld": "FE1B421248E50B7BD372F49653AAA007",
						"self": "D97794FC446AE8C98A6165868B0972B8"
					}
				},
				{
					"uid": "FB7257AC0485504DA46FF0BE5B03CD01",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -1664,
					"node_guid": "FB7257AC0485504DA46FF0BE5B03CD01",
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
						"execute": "E753D96144636411773402AB79837D19",
						"then": "DF6437544726311615E679A9292681C5",
						"WalkHeld": "67498C7145D5BF74470FBD9CC87DB089",
						"Output_Get": "1EB535F54662F6EE5E9DF4AA6A0A99A0",
						"self": "E41C81E641976B7672BA84A1335C7F80"
					}
				},
				{
					"uid": "4519F5FD162E5C8297BDF437C802F862",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -1440,
					"node_guid": "4519F5FD162E5C8297BDF437C802F862",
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
						"execute": "6C8DE38F4C92E0D3D5D7BE93465FEE88",
						"then": "D89B61FA4AD99293AB994EA0C3E258FC",
						"WalkHeld": "BF250AF24EED8333A45532911FB8637E",
						"Output_Get": "CE54E5E8475C5B4E5D0C22820EF87333",
						"self": "6E62D8A84C9078E4BF2E54B11617AFE1"
					}
				},
				{
					"uid": "04BD3F07320651B7A400E0E860E5C5D6",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3456,
					"pos_y": -1216,
					"node_guid": "04BD3F07320651B7A400E0E860E5C5D6",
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
						"WalkHeld": "90258AD44BA16D9275143F8E3B68D872",
						"self": "AE0CD09A45176294969FFAA3D8A00227"
					}
				},
				{
					"uid": "7ACFA9C17D1F509EB025FC2BE1F12972",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -992,
					"node_guid": "7ACFA9C17D1F509EB025FC2BE1F12972",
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
						"execute": "89B38C45497D8ED737CB76BB0E292F2A",
						"then": "A9D2639541CD619802A577947AC78ED4",
						"MoveForwardAxis": "A0B982084DFAE84D110EEF8FBB585AA4",
						"Output_Get": "395BED414183F9625BC12799D4D6A5DD",
						"self": "A27A17CD4F38054A8C82E4A5F7DBA332"
					}
				},
				{
					"uid": "932FEA2FBFE659E8B6132F42B2201B55",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -768,
					"node_guid": "932FEA2FBFE659E8B6132F42B2201B55",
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
						"execute": "EFB064F54DF0A2B92350F7BD834CA9CC",
						"then": "4CD4350D49F4CF5057D9FD926C704AA4",
						"MoveForwardAxis": "50A7EF72488D67142161D5A0230D0D5E",
						"Output_Get": "147C67A64631126BFC3112A791B01C03",
						"self": "D529296B448C78E31C4B29BC91ED480B"
					}
				},
				{
					"uid": "C50140DE66FC57AB939B9E02E01E5A3D",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3840,
					"pos_y": -1888,
					"node_guid": "C50140DE66FC57AB939B9E02E01E5A3D",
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
						"execute": "C901FDD847D1D3F9354D83ABFB43CC85",
						"then": "86CF8B6B425D922277097CAB912CDACE",
						"MoveForwardAxis": "FD6B8A2343291D9E5A8BBBB82507336F",
						"Output_Get": "6CC2BFC74912B0E9872E3CAF41965F1D",
						"self": "93A759F643AD1860118B1B85C385C961"
					}
				},
				{
					"uid": "3F13F38D84475A4BAB87301AC5082370",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3840,
					"pos_y": -1664,
					"node_guid": "3F13F38D84475A4BAB87301AC5082370",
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
						"MoveForwardAxis": "4E830E464BF96E62272C1E8F7CCBAAE5",
						"self": "55B5E316478C6E0C5DA6E5B4F073EC57"
					}
				},
				{
					"uid": "852E5A7D7EFC534EB85344F70F89BFC5",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3840,
					"pos_y": -1440,
					"node_guid": "852E5A7D7EFC534EB85344F70F89BFC5",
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
						"execute": "2F59C8EE4AC4D39EB030789EB6FA5D2D",
						"then_0": "92765BEF43E6DFE19A8FC490DF3189AE",
						"then_1": "9F261D234F9CB4E868D48C8EAC39EE41"
					}
				},
				{
					"uid": "02D89F028E3A55A3A9E8801D82D47880",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1456,
					"pos_y": -1600,
					"node_guid": "02D89F028E3A55A3A9E8801D82D47880",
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
						"execute": "DF78EB0D49927401F68CD395D49B8572",
						"then": "B24695A5466DB9CA1F94C2B002F67910",
						"self": "1443165A4BF9AB49361EAA8EECD3F18C",
						"WorldContextObject": "9687C53E43349FDAB9280D9C2855FD26",
						"InString": "D27FA4C84C8930F766FCFAAF4E2DB809",
						"bPrintToScreen": "1C7D77BC44FEFEE9EE0EA191F620F5F9",
						"bPrintToLog": "BB86AD9E4B55C1A5F4ABDCA4D3F960B1",
						"TextColor": "CC7222DB4D5D1F066D3CD79926257280",
						"Duration": "DC4B0E5A4C0EFE9F3E6017842AF9CF7A",
						"Key": "79938F434CDF7B96FBDCBD9D27DC7C99"
					}
				},
				{
					"uid": "2F3842D2167F5269B625390957274FCC",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3840,
					"pos_y": -1216,
					"node_guid": "2F3842D2167F5269B625390957274FCC",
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
						"execute": "3C0D4ED44BFBDF544F45C0A2BD860177",
						"then_0": "D770D66641F0E1F4253953AA4C264595",
						"then_1": "1F9D8A824AE2F679D5701BABDACD3473"
					}
				},
				{
					"uid": "97FF3D3460695574AC86B0D4E5912D18",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1456,
					"pos_y": -1232,
					"node_guid": "97FF3D3460695574AC86B0D4E5912D18",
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
						"execute": "C92F5164482AD8C2795AD0BB52D2388B",
						"then": "915C697149CEB08F6E4D9687814E49EA",
						"self": "BBB3C72D4456C34CB974418D54522381",
						"WorldContextObject": "6E96EF3644AA4C04D5A849B4098733D6",
						"InString": "488DC1124F76E9038F28E2AC105EC324",
						"bPrintToScreen": "4F1E11AE44B51CB19E2813BCDD748598",
						"bPrintToLog": "E47F7FF648F6F72252BDAAB87CB953B0",
						"TextColor": "D9C864214B2A0C49E86D16B44E7D0831",
						"Duration": "B77E68184D2B8FD130D789B6B503ECF9",
						"Key": "4E3D35D9453BEE781BA9B6B83ED246CA"
					}
				},
				{
					"uid": "47BBE344702C5E92965FACA9220E90DD",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3840,
					"pos_y": -992,
					"node_guid": "47BBE344702C5E92965FACA9220E90DD",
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
						"execute": "1D2A99284A0AACCD26DF6A9230721020",
						"then_0": "AF4D4B2249B7B7ABC0FE76A47CAC32B6",
						"then_1": "BD0149BA4EB3798BB9FF58A279E82590"
					}
				},
				{
					"uid": "B48B10366B3A558681AF8A448DF8A5DB",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2368,
					"pos_y": -1520,
					"node_guid": "B48B10366B3A558681AF8A448DF8A5DB",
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
						"execute": "58F003DB4E01FF53BADDA6B0B2A2355E",
						"then": "1DF8730149676BAFEA154EAA289ABC28",
						"self": "73905CE64F89EA70424235B592DF8545",
						"WorldContextObject": "3DDD877540760380290B07B4529DA538",
						"InString": "54E8B99040F85D57EF086DBB92F71519",
						"bPrintToScreen": "74CF6D6E455A9E4079EE3F93B1C0512D",
						"bPrintToLog": "06A4D4F34A861C1ED6C95A89CA5AD31F",
						"TextColor": "47C00AC74906C2CA8E7AC09F480C9DB4",
						"Duration": "FAB56B94477540A1FA573FACE46AA789",
						"Key": "F06889314FF3B46857A92792375E652E"
					}
				},
				{
					"uid": "27BD03EFB07C5D86AAB580D2118D2792",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3840,
					"pos_y": -768,
					"node_guid": "27BD03EFB07C5D86AAB580D2118D2792",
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
						"execute": "8BBB20824D16413D4AE6DEBF8A2F3EF7",
						"then_0": "A852C43E43C3D951658070B990EE2C96",
						"then_1": "C88939844ABB2B08009247A3EAFC2E4A"
					}
				},
				{
					"uid": "19EFE9C46F8A5262A0DCB92B4865642F",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2368,
					"pos_y": -1008,
					"node_guid": "19EFE9C46F8A5262A0DCB92B4865642F",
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
						"execute": "395E9CF84948903AC0C3319E9D9B9250",
						"then": "CA0CA79F454C29D558AB5F87B0552A29",
						"self": "1EEF57F340F9F3D7892981B95CB86220",
						"WorldContextObject": "F60C1FB64B54BA6AD25A539CD082DCEE",
						"InString": "D3E8C0E54385C4160A62E5B0DC0CEC29",
						"bPrintToScreen": "E3068529453330B1E7C9BAA02F3F325B",
						"bPrintToLog": "266121014F22962C4CFA5EA3C4415D4B",
						"TextColor": "62B84FCF43C946F44DFEF68A04692FCB",
						"Duration": "5E5C092A45C09A8DA4EFA6A73687CEFB",
						"Key": "64067073496D10C123E4D1BDD714E61F"
					}
				},
				{
					"uid": "725BEB4E45075ABEB87E9916826F4E4E",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 4224,
					"pos_y": -1888,
					"node_guid": "725BEB4E45075ABEB87E9916826F4E4E",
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
						"A": "5E938CBF4085099858047A855D7F7B0B",
						"B": "704D0EBE4B6B2D3BC7D4DA8BA0ED20F7",
						"ReturnValue": "E5C3DDBE4B1A0CE027179B8FF2267D7A",
						"ErrorTolerance": "221E787F42C2123D22387A9FB2785CA7"
					}
				},
				{
					"uid": "9C058BD4FC1D5EF0AB434389AEE0F0CB",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 4224,
					"pos_y": -1664,
					"node_guid": "9C058BD4FC1D5EF0AB434389AEE0F0CB",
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
						"A": "07A26D8F433734F03BEB479C265128FF",
						"B": "39B1D70A4D8C58DC1AFE1DB34779E703",
						"ReturnValue": "C91332C64B4562109320989BF802FE2D",
						"ErrorTolerance": "621D8FC0425A42285F3285B05DF8C23F"
					}
				},
				{
					"uid": "579D1C44A797541A8F2A0E82A45FB874",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -1440,
					"node_guid": "579D1C44A797541A8F2A0E82A45FB874",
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
						"execute": "5928107E45C55998E91C30937CD3CD6C",
						"Condition": "110C3A21426412529D57B8996417941E",
						"True": "B6DD13574EECAE2EB0F068A9624E78A8",
						"False": "620E44D3470A1F3B0BF8AE9A5A962832"
					}
				},
				{
					"uid": "2004C9F3B73E5862BA63B92D08107607",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -1216,
					"node_guid": "2004C9F3B73E5862BA63B92D08107607",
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
						"execute": "874D7C064B19CFDB0564318D95E09DEB",
						"Condition": "855089A44A7594AACA4FE1AF0E6F84D7",
						"True": "D67CD875473980050A8840A13A8787CA",
						"False": "3BE49308437D13007C43DD90B1639BB6"
					}
				},
				{
					"uid": "21C833458B3951F3BF1FBE36B6906970",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -992,
					"node_guid": "21C833458B3951F3BF1FBE36B6906970",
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
						"execute": "90CFA2CC463991313C6170AB6BEF5FD6",
						"Condition": "9F5539E4410E52520B5653A1F93DFCF0",
						"True": "0D317C85401D77706D8542AF7183A641",
						"False": "AFBCC29440308CDBC89334978FDCB9CD"
					}
				},
				{
					"uid": "2CA388D4A4E45AA79B25873ED9B7C89B",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -768,
					"node_guid": "2CA388D4A4E45AA79B25873ED9B7C89B",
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
						"execute": "EA6C3D09465390AFC4FAC9A87757ED80",
						"Condition": "00AEDE194CBAB2B405FD87BA825875C2",
						"True": "DF7B879C4BA9ECBE8B457DAE69AC2E10",
						"False": "90882B874805A75D3B5F4AB222A092CB"
					}
				},
				{
					"uid": "A3C4D03A7849545783498E2C27A79C96",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4608,
					"pos_y": -1888,
					"node_guid": "A3C4D03A7849545783498E2C27A79C96",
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
						"execute": "5914D649449EEA3CC89CE3B17ECBBE52",
						"then": "1D27C9914F432BF47BEDE093E59FBF39",
						"MaxWalkSpeed": "5590684E4EADD3FE4C024DBD5FB1E8E6",
						"Output_Get": "886958334B08E994AE8F5FB872C03894",
						"self": "1FC20D4D4EBDF8CB0B95C9B10E9DCBB7"
					}
				},
				{
					"uid": "4D160D37D8725D38ACAC04A3C0E5F0CC",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4608,
					"pos_y": -1664,
					"node_guid": "4D160D37D8725D38ACAC04A3C0E5F0CC",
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
						"execute": "6F7B0C2B45437BBBC32E0CA6B73E2B0F",
						"then": "18566CC0418B856F47E935B97CF53899",
						"MaxWalkSpeed": "1993633B4BC41CEB8E7E759B26C34083",
						"Output_Get": "A145F1F84ED75AB2E4C2F48A47F1B873",
						"self": "A65204144CE5E56E8C047E8CC88ECA66"
					}
				},
				{
					"uid": "976898B0A2D25A6CAACECA1A557B7A78",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4608,
					"pos_y": -1440,
					"node_guid": "976898B0A2D25A6CAACECA1A557B7A78",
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
						"execute": "4106BDBA47660E54B5EA21AD828C2EFF",
						"then": "41A9A21545605A0A294201984D953105",
						"MaxWalkSpeed": "43139066405B389C55622A9F105D53C2",
						"Output_Get": "87D72A734E168DB654073F930F8090A2",
						"self": "0F35C5644A52FA6AE8C76EA38AF10D1C"
					}
				},
				{
					"uid": "277A93CABF885C1F8F7F16E409985747",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4608,
					"pos_y": -1216,
					"node_guid": "277A93CABF885C1F8F7F16E409985747",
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
						"execute": "DA4099DB4D85EEDB94331DAD9C714918",
						"Condition": "5C91771144DD534ADD3235AED76FD6BC",
						"True": "623C19464CEC525E37D1899D4B8C92CE",
						"False": "0EFAAA4D4A616C739DBE5B90C422DBD8"
					}
				},
				{
					"uid": "6ACBA4E64D5157F9BC959ED059454268",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4608,
					"pos_y": -992,
					"node_guid": "6ACBA4E64D5157F9BC959ED059454268",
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
						"execute": "C7A57BAE4A836C3EA0ADFBAC0FC700A6",
						"Condition": "7E3BB093480AD3F931CC679F0BBF617E",
						"True": "7AFEA4E645ED020594D54A9A5D9FA84F",
						"False": "D0B35D7049C20FBC1F9100A19409F011"
					}
				},
				{
					"uid": "AEFBF76BD3FF5976BF613E2C8AAFA170",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4608,
					"pos_y": -768,
					"node_guid": "AEFBF76BD3FF5976BF613E2C8AAFA170",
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
						"self": "0198D8CA4B0D220118B574990B7AF513",
						"ReturnValue": "B119F327424AEC3AC466EEBAC7BA927A"
					}
				},
				{
					"uid": "B6160D8ADFC95DAEBE9DAF4F6344DEBA",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4992,
					"pos_y": -1888,
					"node_guid": "B6160D8ADFC95DAEBE9DAF4F6344DEBA",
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
						"self": "9DCDCF31496C3D184D4906A88B2EE50F",
						"A": "676002144057D8D2CB31789936D385DC",
						"B": "7F4EB3D04A0B502A46142CA0A8186226",
						"ReturnValue": "428F37214F64B5B2824E3F98B8D51E11"
					}
				},
				{
					"uid": "9A763392A8BF5A79817D804054B14B47",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4992,
					"pos_y": -1664,
					"node_guid": "9A763392A8BF5A79817D804054B14B47",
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
						"self": "395784EA4A9E146C068D4190CBC95C3F",
						"ReturnValue": "02A090394D1B6B78574E128A0345D375"
					}
				},
				{
					"uid": "DA3F99AA1CEC5ED9B7822648DFDE638B",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 4992,
					"pos_y": -1440,
					"node_guid": "DA3F99AA1CEC5ED9B7822648DFDE638B",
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
						"A": "998098C54864588C08C775B265CB329F",
						"B": "51820F674F7C8FE987173F9CBF57D9DF",
						"ReturnValue": "25AF741A41C0503B8779368EAA24643B"
					}
				},
				{
					"uid": "9D4D9B00734754A090EF3020948725C8",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4992,
					"pos_y": -1216,
					"node_guid": "9D4D9B00734754A090EF3020948725C8",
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
						"execute": "47F1974F4781A5190D6695AEE4D12C0F",
						"then": "E07EE0D0478DD71AE4192AA696F911FB",
						"self": "F7E787164ACA235C20C3709DB13DCF2D",
						"NewLocation": "5B5FB9D54E421EADC751B08CA1528EE9",
						"bSweep": "D3B8D2574AD3C99127D50C8C9C65AA9E",
						"SweepHitResult": "3B47FD5E4B080D1CAE55769BB8DE968C",
						"bTeleport": "99901AAB4C50F22B799DB88C9ABF7034",
						"ReturnValue": "8FFCBEC644DF73908154A7A3DD3C99FE"
					}
				},
				{
					"uid": "FB1DC9441A415D5D9DEF458A8369EF63",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4992,
					"pos_y": -992,
					"node_guid": "FB1DC9441A415D5D9DEF458A8369EF63",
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
						"execute": "56B544D6404A1F2209E2069013789DDC",
						"then": "B502980F43E52DC1A8C3E6814A732ECA",
						"DashBlurElapsed": "7C2FB1E846500BAB292FCD9E4D331C9E",
						"Output_Get": "E1B61CAF4AE6B4E6ECE1D59DF21F7019",
						"self": "4073C68143E12813D95EB0AA4761314D"
					}
				},
				{
					"uid": "70654BF4B2FB5C0DA9EF5DC48AAE8D53",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4992,
					"pos_y": -768,
					"node_guid": "70654BF4B2FB5C0DA9EF5DC48AAE8D53",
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
						"execute": "77F2C4A84E79BE0962E304BF28C1C92F",
						"then": "B235B6F54B6F334D72345194C956BFAA",
						"DashBlurActive": "FCC566324A7D9D0CDD24AE8960628D1E",
						"Output_Get": "A6AF2166444C7035643026973F709498",
						"self": "03CF95984E12E901B7644AB777F4F3A3"
					}
				},
				{
					"uid": "EACEC56CE7CB579B8BE4BBF18726E823",
					"node_class": "K2Node_VariableSet",
					"pos_x": 5376,
					"pos_y": -1888,
					"node_guid": "EACEC56CE7CB579B8BE4BBF18726E823",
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
						"execute": "D7CB115147D1D794C48C379CCF13A346",
						"then": "61E5E95D4C51ABBE64FC32904484FB94",
						"PostProcessBlendWeight": "1C84F378434C322D8D3192830E56C1AE",
						"Output_Get": "242BC83E45AE0680373B4D9D215F3206",
						"self": "C893900D41CB1504B3D4EB8989C5D695"
					}
				},
				{
					"uid": "EEE4FCD1070F5AB9BE7ACC526B2FCE8A",
					"node_class": "K2Node_VariableGet",
					"pos_x": 5376,
					"pos_y": -1664,
					"node_guid": "EEE4FCD1070F5AB9BE7ACC526B2FCE8A",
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
						"DashBlurActive": "EA72D9AE49C7D77FD7A254A5D9DBCF99",
						"self": "81E8E81C43A7509909E39ABF98B26D65"
					}
				},
				{
					"uid": "9E2D553F7DDD5784A958A397432A9201",
					"node_class": "K2Node_VariableGet",
					"pos_x": 5376,
					"pos_y": -1440,
					"node_guid": "9E2D553F7DDD5784A958A397432A9201",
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
						"DashBlurElapsed": "83AC826B42F3AE2CBADD22AF6D9BD860",
						"self": "CE71FE11417177E62BB461B1CB9D8970"
					}
				},
				{
					"uid": "1244AA70D4545D9BB200761499C20614",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 5376,
					"pos_y": -1216,
					"node_guid": "1244AA70D4545D9BB200761499C20614",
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
						"execute": "CB6CC708494349181D900F9566060AE7",
						"Condition": "A18832724C9C767F2C206C8F8F48804E",
						"True": "600C0D43490B7945BDD0F7A7CB1980C3",
						"False": "27FFA3E441742EFAFB835FA45663793C"
					}
				},
				{
					"uid": "2AE4DC35AA1C5805B6F0F9C1DA5E89BF",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 5376,
					"pos_y": -992,
					"node_guid": "2AE4DC35AA1C5805B6F0F9C1DA5E89BF",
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
						"A": "A533AB094016D458781FC8BE8EE7B7C3",
						"B": "C171A69B406D75B31301E88444FDC75C",
						"ReturnValue": "6D2CD8BF4B469053E4BD2DB882395110"
					}
				},
				{
					"uid": "148BFDCE8CC3537FA8EF8D7B40AA5F49",
					"node_class": "K2Node_VariableSet",
					"pos_x": 5376,
					"pos_y": -768,
					"node_guid": "148BFDCE8CC3537FA8EF8D7B40AA5F49",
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
						"execute": "B722EFA14244057B9CF740B777D8629B",
						"then": "91E8B0644C588594CF4CCC9BC321BC8C",
						"DashBlurElapsed": "958CB3944EA3837FC92984BD2788B6FD",
						"Output_Get": "28603D7249B7C90318FA0FB31CED4E60",
						"self": "D1F0956D4FBA9B8FA7F5C193D6DAD044"
					}
				},
				{
					"uid": "E1E74DD212B652238D2B972E4DCF3309",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 5760,
					"pos_y": -1888,
					"node_guid": "E1E74DD212B652238D2B972E4DCF3309",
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
						"execute": "DA721DAD4EEBE70CC22ED499E4320274",
						"Condition": "4584A8084120DD302AA77DB854356160",
						"True": "EB55DB4C4D4677DE4F89A19C9E76D492",
						"False": "35EEA0DE4FC83E78FF763AA1EF351DAB"
					}
				},
				{
					"uid": "F41C1E25D3A6583698BBB062722A5E9B",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 5760,
					"pos_y": -1664,
					"node_guid": "F41C1E25D3A6583698BBB062722A5E9B",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Greater_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "0.35"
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
						"A": "7E3CF659465CF31FE31751ACB83EFC53",
						"B": "3F6D019D42667E3C7ECFC881C91DAE07",
						"ReturnValue": "46788E7845BAA679BD9B14A52E59AB59",
						"ErrorTolerance": "3AA30FC941B316759B93699FDCE33FC0"
					}
				},
				{
					"uid": "4D164A57F47E58738A7F58D9CA05ECA2",
					"node_class": "K2Node_VariableSet",
					"pos_x": 5760,
					"pos_y": -1440,
					"node_guid": "4D164A57F47E58738A7F58D9CA05ECA2",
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
						"execute": "96A6307B4C67EA5E3FF99DAC1355AB6F",
						"then": "B087692341BDAED2B2E8408FD7C21FAC",
						"PostProcessBlendWeight": "91249B7E462B52584389F69CCB41BF4A",
						"Output_Get": "FA595F34421EBA68F58D1BAC742BC1AB",
						"self": "27649A2F418718E28901EFAC5F12F983"
					}
				},
				{
					"uid": "45547FD86118559DB9A15260964E31AE",
					"node_class": "K2Node_VariableSet",
					"pos_x": 5760,
					"pos_y": -1216,
					"node_guid": "45547FD86118559DB9A15260964E31AE",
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
						"execute": "A7F8AC7843C5C028ACB82C9F2F8284D9",
						"then": "761413AD40EF4B14B4DD22BD89EDF17C",
						"DashBlurActive": "A6A3265C4681D2301413699DB615EE2E",
						"Output_Get": "5D8EA5524283A4AB294BCF85EE171E06",
						"self": "70B3EE8A484891C024A8B7893F50597D"
					}
				},
				{
					"uid": "C69BAEEFD5AB5B80B09027BB5839FF02",
					"node_class": "K2Node_VariableGet",
					"pos_x": 5760,
					"pos_y": -992,
					"node_guid": "C69BAEEFD5AB5B80B09027BB5839FF02",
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
						"FollowCamera": "EDF02B6747A510826E5DD6A5827D1BED",
						"self": "847A65EF4CE9DEE0793943AEBD634957"
					}
				},
				{
					"uid": "AEC3D080C798572398A469F6354046A9",
					"node_class": "K2Node_Self",
					"pos_x": 5760,
					"pos_y": -768,
					"node_guid": "AEC3D080C798572398A469F6354046A9",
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
						"self": "FF3D91834951A0DB4829A791D064CEC4"
					}
				},
				{
					"uid": "AD891FEB00A75B1892371B6BEE742EEA",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6144,
					"pos_y": -1888,
					"node_guid": "AD891FEB00A75B1892371B6BEE742EEA",
					"member_name": "SlowMoDuration",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"SlowMoDuration": "0.45"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "F9C155714E01C5347EE9BDB9CD68D5E4",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "5E5F8A1942B6DC1014625EAEDCFA82CF",
						"then": "6460933C4D1AB9C3235DDFAA7E3B78DD",
						"SlowMoDuration": "93A2483E4FFE555D60DB1286ABE16722",
						"Output_Get": "29C9C1264B5134D6F3B8D0874C18907F",
						"self": "55AFF63B46DE829E5F9084AE0712CD4B"
					}
				},
				{
					"uid": "7E5F7E17517456D6972E4388C9138CEE",
					"node_class": "K2Node_CallFunction",
					"pos_x": 6144,
					"pos_y": -1664,
					"node_guid": "7E5F7E17517456D6972E4388C9138CEE",
					"member_name": "",
					"function_ref": "/Script/Engine.GameplayStatics::GetAudioTimeSeconds",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__GameplayStatics"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.GameplayStatics"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"self": "06C3F5144753D9A272747E8D6876B12E",
						"WorldContextObject": "3FD561924B1E532779C48B9C2209F872",
						"ReturnValue": "CF666A694B751A9BD9EE83B710B78817"
					}
				},
				{
					"uid": "B76421366A7750D480DCAD5625AC708B",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 6144,
					"pos_y": -1440,
					"node_guid": "B76421366A7750D480DCAD5625AC708B",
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
						"A": "93CD477747CFCCF90E20B5B4E6493538",
						"B": "B71E91C944D743F3112218AB29ABEF7E",
						"ReturnValue": "790A12284F3E297357019D8D5FE5E61F"
					}
				},
				{
					"uid": "7F672436A5055F21808E9C9AA26E0E9F",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6144,
					"pos_y": -1216,
					"node_guid": "7F672436A5055F21808E9C9AA26E0E9F",
					"member_name": "SlowMoEndTime",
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
						"VariableGuid": "4EA779C94CCB4D620665B3A3F9AAB892",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "62555BD245A5A1AF25B65EA39BBD8588",
						"then": "A8E473CA49B107D0C1F799A69568F740",
						"SlowMoEndTime": "9998F0DA433A0067003B818BA4B95F1C",
						"Output_Get": "AFD107CB444082AFDC5634A9B5A0B13E",
						"self": "77CD938D455ECA77229B3D909F8C828F"
					}
				},
				{
					"uid": "8458A7C922B052CA803B24DAD0831C70",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6144,
					"pos_y": -992,
					"node_guid": "8458A7C922B052CA803B24DAD0831C70",
					"member_name": "SlowMoActive",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"SlowMoActive": "true"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "E192F1894E05DDEFD583C98CB4328723",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "36D8BC2C49377186CFBD189BD9ADF41B",
						"then": "30A8CFEC4AF03E46D867E0B4B2B737AB",
						"SlowMoActive": "E89B3EAE4158922E6E7EE49D08FCCEF5",
						"Output_Get": "0EFFADD248090A8E5116A684354F0153",
						"self": "31A97AB64BE06FBF0E0D43A05DE42707"
					}
				},
				{
					"uid": "C62640518BD05A0C9388A0E037924E75",
					"node_class": "K2Node_CallFunction",
					"pos_x": 6144,
					"pos_y": -768,
					"node_guid": "C62640518BD05A0C9388A0E037924E75",
					"member_name": "",
					"function_ref": "/Script/Engine.GameplayStatics::SetGlobalTimeDilation",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__GameplayStatics",
						"TimeDilation": "0.05"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.GameplayStatics"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "A040383D4B07F1AFC1986EB6CBA12C2F",
						"then": "899F3FCE423CFC7E4B26CC8ADB96C2BB",
						"self": "825F835D4DCCFEBF0F78D182D61BA0B1",
						"WorldContextObject": "E7E3921B4FA82E0E32386FACCCF73A3C",
						"TimeDilation": "E1F3DA174563C8498C8756AD55ED6DC2"
					}
				},
				{
					"uid": "9463CF5EEF775CDA82FC3DE2594266AF",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 6528,
					"pos_y": -1888,
					"node_guid": "9463CF5EEF775CDA82FC3DE2594266AF",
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
						"execute": "5086D9104EFC65D1BC769BA7CF215DA8",
						"Condition": "98F0DD1F480F451DB3952093968E1920",
						"True": "73D680BE4037ECB191C66C99854C674C",
						"False": "2264AD964374F68D36717CA167CAD241"
					}
				},
				{
					"uid": "50C64DF03A785EA5A354909C00AA379C",
					"node_class": "K2Node_CallFunction",
					"pos_x": 6528,
					"pos_y": -1664,
					"node_guid": "50C64DF03A785EA5A354909C00AA379C",
					"member_name": "",
					"function_ref": "/Script/Engine.GameplayStatics::GetAudioTimeSeconds",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__GameplayStatics"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.GameplayStatics"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"self": "FE568CA24A71C3C53CD0F8A4BD48942E",
						"WorldContextObject": "B153C7034A8C74043BFE18B6F82CE0C8",
						"ReturnValue": "463752B64909031D216C75AE0690066F"
					}
				},
				{
					"uid": "38448B5D7EBF54B681161DDAEBF0B185",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 6528,
					"pos_y": -1440,
					"node_guid": "38448B5D7EBF54B681161DDAEBF0B185",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Greater_DoubleDouble",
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
						"A": "83C5D0684013BAAD45D48D83D01314E0",
						"B": "7F6096CC4924737E432DAFBD6A2F24F1",
						"ReturnValue": "F52CC39E4A853033B6B054999A26CC84",
						"ErrorTolerance": "7F7CC03742DE732368EC6888BF505790"
					}
				},
				{
					"uid": "00253A8D88B95F13A2F021DDFF96A254",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 6528,
					"pos_y": -1216,
					"node_guid": "00253A8D88B95F13A2F021DDFF96A254",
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
						"execute": "1957B33942033C9AB0C4978B5697E448",
						"Condition": "CF2144E54D52E83056C1F397837682FE",
						"True": "5C106A864C0B8CEAFEC5BB8E2D4DEF9A",
						"False": "A2E705CC4CC0D65C8578AFB18C316614"
					}
				},
				{
					"uid": "2D17416D84885415A80DCD3068185572",
					"node_class": "K2Node_CallFunction",
					"pos_x": 6528,
					"pos_y": -992,
					"node_guid": "2D17416D84885415A80DCD3068185572",
					"member_name": "",
					"function_ref": "/Script/Engine.GameplayStatics::SetGlobalTimeDilation",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__GameplayStatics",
						"TimeDilation": "1"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.GameplayStatics"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "D2014AEC4AD8BD5A639D06BCDE79EA8F",
						"then": "133098AC4A52EC70901EE195281124B3",
						"self": "0ABC75C544ABC379E17E9CBF91545A1C",
						"WorldContextObject": "A2495B5C468A85E1ED0BD2AD55431F78",
						"TimeDilation": "DBEC1E7B4C0BE2CFDBDBD28E62BF7304"
					}
				},
				{
					"uid": "3680CD1466735F3680993301F37343A5",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6528,
					"pos_y": -768,
					"node_guid": "3680CD1466735F3680993301F37343A5",
					"member_name": "SlowMoActive",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"SlowMoActive": "false"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "E192F1894E05DDEFD583C98CB4328723",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "AEA533C148A343300D2364A4C42ADDF4",
						"then": "DB6D6B50404E88113C36BA822553ED7A",
						"SlowMoActive": "B52382594BCCB7D2615C7BBE2897E1D1",
						"Output_Get": "58368B2B4CE0A288EB9E6597B0AE329A",
						"self": "EB0264214F0FE0A7A460AFA24FF627C4"
					}
				},
				{
					"uid": "D593219C2F5753189E6FC8A7C0ECDD0B",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 6912,
					"pos_y": -1888,
					"node_guid": "D593219C2F5753189E6FC8A7C0ECDD0B",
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
						"execute": "849F57A34D5F9AA855B6188EE1702E29",
						"Condition": "68E8AAD342329C3F837BE98B8C142602",
						"True": "CA1C7B764ABAC26F868F378E7B8239A0",
						"False": "76B9E42F46216220E41124BAA3DB95A1"
					}
				},
				{
					"uid": "D0335208D6B856478483CCF627C89E2E",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6912,
					"pos_y": -1664,
					"node_guid": "D0335208D6B856478483CCF627C89E2E",
					"member_name": "SlowMoDuration",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"SlowMoDuration": "0.55"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "F9C155714E01C5347EE9BDB9CD68D5E4",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "052B7B1446D8CB4D89F2C3B10D8C68AF",
						"then": "8479DF5241D4155389F054B45096B6C2",
						"SlowMoDuration": "796832A4491AAE1B8F70A5B1038D3424",
						"Output_Get": "3AFE54784516F9826D5F42984C7E146C",
						"self": "55EC2E79470C2AC46FA8B2BFB56ED2F4"
					}
				},
				{
					"uid": "B8CDB4BB667350D9BD8D2D48E635AD8B",
					"node_class": "K2Node_CallFunction",
					"pos_x": 6912,
					"pos_y": -1440,
					"node_guid": "B8CDB4BB667350D9BD8D2D48E635AD8B",
					"member_name": "",
					"function_ref": "/Script/Engine.GameplayStatics::GetAudioTimeSeconds",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__GameplayStatics"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.GameplayStatics"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"self": "467CAF2B448B556CEF7E289B18203F06",
						"WorldContextObject": "438FD77C4D3DF08373AA73BED3D63DA9",
						"ReturnValue": "F4B1DC5F4A3DB6445F0B13A81BC14DD2"
					}
				},
				{
					"uid": "5FB1DB9B3C36597FACF1A51B25053218",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 6912,
					"pos_y": -1216,
					"node_guid": "5FB1DB9B3C36597FACF1A51B25053218",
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
						"A": "29FF0AA548EB663BD1246381CF725841",
						"B": "53BD06D04C68287FD0889E9789605613",
						"ReturnValue": "246979644C831666560332868CC5D475"
					}
				},
				{
					"uid": "BF319A5B13B357EAAF1B15E166264B38",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6912,
					"pos_y": -992,
					"node_guid": "BF319A5B13B357EAAF1B15E166264B38",
					"member_name": "SlowMoEndTime",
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
						"VariableGuid": "4EA779C94CCB4D620665B3A3F9AAB892",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "395B5EEB43E11F426CD5EC8AF17CBD15",
						"then": "7384CACF4C94D242E330FA9AD3521FFE",
						"SlowMoEndTime": "69AA32524DB63BBC0E3EC685E2BF542C",
						"Output_Get": "F4FFFF304A4CC0CE5C9652B51950AC7D",
						"self": "1D9B90C14967C81E613D689B8283B24B"
					}
				},
				{
					"uid": "BBDD0DB663995D879A9740CE44EAFA6A",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6912,
					"pos_y": -768,
					"node_guid": "BBDD0DB663995D879A9740CE44EAFA6A",
					"member_name": "SlowMoActive",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"SlowMoActive": "true"
					},
					"node_props":
					{
						"VariableScope": "Self",
						"VariableGuid": "E192F1894E05DDEFD583C98CB4328723",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "404F7A7842A5FD5616AFE0B70BEC0C5F",
						"then": "311166AB433C5CDB93F642BFFD19FA37",
						"SlowMoActive": "E9A97C6E422BA5A014F083A4D23C431A",
						"Output_Get": "653D52624FE26BD9AFF13ABFB22FD62E",
						"self": "D0B1650C48AFD5006B6C6ABF19CFD13C"
					}
				},
				{
					"uid": "FAA05C75298F5A81A0C9BC50E54CF507",
					"node_class": "K2Node_CallFunction",
					"pos_x": 7296,
					"pos_y": -1888,
					"node_guid": "FAA05C75298F5A81A0C9BC50E54CF507",
					"member_name": "",
					"function_ref": "/Script/Engine.GameplayStatics::SetGlobalTimeDilation",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__GameplayStatics",
						"TimeDilation": "0.05"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.GameplayStatics"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "0ACC9B944D4F278F52902BB693AC1739",
						"then": "2F20A1E8419D89ED6D07F088CE953365",
						"self": "F610EBED4E43BF5B4EFB0793886A01A4",
						"WorldContextObject": "67BF520446C2AC862CB362A2CC0A15E1",
						"TimeDilation": "A01C699148014C50C7F9B4889A70B6FD"
					}
				},
				{
					"uid": "81C171D4F2305930ABD26BB5222EA5D9",
					"node_class": "K2Node_VariableGet",
					"pos_x": 7296,
					"pos_y": -1664,
					"node_guid": "81C171D4F2305930ABD26BB5222EA5D9",
					"member_name": "SlowMoActive",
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
						"VariableGuid": "E192F1894E05DDEFD583C98CB4328723",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"SlowMoActive": "A9BD2DCB46D0EBC55CDEAD843B218F8E",
						"self": "F4848F9241987E4B971DC8AEC84FDAD9"
					}
				},
				{
					"uid": "DEC64CF477C65E8CA35B32D68665612B",
					"node_class": "K2Node_VariableGet",
					"pos_x": 7296,
					"pos_y": -1440,
					"node_guid": "DEC64CF477C65E8CA35B32D68665612B",
					"member_name": "SlowMoEndTime",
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
						"VariableGuid": "4EA779C94CCB4D620665B3A3F9AAB892",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"SlowMoEndTime": "EB7B4ED24A83BF7971CEBDA6D3A9E2B5",
						"self": "B071F6584F0C0AA5B492798DF88ED96C"
					}
				},
				{
					"uid": "072407BDDD015A1CB9AA9CDADEB6582B",
					"node_class": "K2Node_VariableGet",
					"pos_x": 7296,
					"pos_y": -1216,
					"node_guid": "072407BDDD015A1CB9AA9CDADEB6582B",
					"member_name": "SlowMoDuration",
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
						"VariableGuid": "F9C155714E01C5347EE9BDB9CD68D5E4",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"SlowMoDuration": "9F92CA8C4794AB475F794AB70DB1B158",
						"self": "A39183694B64A5744032F5ABFA10C5A2"
					}
				}
			],
			"connections": [
				{
					"src_node": "2A8CCA0540B2CA193C65B1A21B73D4DB",
					"src_pin": "Started",
					"dst_node": "40FFDD1C458680F3C5BF3EA3591E2F95",
					"dst_pin": "execute"
				},
				{
					"src_node": "2A8CCA0540B2CA193C65B1A21B73D4DB",
					"src_pin": "Completed",
					"dst_node": "B357BFCBDCC754678D574CC4B9CB238D",
					"dst_pin": "execute"
				},
				{
					"src_node": "0FE0C8024BAC3003DCCAFFAC89E96257",
					"src_pin": "then",
					"dst_node": "42FEBC3B4636E0ED4E1943BEA99FA891",
					"dst_pin": "execute"
				},
				{
					"src_node": "20255EC0EE035BA6B0F88062942C058D",
					"src_pin": "Triggered",
					"dst_node": "852E5A7D7EFC534EB85344F70F89BFC5",
					"dst_pin": "execute"
				},
				{
					"src_node": "20255EC0EE035BA6B0F88062942C058D",
					"src_pin": "Completed",
					"dst_node": "2F3842D2167F5269B625390957274FCC",
					"dst_pin": "execute"
				},
				{
					"src_node": "20255EC0EE035BA6B0F88062942C058D",
					"src_pin": "ActionValue_X",
					"dst_node": "EE232D0230B35588B9DE198B93EA1AAE",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "20255EC0EE035BA6B0F88062942C058D",
					"src_pin": "ActionValue_Y",
					"dst_node": "EE232D0230B35588B9DE198B93EA1AAE",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "20255EC0EE035BA6B0F88062942C058D",
					"src_pin": "ActionValue_Y",
					"dst_node": "7ACFA9C17D1F509EB025FC2BE1F12972",
					"dst_pin": "MoveForwardAxis"
				},
				{
					"src_node": "EAF91DD6199E57AEAC89F2765F8C5E65",
					"src_pin": "Triggered",
					"dst_node": "47BBE344702C5E92965FACA9220E90DD",
					"dst_pin": "execute"
				},
				{
					"src_node": "EAF91DD6199E57AEAC89F2765F8C5E65",
					"src_pin": "ActionValue_X",
					"dst_node": "7AE36E837BD7557D9877A2A46630ADBC",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "EAF91DD6199E57AEAC89F2765F8C5E65",
					"src_pin": "ActionValue_Y",
					"dst_node": "7AE36E837BD7557D9877A2A46630ADBC",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "7E4D19654508BF77F6503BBF9668421B",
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
					"src_pin": "else",
					"dst_node": "3A428AA04ADB57ABD20A5E8626F235FA",
					"dst_pin": "execute"
				},
				{
					"src_node": "3A428AA04ADB57ABD20A5E8626F235FA",
					"src_pin": "then",
					"dst_node": "5B3CDFF2E37557D6A9BA9AAA55C310FD",
					"dst_pin": "execute"
				},
				{
					"src_node": "3A428AA04ADB57ABD20A5E8626F235FA",
					"src_pin": "else",
					"dst_node": "E7C95C0E485FFA3E6659FDBF0C342022",
					"dst_pin": "execute"
				},
				{
					"src_node": "5B3CDFF2E37557D6A9BA9AAA55C310FD",
					"src_pin": "then",
					"dst_node": "FCAF1E240E065ACCBDC54BAFC1830041",
					"dst_pin": "execute"
				},
				{
					"src_node": "5B3CDFF2E37557D6A9BA9AAA55C310FD",
					"src_pin": "else",
					"dst_node": "E7C95C0E485FFA3E6659FDBF0C342022",
					"dst_pin": "execute"
				},
				{
					"src_node": "FCAF1E240E065ACCBDC54BAFC1830041",
					"src_pin": "then",
					"dst_node": "E7C95C0E485FFA3E6659FDBF0C342022",
					"dst_pin": "execute"
				},
				{
					"src_node": "40FFDD1C458680F3C5BF3EA3591E2F95",
					"src_pin": "then_0",
					"dst_node": "B93D7A5AD1D656B9B739BDBB2733C628",
					"dst_pin": "execute"
				},
				{
					"src_node": "40FFDD1C458680F3C5BF3EA3591E2F95",
					"src_pin": "then_1",
					"dst_node": "C1001CAD46FBE4AA6CCBDBBF241F20D4",
					"dst_pin": "execute"
				},
				{
					"src_node": "B357BFCBDCC754678D574CC4B9CB238D",
					"src_pin": "then_0",
					"dst_node": "AE11053826A95DD8A6B17514E1153B55",
					"dst_pin": "execute"
				},
				{
					"src_node": "B357BFCBDCC754678D574CC4B9CB238D",
					"src_pin": "then_1",
					"dst_node": "42FEBC3B4636E0ED4E1943BEA99FA891",
					"dst_pin": "execute"
				},
				{
					"src_node": "8E77327F4858D781E3BB62A0757A0809",
					"src_pin": "then",
					"dst_node": "645A75ADA6405B5599EADAC8E9BFB5D0",
					"dst_pin": "execute"
				},
				{
					"src_node": "8E77327F4858D781E3BB62A0757A0809",
					"src_pin": "Axis_X",
					"dst_node": "601CBD98042C5E8D89BF1570D4A39431",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "8E77327F4858D781E3BB62A0757A0809",
					"src_pin": "Axis_Y",
					"dst_node": "601CBD98042C5E8D89BF1570D4A39431",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "48C43DF4791151079508A30A1638A486",
					"src_pin": "Triggered",
					"dst_node": "27BD03EFB07C5D86AAB580D2118D2792",
					"dst_pin": "execute"
				},
				{
					"src_node": "48C43DF4791151079508A30A1638A486",
					"src_pin": "ActionValue_X",
					"dst_node": "AD92A2988AE1586B82AD38BAA12F4E51",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "48C43DF4791151079508A30A1638A486",
					"src_pin": "ActionValue_Y",
					"dst_node": "AD92A2988AE1586B82AD38BAA12F4E51",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "1589FD8F4AFF67A3FC8155A18EDAE329",
					"src_pin": "Started",
					"dst_node": "0FEA78F2C6DE55449CC8E3041E3D77F1",
					"dst_pin": "execute"
				},
				{
					"src_node": "1B3096817B3559E3957CD0EE703E21ED",
					"src_pin": "then",
					"dst_node": "C50140DE66FC57AB939B9E02E01E5A3D",
					"dst_pin": "execute"
				},
				{
					"src_node": "1B3096817B3559E3957CD0EE703E21ED",
					"src_pin": "Axis_X",
					"dst_node": "838311B9B47A5CCEA58B1B2149E88AB9",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "1B3096817B3559E3957CD0EE703E21ED",
					"src_pin": "Axis_Y",
					"dst_node": "838311B9B47A5CCEA58B1B2149E88AB9",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "1B3096817B3559E3957CD0EE703E21ED",
					"src_pin": "Axis_Y",
					"dst_node": "C50140DE66FC57AB939B9E02E01E5A3D",
					"dst_pin": "MoveForwardAxis"
				},
				{
					"src_node": "53628BE94A88FB35700F8B92EE822156",
					"src_pin": "then",
					"dst_node": "970292D4BCFB500EAB41ED6854CB01EA",
					"dst_pin": "execute"
				},
				{
					"src_node": "53628BE94A88FB35700F8B92EE822156",
					"src_pin": "DeltaSeconds",
					"dst_node": "8E684EECCAEB5A588DEEA4B52C79EB58",
					"dst_pin": "B"
				},
				{
					"src_node": "53628BE94A88FB35700F8B92EE822156",
					"src_pin": "DeltaSeconds",
					"dst_node": "7E7F8D4844326E1CA688F4B386586C94",
					"dst_pin": "A"
				},
				{
					"src_node": "53628BE94A88FB35700F8B92EE822156",
					"src_pin": "DeltaSeconds",
					"dst_node": "2AE4DC35AA1C5805B6F0F9C1DA5E89BF",
					"dst_pin": "B"
				},
				{
					"src_node": "970292D4BCFB500EAB41ED6854CB01EA",
					"src_pin": "then_0",
					"dst_node": "F2B9782448388BC90D46B5BAF7AC7329",
					"dst_pin": "execute"
				},
				{
					"src_node": "970292D4BCFB500EAB41ED6854CB01EA",
					"src_pin": "then_1",
					"dst_node": "1244AA70D4545D9BB200761499C20614",
					"dst_pin": "execute"
				},
				{
					"src_node": "970292D4BCFB500EAB41ED6854CB01EA",
					"src_pin": "then_2",
					"dst_node": "579D1C44A797541A8F2A0E82A45FB874",
					"dst_pin": "execute"
				},
				{
					"src_node": "970292D4BCFB500EAB41ED6854CB01EA",
					"src_pin": "then_3",
					"dst_node": "9463CF5EEF775CDA82FC3DE2594266AF",
					"dst_pin": "execute"
				},
				{
					"src_node": "C491FBE241B25C2F41B8C6A2DD7E715A",
					"src_pin": "else",
					"dst_node": "EE232D0230B35588B9DE198B93EA1AAE",
					"dst_pin": "execute"
				},
				{
					"src_node": "997BB34B47B05D63DD84FEBE9AC56559",
					"src_pin": "else",
					"dst_node": "838311B9B47A5CCEA58B1B2149E88AB9",
					"dst_pin": "execute"
				},
				{
					"src_node": "56F1E04CFD8951DFA2E514453FF44BBB",
					"src_pin": "else",
					"dst_node": "7AE36E837BD7557D9877A2A46630ADBC",
					"dst_pin": "execute"
				},
				{
					"src_node": "645A75ADA6405B5599EADAC8E9BFB5D0",
					"src_pin": "else",
					"dst_node": "601CBD98042C5E8D89BF1570D4A39431",
					"dst_pin": "execute"
				},
				{
					"src_node": "803FF14B38AD523D9FF66E42659EBF71",
					"src_pin": "else",
					"dst_node": "AD92A2988AE1586B82AD38BAA12F4E51",
					"dst_pin": "execute"
				},
				{
					"src_node": "8E684EECCAEB5A588DEEA4B52C79EB58",
					"src_pin": "ReturnValue",
					"dst_node": "DEDC79745C1D549CAB4681EDAC161DEB",
					"dst_pin": "FaceCameraPulseElapsed"
				},
				{
					"src_node": "8E684EECCAEB5A588DEEA4B52C79EB58",
					"src_pin": "ReturnValue",
					"dst_node": "0C16A0DC49A5E2FDCEB07FB4EE64AFC2",
					"dst_pin": "A"
				},
				{
					"src_node": "0C16A0DC49A5E2FDCEB07FB4EE64AFC2",
					"src_pin": "ReturnValue",
					"dst_node": "B894633929665F7F84442BB90FAB3237",
					"dst_pin": "Condition"
				},
				{
					"src_node": "7E7F8D4844326E1CA688F4B386586C94",
					"src_pin": "ReturnValue",
					"dst_node": "318D920D4673092AB63D9A94F4043E75",
					"dst_pin": "B"
				},
				{
					"src_node": "F2B9782448388BC90D46B5BAF7AC7329",
					"src_pin": "then",
					"dst_node": "DEDC79745C1D549CAB4681EDAC161DEB",
					"dst_pin": "execute"
				},
				{
					"src_node": "DEDC79745C1D549CAB4681EDAC161DEB",
					"src_pin": "then",
					"dst_node": "B894633929665F7F84442BB90FAB3237",
					"dst_pin": "execute"
				},
				{
					"src_node": "B894633929665F7F84442BB90FAB3237",
					"src_pin": "then",
					"dst_node": "E044B2F5B9BA55D287065FF1A16EE247",
					"dst_pin": "execute"
				},
				{
					"src_node": "B894633929665F7F84442BB90FAB3237",
					"src_pin": "else",
					"dst_node": "4A4151E0004453718950465AC5AFF7EC",
					"dst_pin": "execute"
				},
				{
					"src_node": "0FEA78F2C6DE55449CC8E3041E3D77F1",
					"src_pin": "then",
					"dst_node": "1873E349D96B515EBB20798A20680717",
					"dst_pin": "execute"
				},
				{
					"src_node": "1873E349D96B515EBB20798A20680717",
					"src_pin": "else",
					"dst_node": "E4479D62A7BF5F8AB1AEC54DD88FA2C5",
					"dst_pin": "execute"
				},
				{
					"src_node": "E4479D62A7BF5F8AB1AEC54DD88FA2C5",
					"src_pin": "then",
					"dst_node": "E51760CD22D052C4BDCD7976CAD4EEB4",
					"dst_pin": "execute"
				},
				{
					"src_node": "56B1A0064562586F928B6E39E4664838",
					"src_pin": "ReturnValue",
					"dst_node": "3A428AA04ADB57ABD20A5E8626F235FA",
					"dst_pin": "Condition"
				},
				{
					"src_node": "56B1A0064562586F928B6E39E4664838",
					"src_pin": "ReturnValue",
					"dst_node": "D593219C2F5753189E6FC8A7C0ECDD0B",
					"dst_pin": "Condition"
				},
				{
					"src_node": "26382E4E80085BEEA9297E7D2483F6CB",
					"src_pin": "ReturnValue",
					"dst_node": "5B3CDFF2E37557D6A9BA9AAA55C310FD",
					"dst_pin": "Condition"
				},
				{
					"src_node": "8984B17955445903835FDBA989A9D47D",
					"src_pin": "ReturnValue",
					"dst_node": "FCAF1E240E065ACCBDC54BAFC1830041",
					"dst_pin": "self"
				},
				{
					"src_node": "4CD4A33E28565F2AB9753CD02AC969B6",
					"src_pin": "ReturnValue",
					"dst_node": "E044B2F5B9BA55D287065FF1A16EE247",
					"dst_pin": "self"
				},
				{
					"src_node": "396444A64783755269B59884DB4DA08C",
					"src_pin": "ReturnValue_Roll",
					"dst_node": "E044B2F5B9BA55D287065FF1A16EE247",
					"dst_pin": "NewRotation_Roll"
				},
				{
					"src_node": "396444A64783755269B59884DB4DA08C",
					"src_pin": "ReturnValue_Pitch",
					"dst_node": "E044B2F5B9BA55D287065FF1A16EE247",
					"dst_pin": "NewRotation_Pitch"
				},
				{
					"src_node": "396444A64783755269B59884DB4DA08C",
					"src_pin": "ReturnValue_Yaw",
					"dst_node": "318D920D4673092AB63D9A94F4043E75",
					"dst_pin": "A"
				},
				{
					"src_node": "318D920D4673092AB63D9A94F4043E75",
					"src_pin": "ReturnValue",
					"dst_node": "E044B2F5B9BA55D287065FF1A16EE247",
					"dst_pin": "NewRotation_Yaw"
				},
				{
					"src_node": "E51760CD22D052C4BDCD7976CAD4EEB4",
					"src_pin": "then",
					"dst_node": "8755BE8AA7E7581C83E562D6B67402C5",
					"dst_pin": "execute"
				},
				{
					"src_node": "8755BE8AA7E7581C83E562D6B67402C5",
					"src_pin": "then",
					"dst_node": "D593219C2F5753189E6FC8A7C0ECDD0B",
					"dst_pin": "execute"
				},
				{
					"src_node": "FCF928F5C12954FD984610BFDC33385F",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "F2B9782448388BC90D46B5BAF7AC7329",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FCF928F5C12954FD984610BFDC33385F",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "C1001CAD46FBE4AA6CCBDBBF241F20D4",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FCF928F5C12954FD984610BFDC33385F",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "8FA809D3409D8406E5EB03A986881A47",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FCF928F5C12954FD984610BFDC33385F",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "C491FBE241B25C2F41B8C6A2DD7E715A",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FCF928F5C12954FD984610BFDC33385F",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "997BB34B47B05D63DD84FEBE9AC56559",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FCF928F5C12954FD984610BFDC33385F",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "56F1E04CFD8951DFA2E514453FF44BBB",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FCF928F5C12954FD984610BFDC33385F",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "645A75ADA6405B5599EADAC8E9BFB5D0",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FCF928F5C12954FD984610BFDC33385F",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "803FF14B38AD523D9FF66E42659EBF71",
					"dst_pin": "Condition"
				},
				{
					"src_node": "FCF928F5C12954FD984610BFDC33385F",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "1873E349D96B515EBB20798A20680717",
					"dst_pin": "Condition"
				},
				{
					"src_node": "CC75B63132405C978432BB9D10A2704A",
					"src_pin": "FaceCameraPulseElapsed",
					"dst_node": "8E684EECCAEB5A588DEEA4B52C79EB58",
					"dst_pin": "A"
				},
				{
					"src_node": "D6D3BB8C69A05E0AB95FE051029522D1",
					"src_pin": "CharacterMovement",
					"dst_node": "E4479D62A7BF5F8AB1AEC54DD88FA2C5",
					"dst_pin": "self"
				},
				{
					"src_node": "D6D3BB8C69A05E0AB95FE051029522D1",
					"src_pin": "CharacterMovement",
					"dst_node": "56B1A0064562586F928B6E39E4664838",
					"dst_pin": "self"
				},
				{
					"src_node": "D6D3BB8C69A05E0AB95FE051029522D1",
					"src_pin": "CharacterMovement",
					"dst_node": "A3C4D03A7849545783498E2C27A79C96",
					"dst_pin": "self"
				},
				{
					"src_node": "D6D3BB8C69A05E0AB95FE051029522D1",
					"src_pin": "CharacterMovement",
					"dst_node": "4D160D37D8725D38ACAC04A3C0E5F0CC",
					"dst_pin": "self"
				},
				{
					"src_node": "D6D3BB8C69A05E0AB95FE051029522D1",
					"src_pin": "CharacterMovement",
					"dst_node": "976898B0A2D25A6CAACECA1A557B7A78",
					"dst_pin": "self"
				},
				{
					"src_node": "02F5F5412D81589F88E7B932DFC01F56",
					"src_pin": "Mesh",
					"dst_node": "8984B17955445903835FDBA989A9D47D",
					"dst_pin": "self"
				},
				{
					"src_node": "84488778144D5C329001BE03D55A29AC",
					"src_pin": "Triggered",
					"dst_node": "C8E1C873D0BA57BE90B073B86D6A6A6D",
					"dst_pin": "execute"
				},
				{
					"src_node": "84488778144D5C329001BE03D55A29AC",
					"src_pin": "Completed",
					"dst_node": "83D070E3D6D3539983F9722F6C3441A4",
					"dst_pin": "execute"
				},
				{
					"src_node": "153F5AB311685D5D9025A880C6FD79AF",
					"src_pin": "Triggered",
					"dst_node": "C43FF6C7CBB05AB1B37F160B95888335",
					"dst_pin": "execute"
				},
				{
					"src_node": "153F5AB311685D5D9025A880C6FD79AF",
					"src_pin": "Completed",
					"dst_node": "0D51FE1F648553819FE46E448575AED7",
					"dst_pin": "execute"
				},
				{
					"src_node": "6629CC9E8AB95160A35E32F108E9ECCC",
					"src_pin": "Triggered",
					"dst_node": "7DC62DEE2CCE509D908B939ADC67D422",
					"dst_pin": "execute"
				},
				{
					"src_node": "C8E1C873D0BA57BE90B073B86D6A6A6D",
					"src_pin": "then_0",
					"dst_node": "82FA855541EC5ECF9B0117D07A22A528",
					"dst_pin": "execute"
				},
				{
					"src_node": "C8E1C873D0BA57BE90B073B86D6A6A6D",
					"src_pin": "then_1",
					"dst_node": "E9C6B6E35FC0595DBCEE895AFA8C577C",
					"dst_pin": "execute"
				},
				{
					"src_node": "83D070E3D6D3539983F9722F6C3441A4",
					"src_pin": "then_0",
					"dst_node": "8F9E9BC137E7526BA24EF37C01BF4D46",
					"dst_pin": "execute"
				},
				{
					"src_node": "83D070E3D6D3539983F9722F6C3441A4",
					"src_pin": "then_1",
					"dst_node": "83F42513ED3A5326A849BF77E32A7BE1",
					"dst_pin": "execute"
				},
				{
					"src_node": "C43FF6C7CBB05AB1B37F160B95888335",
					"src_pin": "then_0",
					"dst_node": "E6E57CD75C1A5E288AFDCBA2DFE1CA7B",
					"dst_pin": "execute"
				},
				{
					"src_node": "C43FF6C7CBB05AB1B37F160B95888335",
					"src_pin": "then_1",
					"dst_node": "FB7257AC0485504DA46FF0BE5B03CD01",
					"dst_pin": "execute"
				},
				{
					"src_node": "0D51FE1F648553819FE46E448575AED7",
					"src_pin": "then_0",
					"dst_node": "236B30C9004755C89E1F05DC90B8D7E0",
					"dst_pin": "execute"
				},
				{
					"src_node": "0D51FE1F648553819FE46E448575AED7",
					"src_pin": "then_1",
					"dst_node": "4519F5FD162E5C8297BDF437C802F862",
					"dst_pin": "execute"
				},
				{
					"src_node": "7DC62DEE2CCE509D908B939ADC67D422",
					"src_pin": "then_0",
					"dst_node": "9909972A8393509AAB42035947468E03",
					"dst_pin": "execute"
				},
				{
					"src_node": "7DC62DEE2CCE509D908B939ADC67D422",
					"src_pin": "then_1",
					"dst_node": "6ACBA4E64D5157F9BC959ED059454268",
					"dst_pin": "execute"
				},
				{
					"src_node": "C0D6B99C01BB513D9F31A767C7CDEE3F",
					"src_pin": "SprintHeld",
					"dst_node": "579D1C44A797541A8F2A0E82A45FB874",
					"dst_pin": "Condition"
				},
				{
					"src_node": "04BD3F07320651B7A400E0E860E5C5D6",
					"src_pin": "WalkHeld",
					"dst_node": "21C833458B3951F3BF1FBE36B6906970",
					"dst_pin": "Condition"
				},
				{
					"src_node": "7ACFA9C17D1F509EB025FC2BE1F12972",
					"src_pin": "then",
					"dst_node": "C491FBE241B25C2F41B8C6A2DD7E715A",
					"dst_pin": "execute"
				},
				{
					"src_node": "C50140DE66FC57AB939B9E02E01E5A3D",
					"src_pin": "then",
					"dst_node": "997BB34B47B05D63DD84FEBE9AC56559",
					"dst_pin": "execute"
				},
				{
					"src_node": "3F13F38D84475A4BAB87301AC5082370",
					"src_pin": "MoveForwardAxis",
					"dst_node": "725BEB4E45075ABEB87E9916826F4E4E",
					"dst_pin": "A"
				},
				{
					"src_node": "3F13F38D84475A4BAB87301AC5082370",
					"src_pin": "MoveForwardAxis",
					"dst_node": "9C058BD4FC1D5EF0AB434389AEE0F0CB",
					"dst_pin": "A"
				},
				{
					"src_node": "852E5A7D7EFC534EB85344F70F89BFC5",
					"src_pin": "then_0",
					"dst_node": "02D89F028E3A55A3A9E8801D82D47880",
					"dst_pin": "execute"
				},
				{
					"src_node": "852E5A7D7EFC534EB85344F70F89BFC5",
					"src_pin": "then_1",
					"dst_node": "7ACFA9C17D1F509EB025FC2BE1F12972",
					"dst_pin": "execute"
				},
				{
					"src_node": "2F3842D2167F5269B625390957274FCC",
					"src_pin": "then_0",
					"dst_node": "97FF3D3460695574AC86B0D4E5912D18",
					"dst_pin": "execute"
				},
				{
					"src_node": "2F3842D2167F5269B625390957274FCC",
					"src_pin": "then_1",
					"dst_node": "932FEA2FBFE659E8B6132F42B2201B55",
					"dst_pin": "execute"
				},
				{
					"src_node": "47BBE344702C5E92965FACA9220E90DD",
					"src_pin": "then_0",
					"dst_node": "B48B10366B3A558681AF8A448DF8A5DB",
					"dst_pin": "execute"
				},
				{
					"src_node": "47BBE344702C5E92965FACA9220E90DD",
					"src_pin": "then_1",
					"dst_node": "56F1E04CFD8951DFA2E514453FF44BBB",
					"dst_pin": "execute"
				},
				{
					"src_node": "27BD03EFB07C5D86AAB580D2118D2792",
					"src_pin": "then_0",
					"dst_node": "19EFE9C46F8A5262A0DCB92B4865642F",
					"dst_pin": "execute"
				},
				{
					"src_node": "27BD03EFB07C5D86AAB580D2118D2792",
					"src_pin": "then_1",
					"dst_node": "803FF14B38AD523D9FF66E42659EBF71",
					"dst_pin": "execute"
				},
				{
					"src_node": "725BEB4E45075ABEB87E9916826F4E4E",
					"src_pin": "ReturnValue",
					"dst_node": "2004C9F3B73E5862BA63B92D08107607",
					"dst_pin": "Condition"
				},
				{
					"src_node": "725BEB4E45075ABEB87E9916826F4E4E",
					"src_pin": "ReturnValue",
					"dst_node": "2CA388D4A4E45AA79B25873ED9B7C89B",
					"dst_pin": "Condition"
				},
				{
					"src_node": "725BEB4E45075ABEB87E9916826F4E4E",
					"src_pin": "ReturnValue",
					"dst_node": "6ACBA4E64D5157F9BC959ED059454268",
					"dst_pin": "Condition"
				},
				{
					"src_node": "9C058BD4FC1D5EF0AB434389AEE0F0CB",
					"src_pin": "ReturnValue",
					"dst_node": "277A93CABF885C1F8F7F16E409985747",
					"dst_pin": "Condition"
				},
				{
					"src_node": "579D1C44A797541A8F2A0E82A45FB874",
					"src_pin": "then",
					"dst_node": "2004C9F3B73E5862BA63B92D08107607",
					"dst_pin": "execute"
				},
				{
					"src_node": "579D1C44A797541A8F2A0E82A45FB874",
					"src_pin": "else",
					"dst_node": "21C833458B3951F3BF1FBE36B6906970",
					"dst_pin": "execute"
				},
				{
					"src_node": "2004C9F3B73E5862BA63B92D08107607",
					"src_pin": "then",
					"dst_node": "A3C4D03A7849545783498E2C27A79C96",
					"dst_pin": "execute"
				},
				{
					"src_node": "2004C9F3B73E5862BA63B92D08107607",
					"src_pin": "else",
					"dst_node": "21C833458B3951F3BF1FBE36B6906970",
					"dst_pin": "execute"
				},
				{
					"src_node": "21C833458B3951F3BF1FBE36B6906970",
					"src_pin": "then",
					"dst_node": "2CA388D4A4E45AA79B25873ED9B7C89B",
					"dst_pin": "execute"
				},
				{
					"src_node": "21C833458B3951F3BF1FBE36B6906970",
					"src_pin": "else",
					"dst_node": "976898B0A2D25A6CAACECA1A557B7A78",
					"dst_pin": "execute"
				},
				{
					"src_node": "2CA388D4A4E45AA79B25873ED9B7C89B",
					"src_pin": "then",
					"dst_node": "4D160D37D8725D38ACAC04A3C0E5F0CC",
					"dst_pin": "execute"
				},
				{
					"src_node": "2CA388D4A4E45AA79B25873ED9B7C89B",
					"src_pin": "else",
					"dst_node": "277A93CABF885C1F8F7F16E409985747",
					"dst_pin": "execute"
				},
				{
					"src_node": "277A93CABF885C1F8F7F16E409985747",
					"src_pin": "then",
					"dst_node": "4D160D37D8725D38ACAC04A3C0E5F0CC",
					"dst_pin": "execute"
				},
				{
					"src_node": "277A93CABF885C1F8F7F16E409985747",
					"src_pin": "else",
					"dst_node": "976898B0A2D25A6CAACECA1A557B7A78",
					"dst_pin": "execute"
				},
				{
					"src_node": "6ACBA4E64D5157F9BC959ED059454268",
					"src_pin": "then",
					"dst_node": "9D4D9B00734754A090EF3020948725C8",
					"dst_pin": "execute"
				},
				{
					"src_node": "AEFBF76BD3FF5976BF613E2C8AAFA170",
					"src_pin": "ReturnValue",
					"dst_node": "B6160D8ADFC95DAEBE9DAF4F6344DEBA",
					"dst_pin": "A"
				},
				{
					"src_node": "B6160D8ADFC95DAEBE9DAF4F6344DEBA",
					"src_pin": "ReturnValue",
					"dst_node": "DA3F99AA1CEC5ED9B7822648DFDE638B",
					"dst_pin": "B"
				},
				{
					"src_node": "9A763392A8BF5A79817D804054B14B47",
					"src_pin": "ReturnValue",
					"dst_node": "DA3F99AA1CEC5ED9B7822648DFDE638B",
					"dst_pin": "A"
				},
				{
					"src_node": "DA3F99AA1CEC5ED9B7822648DFDE638B",
					"src_pin": "ReturnValue",
					"dst_node": "9D4D9B00734754A090EF3020948725C8",
					"dst_pin": "NewLocation"
				},
				{
					"src_node": "9D4D9B00734754A090EF3020948725C8",
					"src_pin": "then",
					"dst_node": "FB1DC9441A415D5D9DEF458A8369EF63",
					"dst_pin": "execute"
				},
				{
					"src_node": "FB1DC9441A415D5D9DEF458A8369EF63",
					"src_pin": "then",
					"dst_node": "70654BF4B2FB5C0DA9EF5DC48AAE8D53",
					"dst_pin": "execute"
				},
				{
					"src_node": "70654BF4B2FB5C0DA9EF5DC48AAE8D53",
					"src_pin": "then",
					"dst_node": "EACEC56CE7CB579B8BE4BBF18726E823",
					"dst_pin": "execute"
				},
				{
					"src_node": "EACEC56CE7CB579B8BE4BBF18726E823",
					"src_pin": "then",
					"dst_node": "AD891FEB00A75B1892371B6BEE742EEA",
					"dst_pin": "execute"
				},
				{
					"src_node": "EEE4FCD1070F5AB9BE7ACC526B2FCE8A",
					"src_pin": "DashBlurActive",
					"dst_node": "1244AA70D4545D9BB200761499C20614",
					"dst_pin": "Condition"
				},
				{
					"src_node": "9E2D553F7DDD5784A958A397432A9201",
					"src_pin": "DashBlurElapsed",
					"dst_node": "2AE4DC35AA1C5805B6F0F9C1DA5E89BF",
					"dst_pin": "A"
				},
				{
					"src_node": "1244AA70D4545D9BB200761499C20614",
					"src_pin": "then",
					"dst_node": "148BFDCE8CC3537FA8EF8D7B40AA5F49",
					"dst_pin": "execute"
				},
				{
					"src_node": "2AE4DC35AA1C5805B6F0F9C1DA5E89BF",
					"src_pin": "ReturnValue",
					"dst_node": "148BFDCE8CC3537FA8EF8D7B40AA5F49",
					"dst_pin": "DashBlurElapsed"
				},
				{
					"src_node": "2AE4DC35AA1C5805B6F0F9C1DA5E89BF",
					"src_pin": "ReturnValue",
					"dst_node": "F41C1E25D3A6583698BBB062722A5E9B",
					"dst_pin": "A"
				},
				{
					"src_node": "148BFDCE8CC3537FA8EF8D7B40AA5F49",
					"src_pin": "then",
					"dst_node": "E1E74DD212B652238D2B972E4DCF3309",
					"dst_pin": "execute"
				},
				{
					"src_node": "E1E74DD212B652238D2B972E4DCF3309",
					"src_pin": "then",
					"dst_node": "4D164A57F47E58738A7F58D9CA05ECA2",
					"dst_pin": "execute"
				},
				{
					"src_node": "F41C1E25D3A6583698BBB062722A5E9B",
					"src_pin": "ReturnValue",
					"dst_node": "E1E74DD212B652238D2B972E4DCF3309",
					"dst_pin": "Condition"
				},
				{
					"src_node": "4D164A57F47E58738A7F58D9CA05ECA2",
					"src_pin": "then",
					"dst_node": "45547FD86118559DB9A15260964E31AE",
					"dst_pin": "execute"
				},
				{
					"src_node": "C69BAEEFD5AB5B80B09027BB5839FF02",
					"src_pin": "FollowCamera",
					"dst_node": "EACEC56CE7CB579B8BE4BBF18726E823",
					"dst_pin": "self"
				},
				{
					"src_node": "C69BAEEFD5AB5B80B09027BB5839FF02",
					"src_pin": "FollowCamera",
					"dst_node": "4D164A57F47E58738A7F58D9CA05ECA2",
					"dst_pin": "self"
				},
				{
					"src_node": "AD891FEB00A75B1892371B6BEE742EEA",
					"src_pin": "then",
					"dst_node": "C62640518BD05A0C9388A0E037924E75",
					"dst_pin": "execute"
				},
				{
					"src_node": "7E5F7E17517456D6972E4388C9138CEE",
					"src_pin": "ReturnValue",
					"dst_node": "B76421366A7750D480DCAD5625AC708B",
					"dst_pin": "A"
				},
				{
					"src_node": "B76421366A7750D480DCAD5625AC708B",
					"src_pin": "ReturnValue",
					"dst_node": "7F672436A5055F21808E9C9AA26E0E9F",
					"dst_pin": "SlowMoEndTime"
				},
				{
					"src_node": "7F672436A5055F21808E9C9AA26E0E9F",
					"src_pin": "then",
					"dst_node": "8458A7C922B052CA803B24DAD0831C70",
					"dst_pin": "execute"
				},
				{
					"src_node": "C62640518BD05A0C9388A0E037924E75",
					"src_pin": "then",
					"dst_node": "7F672436A5055F21808E9C9AA26E0E9F",
					"dst_pin": "execute"
				},
				{
					"src_node": "9463CF5EEF775CDA82FC3DE2594266AF",
					"src_pin": "then",
					"dst_node": "00253A8D88B95F13A2F021DDFF96A254",
					"dst_pin": "execute"
				},
				{
					"src_node": "50C64DF03A785EA5A354909C00AA379C",
					"src_pin": "ReturnValue",
					"dst_node": "38448B5D7EBF54B681161DDAEBF0B185",
					"dst_pin": "A"
				},
				{
					"src_node": "38448B5D7EBF54B681161DDAEBF0B185",
					"src_pin": "ReturnValue",
					"dst_node": "00253A8D88B95F13A2F021DDFF96A254",
					"dst_pin": "Condition"
				},
				{
					"src_node": "00253A8D88B95F13A2F021DDFF96A254",
					"src_pin": "then",
					"dst_node": "2D17416D84885415A80DCD3068185572",
					"dst_pin": "execute"
				},
				{
					"src_node": "2D17416D84885415A80DCD3068185572",
					"src_pin": "then",
					"dst_node": "3680CD1466735F3680993301F37343A5",
					"dst_pin": "execute"
				},
				{
					"src_node": "D593219C2F5753189E6FC8A7C0ECDD0B",
					"src_pin": "then",
					"dst_node": "D0335208D6B856478483CCF627C89E2E",
					"dst_pin": "execute"
				},
				{
					"src_node": "D0335208D6B856478483CCF627C89E2E",
					"src_pin": "then",
					"dst_node": "FAA05C75298F5A81A0C9BC50E54CF507",
					"dst_pin": "execute"
				},
				{
					"src_node": "B8CDB4BB667350D9BD8D2D48E635AD8B",
					"src_pin": "ReturnValue",
					"dst_node": "5FB1DB9B3C36597FACF1A51B25053218",
					"dst_pin": "A"
				},
				{
					"src_node": "5FB1DB9B3C36597FACF1A51B25053218",
					"src_pin": "ReturnValue",
					"dst_node": "BF319A5B13B357EAAF1B15E166264B38",
					"dst_pin": "SlowMoEndTime"
				},
				{
					"src_node": "BF319A5B13B357EAAF1B15E166264B38",
					"src_pin": "then",
					"dst_node": "BBDD0DB663995D879A9740CE44EAFA6A",
					"dst_pin": "execute"
				},
				{
					"src_node": "FAA05C75298F5A81A0C9BC50E54CF507",
					"src_pin": "then",
					"dst_node": "BF319A5B13B357EAAF1B15E166264B38",
					"dst_pin": "execute"
				},
				{
					"src_node": "81C171D4F2305930ABD26BB5222EA5D9",
					"src_pin": "SlowMoActive",
					"dst_node": "9463CF5EEF775CDA82FC3DE2594266AF",
					"dst_pin": "Condition"
				},
				{
					"src_node": "DEC64CF477C65E8CA35B32D68665612B",
					"src_pin": "SlowMoEndTime",
					"dst_node": "38448B5D7EBF54B681161DDAEBF0B185",
					"dst_pin": "B"
				},
				{
					"src_node": "072407BDDD015A1CB9AA9CDADEB6582B",
					"src_pin": "SlowMoDuration",
					"dst_node": "B76421366A7750D480DCAD5625AC708B",
					"dst_pin": "B"
				},
				{
					"src_node": "072407BDDD015A1CB9AA9CDADEB6582B",
					"src_pin": "SlowMoDuration",
					"dst_node": "5FB1DB9B3C36597FACF1A51B25053218",
					"dst_pin": "B"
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
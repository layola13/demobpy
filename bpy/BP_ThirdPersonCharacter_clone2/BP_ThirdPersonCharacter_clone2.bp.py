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
	"variables": [],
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
				"OrthoNearClipPlane": "0.000000"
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
						"Triggered": "49DB2A41494A1296E1508283A13B9C31",
						"Started": "112BE2924FA651E31B6DF28F89D1EDA4",
						"Ongoing": "DCF1A6C84BCCA882FD88D59D4F2375DA",
						"Canceled": "B04BBA914725282E92614EB93E58D01D",
						"Completed": "55C06AA344FA9C2FF7652CB968872B52",
						"ActionValue": "79C7DF5C4A52A1831996BC804DBD20DC",
						"ElapsedSeconds": "44BC6FD44427009639529F8072046207",
						"TriggeredSeconds": "F48D3A704BD7D498840A89B0DB7F3D13",
						"InputAction": "20B65B7A4E8F8353279D8AAE47A77BF4"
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
					"uid": "29BA3B7A025159F196341E774B5B434A",
					"node_class": "K2Node_CallFunction",
					"pos_x": 384,
					"pos_y": -1168,
					"node_guid": "29BA3B7A025159F196341E774B5B434A",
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
						"self": "1CAF626A4E09A0F1FDA98988AB441541",
						"ReturnValue": "99EBCD6C4A3BA089412B748CD5A642CE",
						"ReturnValue_Roll": "EF0F50744D213868DB4605A1E430CFFA",
						"ReturnValue_Pitch": "2DDAAF0A4272CB2D90DA49AE4F0F4A6D",
						"ReturnValue_Yaw": "F9FA8B564681573FFAC968831C4C71E6"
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
						"A": "D73A56094C1817E428F961B2D2E6BFB6",
						"B": "E2A4D2464C9DDBA6B4428D8B1853981F",
						"ReturnValue": "4D92D19C46C851F8FFD1158A4489F807"
					}
				},
				{
					"uid": "4F97AB50E0BD5683B5685B1D8E1BE9AE",
					"node_class": "K2Node_CallFunction",
					"pos_x": 384,
					"pos_y": -720,
					"node_guid": "4F97AB50E0BD5683B5685B1D8E1BE9AE",
					"member_name": "",
					"function_ref": "K2_SetActorRotation",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"NewRotation": "0, 0, 0",
						"NewRotation_Roll": "0",
						"NewRotation_Pitch": "0",
						"bTeleportPhysics": "false"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "3498D0FD4E4E8C2AA79DEA93DE36D057",
						"then": "6404CFC144A34D91DF0EDC99E0ED814D",
						"self": "2C428EB548AD0E7D9E744C903DCD0789",
						"NewRotation": "F7D4D44B4F42E5CC449CFDB3C87B1E67",
						"NewRotation_Roll": "07BFCFE2455E51C6C72A4FBEA34F158E",
						"NewRotation_Pitch": "0C1B781F4A67D772CA99C498DAF8A0FF",
						"NewRotation_Yaw": "5DDD21B846384235B4C99EBADA8006CA",
						"bTeleportPhysics": "63A0329A459CFDFED5D6C8B790F479CB",
						"ReturnValue": "C52DC2934A9F1A7A4EECA4A5553F7FD1"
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
				}
			],
			"connections": [
				{
					"src_node": "672F607A4180CE3E674E50851C9BD4FD",
					"src_pin": "Started",
					"dst_node": "7E4D19654508BF77F6503BBF9668421B",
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
					"dst_node": "8E77327F4858D781E3BB62A0757A0809",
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
					"src_node": "5B08D4F74BE3E3E9C6966FB1DB8433E2",
					"src_pin": "Triggered",
					"dst_node": "53628BE94A88FB35700F8B92EE822156",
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
					"dst_node": "C491FBE241B25C2F41B8C6A2DD7E715A",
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
					"dst_node": "997BB34B47B05D63DD84FEBE9AC56559",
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
					"dst_node": "4F97AB50E0BD5683B5685B1D8E1BE9AE",
					"dst_pin": "execute"
				},
				{
					"src_node": "40FFDD1C458680F3C5BF3EA3591E2F95",
					"src_pin": "then",
					"dst_node": "1589FD8F4AFF67A3FC8155A18EDAE329",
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
					"src_node": "29BA3B7A025159F196341E774B5B434A",
					"src_pin": "ReturnValue_Yaw",
					"dst_node": "838311B9B47A5CCEA58B1B2149E88AB9",
					"dst_pin": "A"
				},
				{
					"src_node": "838311B9B47A5CCEA58B1B2149E88AB9",
					"src_pin": "ReturnValue",
					"dst_node": "4F97AB50E0BD5683B5685B1D8E1BE9AE",
					"dst_pin": "NewRotation_Yaw"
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
					"src_node": "396444A64783755269B59884DB4DA08C",
					"src_pin": "CharacterMovement",
					"dst_node": "0C16A0DC49A5E2FDCEB07FB4EE64AFC2",
					"dst_pin": "self"
				},
				{
					"src_node": "318D920D4673092AB63D9A94F4043E75",
					"src_pin": "Mesh",
					"dst_node": "F2B9782448388BC90D46B5BAF7AC7329",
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
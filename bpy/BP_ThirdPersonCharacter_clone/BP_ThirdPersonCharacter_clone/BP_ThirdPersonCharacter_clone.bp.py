# -*- coding: utf-8 -*-
"""
UE Blueprint Export
path:    /Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter_clone.BP_ThirdPersonCharacter_clone
Parent:  /Script/Engine.Character
Type:    Normal
Schema:  1
"""
import json

# bp contains the full Blueprint structure in a single LLM-readable Python file.
bp = json.loads(r'''{
	"path": "/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter_clone.BP_ThirdPersonCharacter_clone",
	"parent": "/Script/Engine.Character",
	"bp_type": "Normal",
	"name": "BP_ThirdPersonCharacter_clone",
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
					"uid": "7683B6774CCEE63DBD43EE928BE62D5D",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": -128,
					"pos_y": -208,
					"node_guid": "7683B6774CCEE63DBD43EE928BE62D5D",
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
			"name": "Move",
			"graph_type": "function",
			"inputs": [],
			"outputs": [],
			"is_pure": false,
			"category": "",
			"nodes": [
				{
					"uid": "C38CEA9C41F68F3D35D8CD81E8AEE022",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 384,
					"pos_y": -1088,
					"node_guid": "C38CEA9C41F68F3D35D8CD81E8AEE022",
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
					"uid": "BB2441F3449FEFD67D5B36BC3C65590A",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2160,
					"pos_y": -1184,
					"node_guid": "BB2441F3449FEFD67D5B36BC3C65590A",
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
					"uid": "370D91B8439D99259D9BEFA6E4DA8452",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1232,
					"pos_y": -1184,
					"node_guid": "370D91B8439D99259D9BEFA6E4DA8452",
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
					"uid": "31B32C4F4737B99EA7B9EA86E8CD667E",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1472,
					"pos_y": -1111,
					"node_guid": "31B32C4F4737B99EA7B9EA86E8CD667E",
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
					"uid": "4AEDCCD04C9552C29F464488681F8561",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1776,
					"pos_y": -1102,
					"node_guid": "4AEDCCD04C9552C29F464488681F8561",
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
					"uid": "D30E1CD149E33733B0880B961851DADB",
					"node_class": "K2Node_CallFunction",
					"pos_x": 864,
					"pos_y": -1101,
					"node_guid": "D30E1CD149E33733B0880B961851DADB",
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
					"uid": "2A22E8714DC81E601968808DCE4B3D84",
					"node_class": "K2Node_CallFunction",
					"pos_x": 560,
					"pos_y": -1116,
					"node_guid": "2A22E8714DC81E601968808DCE4B3D84",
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
					"src_node": "C38CEA9C41F68F3D35D8CD81E8AEE022",
					"src_pin": "then",
					"dst_node": "370D91B8439D99259D9BEFA6E4DA8452",
					"dst_pin": "execute"
				},
				{
					"src_node": "C38CEA9C41F68F3D35D8CD81E8AEE022",
					"src_pin": "X Axis",
					"dst_node": "370D91B8439D99259D9BEFA6E4DA8452",
					"dst_pin": "ScaleValue"
				},
				{
					"src_node": "C38CEA9C41F68F3D35D8CD81E8AEE022",
					"src_pin": "Y Axis",
					"dst_node": "BB2441F3449FEFD67D5B36BC3C65590A",
					"dst_pin": "ScaleValue"
				},
				{
					"src_node": "370D91B8439D99259D9BEFA6E4DA8452",
					"src_pin": "then",
					"dst_node": "BB2441F3449FEFD67D5B36BC3C65590A",
					"dst_pin": "execute"
				},
				{
					"src_node": "31B32C4F4737B99EA7B9EA86E8CD667E",
					"src_pin": "ReturnValue_Yaw",
					"dst_node": "4AEDCCD04C9552C29F464488681F8561",
					"dst_pin": "InRot_Yaw"
				},
				{
					"src_node": "4AEDCCD04C9552C29F464488681F8561",
					"src_pin": "ReturnValue",
					"dst_node": "BB2441F3449FEFD67D5B36BC3C65590A",
					"dst_pin": "WorldDirection"
				},
				{
					"src_node": "D30E1CD149E33733B0880B961851DADB",
					"src_pin": "ReturnValue",
					"dst_node": "370D91B8439D99259D9BEFA6E4DA8452",
					"dst_pin": "WorldDirection"
				},
				{
					"src_node": "2A22E8714DC81E601968808DCE4B3D84",
					"src_pin": "ReturnValue_Roll",
					"dst_node": "D30E1CD149E33733B0880B961851DADB",
					"dst_pin": "InRot_Roll"
				},
				{
					"src_node": "2A22E8714DC81E601968808DCE4B3D84",
					"src_pin": "ReturnValue_Yaw",
					"dst_node": "D30E1CD149E33733B0880B961851DADB",
					"dst_pin": "InRot_Yaw"
				}
			]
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
					"uid": "01123405451FD448F4661D8E31895D29",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 384,
					"pos_y": -1920,
					"node_guid": "01123405451FD448F4661D8E31895D29",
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
					"uid": "2C92DD9E47190B588B82C5BD3317A85D",
					"node_class": "K2Node_CallFunction",
					"pos_x": 960,
					"pos_y": -1936,
					"node_guid": "2C92DD9E47190B588B82C5BD3317A85D",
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
				},
				{
					"uid": "59A7186041BAA3EDD1B6DBBE1BBBE92B",
					"node_class": "K2Node_CallFunction",
					"pos_x": 592,
					"pos_y": -1936,
					"node_guid": "59A7186041BAA3EDD1B6DBBE1BBBE92B",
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
				}
			],
			"connections": [
				{
					"src_node": "01123405451FD448F4661D8E31895D29",
					"src_pin": "then",
					"dst_node": "59A7186041BAA3EDD1B6DBBE1BBBE92B",
					"dst_pin": "execute"
				},
				{
					"src_node": "01123405451FD448F4661D8E31895D29",
					"src_pin": "X Axis",
					"dst_node": "59A7186041BAA3EDD1B6DBBE1BBBE92B",
					"dst_pin": "Val"
				},
				{
					"src_node": "01123405451FD448F4661D8E31895D29",
					"src_pin": "Y Axis",
					"dst_node": "2C92DD9E47190B588B82C5BD3317A85D",
					"dst_pin": "Val"
				},
				{
					"src_node": "59A7186041BAA3EDD1B6DBBE1BBBE92B",
					"src_pin": "then",
					"dst_node": "2C92DD9E47190B588B82C5BD3317A85D",
					"dst_pin": "execute"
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
					"uid": "74CF32824E729720EE44B583780256C5",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2416,
					"pos_y": -320,
					"node_guid": "74CF32824E729720EE44B583780256C5",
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
					"uid": "205F17944FD073DE66814CA8F804874B",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -2800,
					"pos_y": -480,
					"node_guid": "205F17944FD073DE66814CA8F804874B",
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
					"uid": "538B357B42C94BF236102594CF9FCE45",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -1920,
					"pos_y": -1376,
					"node_guid": "538B357B42C94BF236102594CF9FCE45",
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
					"uid": "8ED985B94661606D5EFEDBB9FAF07F6D",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -2832,
					"pos_y": -1360,
					"node_guid": "8ED985B94661606D5EFEDBB9FAF07F6D",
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
					"uid": "A923DB18400B4BC115092CA3B975A6DB",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2416,
					"pos_y": -464,
					"node_guid": "A923DB18400B4BC115092CA3B975A6DB",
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
					"uid": "3B3764174DFBE09AC847B6A4B1EAB30D",
					"node_class": "K2Node_Event",
					"pos_x": -2832,
					"pos_y": -1120,
					"node_guid": "3B3764174DFBE09AC847B6A4B1EAB30D",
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
					"uid": "C9D5139F46FC200CDA9782B640C4DE13",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -2832,
					"pos_y": -864,
					"node_guid": "C9D5139F46FC200CDA9782B640C4DE13",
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
					"uid": "BF3CD2EE4452F09C7BE4B0BB6D437B8D",
					"node_class": "K2Node_Event",
					"pos_x": -1920,
					"pos_y": -1136,
					"node_guid": "BF3CD2EE4452F09C7BE4B0BB6D437B8D",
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
					"uid": "3169627E40E8B2B31FCEA0985D8DC35E",
					"node_class": "K2Node_Event",
					"pos_x": -2784,
					"pos_y": -256,
					"node_guid": "3169627E40E8B2B31FCEA0985D8DC35E",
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
					"uid": "BF545ECC468B471A97B01D860CE81DAA",
					"node_class": "K2Node_Event",
					"pos_x": -2784,
					"pos_y": -160,
					"node_guid": "BF545ECC468B471A97B01D860CE81DAA",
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
					"uid": "725D589F4F5B8E6FAA49759F82824353",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1536,
					"pos_y": -1392,
					"node_guid": "725D589F4F5B8E6FAA49759F82824353",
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
					"uid": "68053B214FF6B7403B59019CA512AFB7",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1536,
					"pos_y": -1136,
					"node_guid": "68053B214FF6B7403B59019CA512AFB7",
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
					"uid": "F974C6484E8519510472C89ECB8319E3",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2464,
					"pos_y": -1376,
					"node_guid": "F974C6484E8519510472C89ECB8319E3",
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
					"uid": "48110F3D4CD5F4F5741BE68703FAE166",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2464,
					"pos_y": -1120,
					"node_guid": "48110F3D4CD5F4F5741BE68703FAE166",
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
					"uid": "BBD0AF0B488448EDED865C8F3D0CC281",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2464,
					"pos_y": -880,
					"node_guid": "BBD0AF0B488448EDED865C8F3D0CC281",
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
					"uid": "441B313345B822A3518860945FF31AF8",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -2672,
					"pos_y": -544,
					"node_guid": "441B313345B822A3518860945FF31AF8",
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
						"execute": "47CEF0B44CFBD88615388AA179F17554",
						"Condition": "7045EBE046D718A4EA1F198AE4166BE9",
						"True": "6F0436D74AE58D04025481BEE5C4F2FC",
						"False": "1A992029423F3ED46C9DC6B78C91B95D"
					}
				},
				{
					"uid": "FDB81E944C1068361A5D70A703E7D7A3",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2720,
					"pos_y": -688,
					"node_guid": "FDB81E944C1068361A5D70A703E7D7A3",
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
						"self": "756A953344A6F9400CC4AB858BB5A81F",
						"ReturnValue": "C34F9129456887D483667E844051C1C3"
					}
				},
				{
					"uid": "A6ECF1B64D13E719D1B1CC84853B648D",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -2288,
					"pos_y": -544,
					"node_guid": "A6ECF1B64D13E719D1B1CC84853B648D",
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
						"execute": "1102DCA440B0C2CAEF4C35BAE158BDAB",
						"Condition": "3BD1E2C5491EF6C44C6A46914C6A94DC",
						"True": "B517D5434435125C3F05C8BF3186F0D1",
						"False": "2CCDA9AF44FF939E112AA2A0EB7756B5"
					}
				},
				{
					"uid": "60044CB84D299A61F89D7FA56806B8B5",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2608,
					"pos_y": -864,
					"node_guid": "60044CB84D299A61F89D7FA56806B8B5",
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
						"self": "180D9DD046C16C75CA59E59E16543B3D",
						"ReturnValue": "2BD0D595455E1290B7CC4CB9F7CAE251"
					}
				},
				{
					"uid": "C71D12F743D3E2C5E1CEB88B9A9DE89A",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1936,
					"pos_y": -848,
					"node_guid": "C71D12F743D3E2C5E1CEB88B9A9DE89A",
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
						"self": "65203FF448E1B9C268B738A68DED5C20",
						"ReturnValue": "34C544AF496E228CEACB87A61DB97452"
					}
				},
				{
					"uid": "F0106FE14C060931FBBB3DB53BA8541A",
					"node_class": "K2Node_VariableGet",
					"pos_x": -3008,
					"pos_y": -688,
					"node_guid": "F0106FE14C060931FBBB3DB53BA8541A",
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
						"CharacterMovement": "4C712AAC4392E4690B62DF910C2C2CC5",
						"self": "006869B64C9C569668E58EB073938190"
					}
				},
				{
					"uid": "F85A4CD14677B8C678597E9BCD6F1A14",
					"node_class": "K2Node_VariableGet",
					"pos_x": -2224,
					"pos_y": -848,
					"node_guid": "F85A4CD14677B8C678597E9BCD6F1A14",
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
						"Mesh": "84CC05E6462158B894506DA411F285B5",
						"self": "E20864D64E2C73B1EF32C7A90D937C94"
					}
				},
				{
					"uid": "8A64245F43E57B4F6D678FB0D8598FB9",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1664,
					"pos_y": -672,
					"node_guid": "8A64245F43E57B4F6D678FB0D8598FB9",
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
						"execute": "BBEA2AC5469EAC3444E25586473AE4D0",
						"then": "E91373744D464B59DD08BFA1987270A1",
						"self": "46009D6448BCCBE6460C1BADD5D5DB1C",
						"Asset": "45B74A0B41C80A6345CC3FADBB2C1B05",
						"SlotNodeName": "798D5E8C42BC46B9E317B0BA27FB76DD",
						"BlendInTime": "54825EFD461B3AFA2B94DCB8071881D7",
						"BlendOutTime": "AB9D6B4747C85D075109FAB326AE440B",
						"InPlayRate": "33FB4862417ABC6518EECA941C9C6E20",
						"LoopCount": "F92281DD4CC58D63AA5C4F9E1C19F0EF",
						"BlendOutTriggerTime": "853FCC334D27A3FD4D1DF28779C29445",
						"InTimeToStartMontageAt": "41F3878443A1CE1F7EC15EB8970E6656",
						"ReturnValue": "6932300D4DE7495706CA2ABA2A96C795"
					}
				}
			],
			"connections": [
				{
					"src_node": "205F17944FD073DE66814CA8F804874B",
					"src_pin": "Started",
					"dst_node": "441B313345B822A3518860945FF31AF8",
					"dst_pin": "execute"
				},
				{
					"src_node": "205F17944FD073DE66814CA8F804874B",
					"src_pin": "Completed",
					"dst_node": "74CF32824E729720EE44B583780256C5",
					"dst_pin": "execute"
				},
				{
					"src_node": "538B357B42C94BF236102594CF9FCE45",
					"src_pin": "Triggered",
					"dst_node": "725D589F4F5B8E6FAA49759F82824353",
					"dst_pin": "execute"
				},
				{
					"src_node": "538B357B42C94BF236102594CF9FCE45",
					"src_pin": "ActionValue_X",
					"dst_node": "725D589F4F5B8E6FAA49759F82824353",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "538B357B42C94BF236102594CF9FCE45",
					"src_pin": "ActionValue_Y",
					"dst_node": "725D589F4F5B8E6FAA49759F82824353",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "8ED985B94661606D5EFEDBB9FAF07F6D",
					"src_pin": "Triggered",
					"dst_node": "F974C6484E8519510472C89ECB8319E3",
					"dst_pin": "execute"
				},
				{
					"src_node": "8ED985B94661606D5EFEDBB9FAF07F6D",
					"src_pin": "ActionValue_X",
					"dst_node": "F974C6484E8519510472C89ECB8319E3",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "8ED985B94661606D5EFEDBB9FAF07F6D",
					"src_pin": "ActionValue_Y",
					"dst_node": "F974C6484E8519510472C89ECB8319E3",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "3B3764174DFBE09AC847B6A4B1EAB30D",
					"src_pin": "then",
					"dst_node": "48110F3D4CD5F4F5741BE68703FAE166",
					"dst_pin": "execute"
				},
				{
					"src_node": "3B3764174DFBE09AC847B6A4B1EAB30D",
					"src_pin": "Axis_X",
					"dst_node": "48110F3D4CD5F4F5741BE68703FAE166",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "3B3764174DFBE09AC847B6A4B1EAB30D",
					"src_pin": "Axis_Y",
					"dst_node": "48110F3D4CD5F4F5741BE68703FAE166",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "C9D5139F46FC200CDA9782B640C4DE13",
					"src_pin": "Triggered",
					"dst_node": "BBD0AF0B488448EDED865C8F3D0CC281",
					"dst_pin": "execute"
				},
				{
					"src_node": "C9D5139F46FC200CDA9782B640C4DE13",
					"src_pin": "ActionValue_X",
					"dst_node": "BBD0AF0B488448EDED865C8F3D0CC281",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "C9D5139F46FC200CDA9782B640C4DE13",
					"src_pin": "ActionValue_Y",
					"dst_node": "BBD0AF0B488448EDED865C8F3D0CC281",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "BF3CD2EE4452F09C7BE4B0BB6D437B8D",
					"src_pin": "then",
					"dst_node": "68053B214FF6B7403B59019CA512AFB7",
					"dst_pin": "execute"
				},
				{
					"src_node": "BF3CD2EE4452F09C7BE4B0BB6D437B8D",
					"src_pin": "Axis_X",
					"dst_node": "68053B214FF6B7403B59019CA512AFB7",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "BF3CD2EE4452F09C7BE4B0BB6D437B8D",
					"src_pin": "Axis_Y",
					"dst_node": "68053B214FF6B7403B59019CA512AFB7",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "3169627E40E8B2B31FCEA0985D8DC35E",
					"src_pin": "then",
					"dst_node": "441B313345B822A3518860945FF31AF8",
					"dst_pin": "execute"
				},
				{
					"src_node": "BF545ECC468B471A97B01D860CE81DAA",
					"src_pin": "then",
					"dst_node": "74CF32824E729720EE44B583780256C5",
					"dst_pin": "execute"
				},
				{
					"src_node": "441B313345B822A3518860945FF31AF8",
					"src_pin": "then",
					"dst_node": "A6ECF1B64D13E719D1B1CC84853B648D",
					"dst_pin": "execute"
				},
				{
					"src_node": "441B313345B822A3518860945FF31AF8",
					"src_pin": "else",
					"dst_node": "A923DB18400B4BC115092CA3B975A6DB",
					"dst_pin": "execute"
				},
				{
					"src_node": "FDB81E944C1068361A5D70A703E7D7A3",
					"src_pin": "ReturnValue",
					"dst_node": "441B313345B822A3518860945FF31AF8",
					"dst_pin": "Condition"
				},
				{
					"src_node": "A6ECF1B64D13E719D1B1CC84853B648D",
					"src_pin": "then",
					"dst_node": "8A64245F43E57B4F6D678FB0D8598FB9",
					"dst_pin": "execute"
				},
				{
					"src_node": "A6ECF1B64D13E719D1B1CC84853B648D",
					"src_pin": "else",
					"dst_node": "A923DB18400B4BC115092CA3B975A6DB",
					"dst_pin": "execute"
				},
				{
					"src_node": "60044CB84D299A61F89D7FA56806B8B5",
					"src_pin": "ReturnValue",
					"dst_node": "A6ECF1B64D13E719D1B1CC84853B648D",
					"dst_pin": "Condition"
				},
				{
					"src_node": "C71D12F743D3E2C5E1CEB88B9A9DE89A",
					"src_pin": "ReturnValue",
					"dst_node": "8A64245F43E57B4F6D678FB0D8598FB9",
					"dst_pin": "self"
				},
				{
					"src_node": "F0106FE14C060931FBBB3DB53BA8541A",
					"src_pin": "CharacterMovement",
					"dst_node": "FDB81E944C1068361A5D70A703E7D7A3",
					"dst_pin": "self"
				},
				{
					"src_node": "F85A4CD14677B8C678597E9BCD6F1A14",
					"src_pin": "Mesh",
					"dst_node": "C71D12F743D3E2C5E1CEB88B9A9DE89A",
					"dst_pin": "self"
				},
				{
					"src_node": "8A64245F43E57B4F6D678FB0D8598FB9",
					"src_pin": "then",
					"dst_node": "A923DB18400B4BC115092CA3B975A6DB",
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
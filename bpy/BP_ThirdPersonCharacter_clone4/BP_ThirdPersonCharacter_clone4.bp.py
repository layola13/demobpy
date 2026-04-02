# -*- coding: utf-8 -*-
"""
UE Blueprint Export
path:    /Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter_clone4.BP_ThirdPersonCharacter_clone4
Parent:  /Script/Engine.Character
Type:    Normal
Schema:  1
"""
import json

# bp contains the full Blueprint structure in a single LLM-readable Python file.
bp = json.loads(r'''{
	"path": "/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter_clone4.BP_ThirdPersonCharacter_clone4",
	"parent": "/Script/Engine.Character",
	"bp_type": "Normal",
	"name": "BP_ThirdPersonCharacter_clone4",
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
					"uid": "3B93C8274B6C330101F0A5820B8A7E8A",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": -128,
					"pos_y": -208,
					"node_guid": "3B93C8274B6C330101F0A5820B8A7E8A",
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
					"uid": "6A411238434855F872FC4488F87AEE57",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 384,
					"pos_y": -1920,
					"node_guid": "6A411238434855F872FC4488F87AEE57",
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
					"uid": "E401B512435A55766A6D9CA298F78902",
					"node_class": "K2Node_CallFunction",
					"pos_x": 592,
					"pos_y": -1936,
					"node_guid": "E401B512435A55766A6D9CA298F78902",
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
					"uid": "E969FA554054DA53CB10F6B2AC0F0024",
					"node_class": "K2Node_CallFunction",
					"pos_x": 960,
					"pos_y": -1936,
					"node_guid": "E969FA554054DA53CB10F6B2AC0F0024",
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
					"src_node": "6A411238434855F872FC4488F87AEE57",
					"src_pin": "then",
					"dst_node": "E401B512435A55766A6D9CA298F78902",
					"dst_pin": "execute"
				},
				{
					"src_node": "6A411238434855F872FC4488F87AEE57",
					"src_pin": "X Axis",
					"dst_node": "E401B512435A55766A6D9CA298F78902",
					"dst_pin": "Val"
				},
				{
					"src_node": "6A411238434855F872FC4488F87AEE57",
					"src_pin": "Y Axis",
					"dst_node": "E969FA554054DA53CB10F6B2AC0F0024",
					"dst_pin": "Val"
				},
				{
					"src_node": "E401B512435A55766A6D9CA298F78902",
					"src_pin": "then",
					"dst_node": "E969FA554054DA53CB10F6B2AC0F0024",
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
					"uid": "66D6B65E4060DF68C2C230905FC0B74E",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 384,
					"pos_y": -1088,
					"node_guid": "66D6B65E4060DF68C2C230905FC0B74E",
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
					"uid": "3754BBAA4F3D558DC8CC36831262D4FE",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1232,
					"pos_y": -1184,
					"node_guid": "3754BBAA4F3D558DC8CC36831262D4FE",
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
					"uid": "402DCD764BD162050ADD98921DA5B91B",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2160,
					"pos_y": -1184,
					"node_guid": "402DCD764BD162050ADD98921DA5B91B",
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
					"uid": "5EC7DBA643870B8B08A9E1A234F28470",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1472,
					"pos_y": -1111,
					"node_guid": "5EC7DBA643870B8B08A9E1A234F28470",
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
					"uid": "4F87ED9D480FB3EA49DD168CB9CCDAF6",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1776,
					"pos_y": -1102,
					"node_guid": "4F87ED9D480FB3EA49DD168CB9CCDAF6",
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
					"uid": "BE484F8C40439188EACCF8908B6C8C8D",
					"node_class": "K2Node_CallFunction",
					"pos_x": 864,
					"pos_y": -1101,
					"node_guid": "BE484F8C40439188EACCF8908B6C8C8D",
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
					"uid": "D53713C74C75F8179E4B9E9A7C195709",
					"node_class": "K2Node_CallFunction",
					"pos_x": 560,
					"pos_y": -1116,
					"node_guid": "D53713C74C75F8179E4B9E9A7C195709",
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
					"src_node": "66D6B65E4060DF68C2C230905FC0B74E",
					"src_pin": "then",
					"dst_node": "3754BBAA4F3D558DC8CC36831262D4FE",
					"dst_pin": "execute"
				},
				{
					"src_node": "66D6B65E4060DF68C2C230905FC0B74E",
					"src_pin": "X Axis",
					"dst_node": "3754BBAA4F3D558DC8CC36831262D4FE",
					"dst_pin": "ScaleValue"
				},
				{
					"src_node": "66D6B65E4060DF68C2C230905FC0B74E",
					"src_pin": "Y Axis",
					"dst_node": "402DCD764BD162050ADD98921DA5B91B",
					"dst_pin": "ScaleValue"
				},
				{
					"src_node": "3754BBAA4F3D558DC8CC36831262D4FE",
					"src_pin": "then",
					"dst_node": "402DCD764BD162050ADD98921DA5B91B",
					"dst_pin": "execute"
				},
				{
					"src_node": "5EC7DBA643870B8B08A9E1A234F28470",
					"src_pin": "ReturnValue_Yaw",
					"dst_node": "4F87ED9D480FB3EA49DD168CB9CCDAF6",
					"dst_pin": "InRot_Yaw"
				},
				{
					"src_node": "4F87ED9D480FB3EA49DD168CB9CCDAF6",
					"src_pin": "ReturnValue",
					"dst_node": "402DCD764BD162050ADD98921DA5B91B",
					"dst_pin": "WorldDirection"
				},
				{
					"src_node": "BE484F8C40439188EACCF8908B6C8C8D",
					"src_pin": "ReturnValue",
					"dst_node": "3754BBAA4F3D558DC8CC36831262D4FE",
					"dst_pin": "WorldDirection"
				},
				{
					"src_node": "D53713C74C75F8179E4B9E9A7C195709",
					"src_pin": "ReturnValue_Roll",
					"dst_node": "BE484F8C40439188EACCF8908B6C8C8D",
					"dst_pin": "InRot_Roll"
				},
				{
					"src_node": "D53713C74C75F8179E4B9E9A7C195709",
					"src_pin": "ReturnValue_Yaw",
					"dst_node": "BE484F8C40439188EACCF8908B6C8C8D",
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
					"uid": "75C98C91437AC1D71413EE842BA03118",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -2784,
					"pos_y": -160,
					"node_guid": "75C98C91437AC1D71413EE842BA03118",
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
					"uid": "67044A224FB0E6F4A2E396A944CA5373",
					"node_class": "K2Node_Event",
					"pos_x": -2416,
					"pos_y": -320,
					"node_guid": "67044A224FB0E6F4A2E396A944CA5373",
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
					"uid": "959716C24528B44C01FED1B979E1FE63",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2784,
					"pos_y": -256,
					"node_guid": "959716C24528B44C01FED1B979E1FE63",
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
					"uid": "44439A6B414EDB47E863E68A18CFCD9C",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": 768,
					"pos_y": -1168,
					"node_guid": "44439A6B414EDB47E863E68A18CFCD9C",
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
					"uid": "987179C54FF1150A1DA8458B5E79AA7D",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": 768,
					"pos_y": -944,
					"node_guid": "987179C54FF1150A1DA8458B5E79AA7D",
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
					"uid": "DFFC0BEE498DBE6D1BD9879210E6CD31",
					"node_class": "K2Node_Event",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "DFFC0BEE498DBE6D1BD9879210E6CD31",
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
					"uid": "5A3F3CC14D2A2B6074FA02AEFAC628CA",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "5A3F3CC14D2A2B6074FA02AEFAC628CA",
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
					"uid": "A0613ACD45801D54758F479076B2E4D4",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "A0613ACD45801D54758F479076B2E4D4",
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
					"uid": "264BCD474BAA6EACE390D98542B36918",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -2416,
					"pos_y": -464,
					"node_guid": "264BCD474BAA6EACE390D98542B36918",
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
					"uid": "2A936F8C4DFFCEEAB10997BD75FB719A",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 2304,
					"pos_y": -1888,
					"node_guid": "2A936F8C4DFFCEEAB10997BD75FB719A",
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
					"uid": "9786ECAB463B1F1B3037F39E6721E7A7",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2304,
					"pos_y": -1664,
					"node_guid": "9786ECAB463B1F1B3037F39E6721E7A7",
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
					"uid": "2072B97449FE1D3DF9A9DDB0F2D309DB",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2832,
					"pos_y": -1120,
					"node_guid": "2072B97449FE1D3DF9A9DDB0F2D309DB",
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
					"uid": "63063CFC47C9F52CB2B77F9C6FE19636",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": -1920,
					"pos_y": -1136,
					"node_guid": "63063CFC47C9F52CB2B77F9C6FE19636",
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
					"uid": "25AFA9C245F90FEED15EB8B1DD4BBF84",
					"node_class": "K2Node_CallFunction",
					"pos_x": 384,
					"pos_y": -1168,
					"node_guid": "25AFA9C245F90FEED15EB8B1DD4BBF84",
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
					"uid": "E6909EE842197B6B03FBB881FE6974D8",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 2304,
					"pos_y": -1440,
					"node_guid": "E6909EE842197B6B03FBB881FE6974D8",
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
					"uid": "A615357D457028E9EDB31DA43788D7E4",
					"node_class": "K2Node_CallFunction",
					"pos_x": 768,
					"pos_y": -720,
					"node_guid": "A615357D457028E9EDB31DA43788D7E4",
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
					"uid": "0BCD62A04D6D0C0EF739129CCD599DBE",
					"node_class": "K2Node_Event",
					"pos_x": -1536,
					"pos_y": -1392,
					"node_guid": "0BCD62A04D6D0C0EF739129CCD599DBE",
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
					"uid": "D87419B9496C20360AB8F2ADCC3BC8DA",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": 768,
					"pos_y": -496,
					"node_guid": "D87419B9496C20360AB8F2ADCC3BC8DA",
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
					"uid": "2D1DA97241AE3C5B559AF483D38D700F",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -1536,
					"pos_y": -1136,
					"node_guid": "2D1DA97241AE3C5B559AF483D38D700F",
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
					"uid": "B45D6689477408F68397A69E10EFB3B2",
					"node_class": "K2Node_Event",
					"pos_x": 768,
					"pos_y": -272,
					"node_guid": "B45D6689477408F68397A69E10EFB3B2",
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
					"uid": "BA12BF6F4F53B8217E580590CDB65A85",
					"node_class": "K2Node_Event",
					"pos_x": -2464,
					"pos_y": -1376,
					"node_guid": "BA12BF6F4F53B8217E580590CDB65A85",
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
					"uid": "9A76FE2243A4EBD85E5850827E539B7F",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 1152,
					"pos_y": -1392,
					"node_guid": "9A76FE2243A4EBD85E5850827E539B7F",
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
					"uid": "37FAB1AC4E6B339D3D22039561963A18",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -2464,
					"pos_y": -1120,
					"node_guid": "37FAB1AC4E6B339D3D22039561963A18",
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
					"uid": "CCEC87D743CAC67AD8251CB45FF60C5D",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1152,
					"pos_y": -1168,
					"node_guid": "CCEC87D743CAC67AD8251CB45FF60C5D",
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
					"uid": "A641FD5A48466EF465617A972C4949C8",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -2464,
					"pos_y": -880,
					"node_guid": "A641FD5A48466EF465617A972C4949C8",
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
					"uid": "F44A960140A9948CCE322C8DA3CE8D32",
					"node_class": "K2Node_CallFunction",
					"pos_x": 384,
					"pos_y": -944,
					"node_guid": "F44A960140A9948CCE322C8DA3CE8D32",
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
					"uid": "D49CEBDF400CBAA32BBE64A480C4C388",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 384,
					"pos_y": -720,
					"node_guid": "D49CEBDF400CBAA32BBE64A480C4C388",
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
					"uid": "0ED66FD3490A81771AA88A82F3F98A64",
					"node_class": "K2Node_CallFunction",
					"pos_x": 384,
					"pos_y": -496,
					"node_guid": "0ED66FD3490A81771AA88A82F3F98A64",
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
					"uid": "218AA61A4EB237E6E675F1AA08CE2808",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 384,
					"pos_y": -272,
					"node_guid": "218AA61A4EB237E6E675F1AA08CE2808",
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
					"uid": "76F942F44BEFD74682546488BC490996",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1920,
					"pos_y": -944,
					"node_guid": "76F942F44BEFD74682546488BC490996",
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
					"uid": "EF47E1FC479898B32268AAB5724FCFA2",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 768,
					"pos_y": -1392,
					"node_guid": "EF47E1FC479898B32268AAB5724FCFA2",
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
					"uid": "4A7959E54E679AA5FB55C28D4EBC66DF",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1152,
					"pos_y": -944,
					"node_guid": "4A7959E54E679AA5FB55C28D4EBC66DF",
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
					"uid": "B67C042A4FE762EE28F3E8932B9A5AA8",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 1152,
					"pos_y": -720,
					"node_guid": "B67C042A4FE762EE28F3E8932B9A5AA8",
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
					"uid": "C3758C684CD2BCC2A46654BE70EACCB7",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "C3758C684CD2BCC2A46654BE70EACCB7",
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
						"ErrorTolerance": "F3CDB62241C18D8AB60E91BC7ABD4EA9"
					}
				},
				{
					"uid": "0A929772481BD56D631C8B9A9D4D33E6",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "0A929772481BD56D631C8B9A9D4D33E6",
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
					"uid": "ADE0863A4436A43517572981A899DB22",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "ADE0863A4436A43517572981A899DB22",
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
					"uid": "7DE9A71643E0AE5978EB498943B0D399",
					"node_class": "K2Node_VariableSet",
					"pos_x": 1152,
					"pos_y": -496,
					"node_guid": "7DE9A71643E0AE5978EB498943B0D399",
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
						"VariableGuid": "F5FD709C4EF3F6D61A0EA091AF9E0FC7",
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
					"uid": "5FA0B7EE46A1D81339D8C6A33A6772BC",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 1152,
					"pos_y": -272,
					"node_guid": "5FA0B7EE46A1D81339D8C6A33A6772BC",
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
					"uid": "D408ECC0415BC0A42AF6828B7A9869C4",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -1392,
					"node_guid": "D408ECC0415BC0A42AF6828B7A9869C4",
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
					"uid": "038C33794F7CBB0BFCC0B3853D2B2FD4",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 1536,
					"pos_y": -1168,
					"node_guid": "038C33794F7CBB0BFCC0B3853D2B2FD4",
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
					"uid": "959B47C34E459219747A569D8A5D70CE",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -944,
					"node_guid": "959B47C34E459219747A569D8A5D70CE",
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
					"uid": "EA7285984BC2974440DF64AD3410025A",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -272,
					"node_guid": "EA7285984BC2974440DF64AD3410025A",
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
					"uid": "11C6FA3440727EB6CCE1D3B9D56E7986",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1920,
					"pos_y": -1168,
					"node_guid": "11C6FA3440727EB6CCE1D3B9D56E7986",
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
					"uid": "69881DF9473BEC896B0C21BEEDF7E166",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1536,
					"pos_y": -496,
					"node_guid": "69881DF9473BEC896B0C21BEEDF7E166",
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
					"uid": "A1997D7A46A846997E26899FEC2E3985",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1920,
					"pos_y": -1392,
					"node_guid": "A1997D7A46A846997E26899FEC2E3985",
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
					"uid": "18E24BFD40A072B9CFE2F890B074A318",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1920,
					"pos_y": -720,
					"node_guid": "18E24BFD40A072B9CFE2F890B074A318",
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
					"uid": "40D700DA46762B803A4A41A04744B386",
					"node_class": "K2Node_CallFunction",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "40D700DA46762B803A4A41A04744B386",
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
					"uid": "6125553D45D1925F03E32084991E15C6",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "6125553D45D1925F03E32084991E15C6",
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
					"uid": "10F83EF441CAB0B2F7B374BA5CC621C3",
					"node_class": "K2Node_CallFunction",
					"pos_x": 2304,
					"pos_y": -1216,
					"node_guid": "10F83EF441CAB0B2F7B374BA5CC621C3",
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
					"uid": "0BE2B6F54599DE4D5ED5D5B890FBDC61",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2304,
					"pos_y": -992,
					"node_guid": "0BE2B6F54599DE4D5ED5D5B890FBDC61",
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
						"VariableGuid": "F7C6CF1B490F68BC507E5195C25C8F20",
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
					"uid": "66E1D2BD444B68D0E60A888987D42E91",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2304,
					"pos_y": -768,
					"node_guid": "66E1D2BD444B68D0E60A888987D42E91",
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
						"VariableGuid": "F5FD709C4EF3F6D61A0EA091AF9E0FC7",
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
					"uid": "9D40110644F1657E59440A9C4F38261A",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2688,
					"pos_y": -1888,
					"node_guid": "9D40110644F1657E59440A9C4F38261A",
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
						"VariableGuid": "F7C6CF1B490F68BC507E5195C25C8F20",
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
					"uid": "3932D068463E64F2DBFFABBCB72E3C20",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -1664,
					"node_guid": "3932D068463E64F2DBFFABBCB72E3C20",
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
						"VariableGuid": "F7C6CF1B490F68BC507E5195C25C8F20",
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
					"uid": "694676F64539049EC59BF28B0EA386CA",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -1440,
					"node_guid": "694676F64539049EC59BF28B0EA386CA",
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
						"VariableGuid": "F5FD709C4EF3F6D61A0EA091AF9E0FC7",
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
					"uid": "322C0DEF4ACCAE6E6C469E8065022550",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -1216,
					"node_guid": "322C0DEF4ACCAE6E6C469E8065022550",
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
						"self": "5AC9457C4FADC28FBFD069B57DA8CBC8"
					}
				},
				{
					"uid": "CC1D0BA947166FEF7722FDB33F873100",
					"node_class": "K2Node_VariableGet",
					"pos_x": 2688,
					"pos_y": -992,
					"node_guid": "CC1D0BA947166FEF7722FDB33F873100",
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
						"self": "A46E5116402D18E930E7B8AF7BB4B6A8"
					}
				},
				{
					"uid": "B0CBF2C54990E60742FFBDACB07270EC",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -3200,
					"pos_y": -1760,
					"node_guid": "B0CBF2C54990E60742FFBDACB07270EC",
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
					"uid": "E6A67EE84C3D38DB6E6C538218560FDE",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -3200,
					"pos_y": -1536,
					"node_guid": "E6A67EE84C3D38DB6E6C538218560FDE",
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
					"uid": "7250E07040CD1AB6EE77A9A24B8F15F5",
					"node_class": "K2Node_EnhancedInputAction",
					"pos_x": -3200,
					"pos_y": -1312,
					"node_guid": "7250E07040CD1AB6EE77A9A24B8F15F5",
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
					"uid": "A22489B2432C3D321F98E496530A49E2",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 2688,
					"pos_y": -768,
					"node_guid": "A22489B2432C3D321F98E496530A49E2",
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
					"uid": "A97D751E49980AD4584BA99A2A935AC7",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -1888,
					"node_guid": "A97D751E49980AD4584BA99A2A935AC7",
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
					"uid": "A7B4D40745C848F3B2CB36A62F8AD048",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3072,
					"pos_y": -1888,
					"node_guid": "A7B4D40745C848F3B2CB36A62F8AD048",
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
					"uid": "5AA5956246F1C23C615989A4C27F77A0",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -1664,
					"node_guid": "5AA5956246F1C23C615989A4C27F77A0",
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
					"uid": "3E3970C943CCC70D2F616EA1AB70AD91",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3072,
					"pos_y": -1664,
					"node_guid": "3E3970C943CCC70D2F616EA1AB70AD91",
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
					"uid": "79198F554A2F3FB53A1359B2FFBC9DCC",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -1440,
					"node_guid": "79198F554A2F3FB53A1359B2FFBC9DCC",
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
					"uid": "9B861C66422BAC9D5411369429AFD3F7",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3072,
					"pos_y": -1440,
					"node_guid": "9B861C66422BAC9D5411369429AFD3F7",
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
					"uid": "E869C6364DFD1201652D1D89B300C3CC",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -1216,
					"node_guid": "E869C6364DFD1201652D1D89B300C3CC",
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
					"uid": "7AA2CED04E5591E38D4C78AA3D2D1E62",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3072,
					"pos_y": -1216,
					"node_guid": "7AA2CED04E5591E38D4C78AA3D2D1E62",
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
					"uid": "C18FB98149E8F0006F0F5AA3DD6696C5",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2768,
					"pos_y": -992,
					"node_guid": "C18FB98149E8F0006F0F5AA3DD6696C5",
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
					"uid": "83B36AD34E39069EF66943AC990C1426",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3072,
					"pos_y": -992,
					"node_guid": "83B36AD34E39069EF66943AC990C1426",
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
						"VariableGuid": "4D189F3C479E6D4690B341975D356D22",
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
					"uid": "0D14196F4B2FA24A0BD5FF827365521C",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3072,
					"pos_y": -768,
					"node_guid": "0D14196F4B2FA24A0BD5FF827365521C",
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
						"VariableGuid": "4D189F3C479E6D4690B341975D356D22",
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
					"uid": "A285F48A4A7B6281F8777DB0826E8E97",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3456,
					"pos_y": -1888,
					"node_guid": "A285F48A4A7B6281F8777DB0826E8E97",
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
						"VariableGuid": "4D189F3C479E6D4690B341975D356D22",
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
					"uid": "56AC35EB41461D01BCDE7BB55526F156",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -1664,
					"node_guid": "56AC35EB41461D01BCDE7BB55526F156",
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
						"VariableGuid": "09BF590E4B1AE2281D764FACDE07B642",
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
					"uid": "384369DA4C470B0BD085C689C0659D6A",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -1440,
					"node_guid": "384369DA4C470B0BD085C689C0659D6A",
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
						"VariableGuid": "09BF590E4B1AE2281D764FACDE07B642",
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
					"uid": "456F5B4B447D2A3579B0338DC74D5AB3",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3456,
					"pos_y": -1216,
					"node_guid": "456F5B4B447D2A3579B0338DC74D5AB3",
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
						"VariableGuid": "09BF590E4B1AE2281D764FACDE07B642",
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
					"uid": "B05181D4472E50634B000AB8C39D4B15",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -992,
					"node_guid": "B05181D4472E50634B000AB8C39D4B15",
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
						"VariableGuid": "032E6739460EF6DD3189DDBF268CB9BE",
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
					"uid": "F313970F44AABCB9728A539DC91455EA",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3456,
					"pos_y": -768,
					"node_guid": "F313970F44AABCB9728A539DC91455EA",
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
						"VariableGuid": "032E6739460EF6DD3189DDBF268CB9BE",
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
					"uid": "1AD9C61A43703305ABC4A682F72987F5",
					"node_class": "K2Node_VariableSet",
					"pos_x": 3840,
					"pos_y": -1888,
					"node_guid": "1AD9C61A43703305ABC4A682F72987F5",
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
						"VariableGuid": "032E6739460EF6DD3189DDBF268CB9BE",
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
					"uid": "3ED9D5D949DB90031D1390957DB46229",
					"node_class": "K2Node_VariableGet",
					"pos_x": 3840,
					"pos_y": -1664,
					"node_guid": "3ED9D5D949DB90031D1390957DB46229",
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
						"VariableGuid": "032E6739460EF6DD3189DDBF268CB9BE",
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
					"uid": "CA0F4DBF46FC599391F136B34466CC66",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3840,
					"pos_y": -1440,
					"node_guid": "CA0F4DBF46FC599391F136B34466CC66",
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
					"uid": "C854D19B42934DBFEFB6CA87C5F84341",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1456,
					"pos_y": -1600,
					"node_guid": "C854D19B42934DBFEFB6CA87C5F84341",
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
					"uid": "DE23D8A845136C67EF1FE69A1508B057",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3840,
					"pos_y": -1216,
					"node_guid": "DE23D8A845136C67EF1FE69A1508B057",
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
					"uid": "A56CDB264FAB5C321DEC4DBCE83CC356",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1456,
					"pos_y": -1232,
					"node_guid": "A56CDB264FAB5C321DEC4DBCE83CC356",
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
					"uid": "A4FADB904CD4DD80722C30A9C826836F",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3840,
					"pos_y": -992,
					"node_guid": "A4FADB904CD4DD80722C30A9C826836F",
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
					"uid": "E7D96DF140FB6645DF0570B459FC5846",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2368,
					"pos_y": -1520,
					"node_guid": "E7D96DF140FB6645DF0570B459FC5846",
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
					"uid": "5B4B3BE747AF95A5723D84ABF2633B19",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 3840,
					"pos_y": -768,
					"node_guid": "5B4B3BE747AF95A5723D84ABF2633B19",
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
					"uid": "68EA868D4D4232BBB5BB5EAFE28340CE",
					"node_class": "K2Node_CallFunction",
					"pos_x": -2368,
					"pos_y": -1008,
					"node_guid": "68EA868D4D4232BBB5BB5EAFE28340CE",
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
					"uid": "C66742E34F4D3B3B894CAD97AF9ACD63",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 4224,
					"pos_y": -1888,
					"node_guid": "C66742E34F4D3B3B894CAD97AF9ACD63",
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
						"ErrorTolerance": "2080BCDB4396878520CB118F7E24455B"
					}
				},
				{
					"uid": "EE6FB1834DC46700005BBFBB734D7EDA",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 4224,
					"pos_y": -1664,
					"node_guid": "EE6FB1834DC46700005BBFBB734D7EDA",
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
						"ErrorTolerance": "ED04E17A4AD0F1570D3AED89F334DCE0"
					}
				},
				{
					"uid": "D4ADF0DE4FFB294698277C86FE8E100F",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -1440,
					"node_guid": "D4ADF0DE4FFB294698277C86FE8E100F",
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
					"uid": "8D531E6847BF849C4219C2B8B5BBEF46",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -1216,
					"node_guid": "8D531E6847BF849C4219C2B8B5BBEF46",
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
					"uid": "8538F8FA4D133445B7DC89BB6C29427D",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -992,
					"node_guid": "8538F8FA4D133445B7DC89BB6C29427D",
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
					"uid": "C2DC08CD47D804568291D9BE8DA8F944",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4224,
					"pos_y": -768,
					"node_guid": "C2DC08CD47D804568291D9BE8DA8F944",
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
					"uid": "7157E27E4AB02395223D718BF5D0B1CB",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4608,
					"pos_y": -1888,
					"node_guid": "7157E27E4AB02395223D718BF5D0B1CB",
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
					"uid": "8132BF3C46314B100BA400AA18F7855B",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4608,
					"pos_y": -1664,
					"node_guid": "8132BF3C46314B100BA400AA18F7855B",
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
					"uid": "68B7CFFE43700866426042AE156D9781",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4608,
					"pos_y": -1440,
					"node_guid": "68B7CFFE43700866426042AE156D9781",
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
					"uid": "2C177F5142CC18FCAA0292AD3427458B",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4608,
					"pos_y": -1216,
					"node_guid": "2C177F5142CC18FCAA0292AD3427458B",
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
					"uid": "E9238CA54E89F4CC6F138C9296542BCA",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 4608,
					"pos_y": -992,
					"node_guid": "E9238CA54E89F4CC6F138C9296542BCA",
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
					"uid": "5C3CC8254CF847EF14EE64BADC5BAFC9",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4608,
					"pos_y": -768,
					"node_guid": "5C3CC8254CF847EF14EE64BADC5BAFC9",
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
					"uid": "FCCD1A13479DA4192852E9A8FE46163F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4992,
					"pos_y": -1888,
					"node_guid": "FCCD1A13479DA4192852E9A8FE46163F",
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
					"uid": "325502B64EF9D7D9A12EB7B13EA7F0F7",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4992,
					"pos_y": -1664,
					"node_guid": "325502B64EF9D7D9A12EB7B13EA7F0F7",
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
					"uid": "D727020F480080C23906F8A4C076B9FA",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 4992,
					"pos_y": -1440,
					"node_guid": "D727020F480080C23906F8A4C076B9FA",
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
					"uid": "738B7C6944C48BAEC319119F8973E2E7",
					"node_class": "K2Node_CallFunction",
					"pos_x": 4992,
					"pos_y": -1216,
					"node_guid": "738B7C6944C48BAEC319119F8973E2E7",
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
					"uid": "ED2A26F6492F518F9ED2CE8C8B0753F3",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4992,
					"pos_y": -992,
					"node_guid": "ED2A26F6492F518F9ED2CE8C8B0753F3",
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
						"VariableGuid": "566620EA4DD477475389868C0D791232",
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
					"uid": "142487134A7DFFF7C85972AF16601A05",
					"node_class": "K2Node_VariableSet",
					"pos_x": 4992,
					"pos_y": -768,
					"node_guid": "142487134A7DFFF7C85972AF16601A05",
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
						"VariableGuid": "9A4027844ED0E74944C7A9B091BBE2CA",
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
					"uid": "91A21AAD4CF642D642DF10B74E95962A",
					"node_class": "K2Node_VariableSet",
					"pos_x": 5376,
					"pos_y": -1888,
					"node_guid": "91A21AAD4CF642D642DF10B74E95962A",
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
					"uid": "2C21C6D54C76B342C8C2868728C3D5A4",
					"node_class": "K2Node_VariableGet",
					"pos_x": 5376,
					"pos_y": -1664,
					"node_guid": "2C21C6D54C76B342C8C2868728C3D5A4",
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
						"VariableGuid": "9A4027844ED0E74944C7A9B091BBE2CA",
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
					"uid": "7072721D4537355A6BC303A9DE4BE4DB",
					"node_class": "K2Node_VariableGet",
					"pos_x": 5376,
					"pos_y": -1440,
					"node_guid": "7072721D4537355A6BC303A9DE4BE4DB",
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
						"VariableGuid": "566620EA4DD477475389868C0D791232",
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
					"uid": "FAF199E34DB176F64B1D1597F34855B5",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 5376,
					"pos_y": -1216,
					"node_guid": "FAF199E34DB176F64B1D1597F34855B5",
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
					"uid": "02F7441C43894B9D257BC789B56C8987",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 5376,
					"pos_y": -992,
					"node_guid": "02F7441C43894B9D257BC789B56C8987",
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
					"uid": "E766279D4791DE740FF5BCB19B8E637F",
					"node_class": "K2Node_VariableSet",
					"pos_x": 5376,
					"pos_y": -768,
					"node_guid": "E766279D4791DE740FF5BCB19B8E637F",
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
						"VariableGuid": "566620EA4DD477475389868C0D791232",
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
					"uid": "B1DB2E67481014B68880168BE2B0BFE9",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 5760,
					"pos_y": -1888,
					"node_guid": "B1DB2E67481014B68880168BE2B0BFE9",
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
					"uid": "040879894003A6E3F850239D8D5983F5",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 5760,
					"pos_y": -1664,
					"node_guid": "040879894003A6E3F850239D8D5983F5",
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
						"ErrorTolerance": "60F340784F2DEF54755866883DAF1EF1"
					}
				},
				{
					"uid": "3C2CB78F48F1413DA3348EA82FD6EF7D",
					"node_class": "K2Node_VariableSet",
					"pos_x": 5760,
					"pos_y": -1440,
					"node_guid": "3C2CB78F48F1413DA3348EA82FD6EF7D",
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
					"uid": "2EAF02AF4B388FE106E8739B175EE215",
					"node_class": "K2Node_VariableSet",
					"pos_x": 5760,
					"pos_y": -1216,
					"node_guid": "2EAF02AF4B388FE106E8739B175EE215",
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
						"VariableGuid": "9A4027844ED0E74944C7A9B091BBE2CA",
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
					"uid": "1DD6319E40196E2F8DAD45ABEA1D8FA2",
					"node_class": "K2Node_VariableGet",
					"pos_x": 5760,
					"pos_y": -992,
					"node_guid": "1DD6319E40196E2F8DAD45ABEA1D8FA2",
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
					"uid": "CC8095474CDD1F8B92ABA298C5379452",
					"node_class": "K2Node_Self",
					"pos_x": 5760,
					"pos_y": -768,
					"node_guid": "CC8095474CDD1F8B92ABA298C5379452",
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
					"uid": "06C18BBA46578CCC2D08059BF267F6EF",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6144,
					"pos_y": -1888,
					"node_guid": "06C18BBA46578CCC2D08059BF267F6EF",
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
						"VariableGuid": "FD2EDC1D40579BFC76D3EDBA4851B449",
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
					"uid": "934E66CA42A1B713784AE8832C237788",
					"node_class": "K2Node_CallFunction",
					"pos_x": 6144,
					"pos_y": -1664,
					"node_guid": "934E66CA42A1B713784AE8832C237788",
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
					"uid": "B1DDAB664F4B9B9294146E9541973CAC",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 6144,
					"pos_y": -1440,
					"node_guid": "B1DDAB664F4B9B9294146E9541973CAC",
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
					"uid": "FC67E24E49827A3B31F4129939E5CBC8",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6144,
					"pos_y": -1216,
					"node_guid": "FC67E24E49827A3B31F4129939E5CBC8",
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
						"VariableGuid": "8581F3184A85D5C34729C898DD6A8ED8",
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
					"uid": "9FE13AA8433F9F70FD266EAAA29703CA",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6144,
					"pos_y": -992,
					"node_guid": "9FE13AA8433F9F70FD266EAAA29703CA",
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
						"VariableGuid": "272B6C0549EF1F184A3B5B9280C64F0A",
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
					"uid": "5E1BA97C4F91D9C96BE88292798DC821",
					"node_class": "K2Node_CallFunction",
					"pos_x": 6144,
					"pos_y": -768,
					"node_guid": "5E1BA97C4F91D9C96BE88292798DC821",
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
					"uid": "DBC5553A480F68DA206AC498C324C074",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 6528,
					"pos_y": -1888,
					"node_guid": "DBC5553A480F68DA206AC498C324C074",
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
					"uid": "E760C67B4E5297ABCEB8D98F75005436",
					"node_class": "K2Node_CallFunction",
					"pos_x": 6528,
					"pos_y": -1664,
					"node_guid": "E760C67B4E5297ABCEB8D98F75005436",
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
					"uid": "CA912981475A504CDDE696A7130E2D89",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 6528,
					"pos_y": -1440,
					"node_guid": "CA912981475A504CDDE696A7130E2D89",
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
						"ErrorTolerance": "F86B1AD548D88AE83B2A20A7BD0FD6CA"
					}
				},
				{
					"uid": "2232B3AC40E8011ED37943B8FD2F31AD",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 6528,
					"pos_y": -1216,
					"node_guid": "2232B3AC40E8011ED37943B8FD2F31AD",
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
					"uid": "28D6A91241045BD070B8CBB51C869054",
					"node_class": "K2Node_CallFunction",
					"pos_x": 6528,
					"pos_y": -992,
					"node_guid": "28D6A91241045BD070B8CBB51C869054",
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
					"uid": "EE27BEEC4F2C934699111B93683C4ABF",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6528,
					"pos_y": -768,
					"node_guid": "EE27BEEC4F2C934699111B93683C4ABF",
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
						"VariableGuid": "272B6C0549EF1F184A3B5B9280C64F0A",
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
					"uid": "044CB1A243A87F17FA7F18B5046576E6",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 6912,
					"pos_y": -1888,
					"node_guid": "044CB1A243A87F17FA7F18B5046576E6",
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
					"uid": "1CD09B974C1E12AFDC72568F38BDA83B",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6912,
					"pos_y": -1664,
					"node_guid": "1CD09B974C1E12AFDC72568F38BDA83B",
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
						"VariableGuid": "FD2EDC1D40579BFC76D3EDBA4851B449",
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
					"uid": "F6E2D62B40F4B4E2F2250BAE63582AFD",
					"node_class": "K2Node_CallFunction",
					"pos_x": 6912,
					"pos_y": -1440,
					"node_guid": "F6E2D62B40F4B4E2F2250BAE63582AFD",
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
					"uid": "8B4BC6BA4D7BCD6BD14AA393C9320D26",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 6912,
					"pos_y": -1216,
					"node_guid": "8B4BC6BA4D7BCD6BD14AA393C9320D26",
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
					"uid": "3C7C6D7A406C2D665E9D53B345D83FA0",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6912,
					"pos_y": -992,
					"node_guid": "3C7C6D7A406C2D665E9D53B345D83FA0",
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
						"VariableGuid": "8581F3184A85D5C34729C898DD6A8ED8",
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
					"uid": "C550F35D4D0BB06A4F8D38BBC220AC4F",
					"node_class": "K2Node_VariableSet",
					"pos_x": 6912,
					"pos_y": -768,
					"node_guid": "C550F35D4D0BB06A4F8D38BBC220AC4F",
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
						"VariableGuid": "272B6C0549EF1F184A3B5B9280C64F0A",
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
					"uid": "9BDC49E549A874E757E90A9F1D749D34",
					"node_class": "K2Node_CallFunction",
					"pos_x": 7296,
					"pos_y": -1888,
					"node_guid": "9BDC49E549A874E757E90A9F1D749D34",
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
					"uid": "3D4D3FC047FF9CAFDB27B6A8C14C9F61",
					"node_class": "K2Node_VariableGet",
					"pos_x": 7296,
					"pos_y": -1664,
					"node_guid": "3D4D3FC047FF9CAFDB27B6A8C14C9F61",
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
						"VariableGuid": "272B6C0549EF1F184A3B5B9280C64F0A",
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
					"uid": "C3AEA0974D4B1B0B3DACDFA5908D16AD",
					"node_class": "K2Node_VariableGet",
					"pos_x": 7296,
					"pos_y": -1440,
					"node_guid": "C3AEA0974D4B1B0B3DACDFA5908D16AD",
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
						"VariableGuid": "8581F3184A85D5C34729C898DD6A8ED8",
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
					"uid": "2FD6A9FB4A9CC6B195710982DB882FC9",
					"node_class": "K2Node_VariableGet",
					"pos_x": 7296,
					"pos_y": -1216,
					"node_guid": "2FD6A9FB4A9CC6B195710982DB882FC9",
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
						"VariableGuid": "FD2EDC1D40579BFC76D3EDBA4851B449",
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
					"src_node": "75C98C91437AC1D71413EE842BA03118",
					"src_pin": "Started",
					"dst_node": "63063CFC47C9F52CB2B77F9C6FE19636",
					"dst_pin": "execute"
				},
				{
					"src_node": "75C98C91437AC1D71413EE842BA03118",
					"src_pin": "Completed",
					"dst_node": "E6909EE842197B6B03FBB881FE6974D8",
					"dst_pin": "execute"
				},
				{
					"src_node": "67044A224FB0E6F4A2E396A944CA5373",
					"src_pin": "then",
					"dst_node": "959716C24528B44C01FED1B979E1FE63",
					"dst_pin": "execute"
				},
				{
					"src_node": "44439A6B414EDB47E863E68A18CFCD9C",
					"src_pin": "Triggered",
					"dst_node": "CA0F4DBF46FC599391F136B34466CC66",
					"dst_pin": "execute"
				},
				{
					"src_node": "44439A6B414EDB47E863E68A18CFCD9C",
					"src_pin": "Completed",
					"dst_node": "DE23D8A845136C67EF1FE69A1508B057",
					"dst_pin": "execute"
				},
				{
					"src_node": "44439A6B414EDB47E863E68A18CFCD9C",
					"src_pin": "ActionValue_X",
					"dst_node": "CCEC87D743CAC67AD8251CB45FF60C5D",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "44439A6B414EDB47E863E68A18CFCD9C",
					"src_pin": "ActionValue_Y",
					"dst_node": "CCEC87D743CAC67AD8251CB45FF60C5D",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "44439A6B414EDB47E863E68A18CFCD9C",
					"src_pin": "ActionValue_Y",
					"dst_node": "B05181D4472E50634B000AB8C39D4B15",
					"dst_pin": "MoveForwardAxis"
				},
				{
					"src_node": "987179C54FF1150A1DA8458B5E79AA7D",
					"src_pin": "Triggered",
					"dst_node": "A4FADB904CD4DD80722C30A9C826836F",
					"dst_pin": "execute"
				},
				{
					"src_node": "987179C54FF1150A1DA8458B5E79AA7D",
					"src_pin": "ActionValue_X",
					"dst_node": "0ED66FD3490A81771AA88A82F3F98A64",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "987179C54FF1150A1DA8458B5E79AA7D",
					"src_pin": "ActionValue_Y",
					"dst_node": "0ED66FD3490A81771AA88A82F3F98A64",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "DFFC0BEE498DBE6D1BD9879210E6CD31",
					"src_pin": "then",
					"dst_node": "A0613ACD45801D54758F479076B2E4D4",
					"dst_pin": "execute"
				},
				{
					"src_node": "5A3F3CC14D2A2B6074FA02AEFAC628CA",
					"src_pin": "else",
					"dst_node": "264BCD474BAA6EACE390D98542B36918",
					"dst_pin": "execute"
				},
				{
					"src_node": "A0613ACD45801D54758F479076B2E4D4",
					"src_pin": "else",
					"dst_node": "264BCD474BAA6EACE390D98542B36918",
					"dst_pin": "execute"
				},
				{
					"src_node": "264BCD474BAA6EACE390D98542B36918",
					"src_pin": "then",
					"dst_node": "2A936F8C4DFFCEEAB10997BD75FB719A",
					"dst_pin": "execute"
				},
				{
					"src_node": "264BCD474BAA6EACE390D98542B36918",
					"src_pin": "else",
					"dst_node": "2072B97449FE1D3DF9A9DDB0F2D309DB",
					"dst_pin": "execute"
				},
				{
					"src_node": "2A936F8C4DFFCEEAB10997BD75FB719A",
					"src_pin": "then",
					"dst_node": "9786ECAB463B1F1B3037F39E6721E7A7",
					"dst_pin": "execute"
				},
				{
					"src_node": "2A936F8C4DFFCEEAB10997BD75FB719A",
					"src_pin": "else",
					"dst_node": "2072B97449FE1D3DF9A9DDB0F2D309DB",
					"dst_pin": "execute"
				},
				{
					"src_node": "9786ECAB463B1F1B3037F39E6721E7A7",
					"src_pin": "then",
					"dst_node": "2072B97449FE1D3DF9A9DDB0F2D309DB",
					"dst_pin": "execute"
				},
				{
					"src_node": "63063CFC47C9F52CB2B77F9C6FE19636",
					"src_pin": "then_0",
					"dst_node": "25AFA9C245F90FEED15EB8B1DD4BBF84",
					"dst_pin": "execute"
				},
				{
					"src_node": "63063CFC47C9F52CB2B77F9C6FE19636",
					"src_pin": "then_1",
					"dst_node": "5A3F3CC14D2A2B6074FA02AEFAC628CA",
					"dst_pin": "execute"
				},
				{
					"src_node": "E6909EE842197B6B03FBB881FE6974D8",
					"src_pin": "then_0",
					"dst_node": "A615357D457028E9EDB31DA43788D7E4",
					"dst_pin": "execute"
				},
				{
					"src_node": "E6909EE842197B6B03FBB881FE6974D8",
					"src_pin": "then_1",
					"dst_node": "959716C24528B44C01FED1B979E1FE63",
					"dst_pin": "execute"
				},
				{
					"src_node": "0BCD62A04D6D0C0EF739129CCD599DBE",
					"src_pin": "then",
					"dst_node": "218AA61A4EB237E6E675F1AA08CE2808",
					"dst_pin": "execute"
				},
				{
					"src_node": "0BCD62A04D6D0C0EF739129CCD599DBE",
					"src_pin": "Axis_X",
					"dst_node": "76F942F44BEFD74682546488BC490996",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "0BCD62A04D6D0C0EF739129CCD599DBE",
					"src_pin": "Axis_Y",
					"dst_node": "76F942F44BEFD74682546488BC490996",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "D87419B9496C20360AB8F2ADCC3BC8DA",
					"src_pin": "Triggered",
					"dst_node": "5B4B3BE747AF95A5723D84ABF2633B19",
					"dst_pin": "execute"
				},
				{
					"src_node": "D87419B9496C20360AB8F2ADCC3BC8DA",
					"src_pin": "ActionValue_X",
					"dst_node": "4A7959E54E679AA5FB55C28D4EBC66DF",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "D87419B9496C20360AB8F2ADCC3BC8DA",
					"src_pin": "ActionValue_Y",
					"dst_node": "4A7959E54E679AA5FB55C28D4EBC66DF",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "2D1DA97241AE3C5B559AF483D38D700F",
					"src_pin": "Started",
					"dst_node": "D408ECC0415BC0A42AF6828B7A9869C4",
					"dst_pin": "execute"
				},
				{
					"src_node": "B45D6689477408F68397A69E10EFB3B2",
					"src_pin": "then",
					"dst_node": "1AD9C61A43703305ABC4A682F72987F5",
					"dst_pin": "execute"
				},
				{
					"src_node": "B45D6689477408F68397A69E10EFB3B2",
					"src_pin": "Axis_X",
					"dst_node": "F44A960140A9948CCE322C8DA3CE8D32",
					"dst_pin": "X Axis"
				},
				{
					"src_node": "B45D6689477408F68397A69E10EFB3B2",
					"src_pin": "Axis_Y",
					"dst_node": "F44A960140A9948CCE322C8DA3CE8D32",
					"dst_pin": "Y Axis"
				},
				{
					"src_node": "B45D6689477408F68397A69E10EFB3B2",
					"src_pin": "Axis_Y",
					"dst_node": "1AD9C61A43703305ABC4A682F72987F5",
					"dst_pin": "MoveForwardAxis"
				},
				{
					"src_node": "BA12BF6F4F53B8217E580590CDB65A85",
					"src_pin": "then",
					"dst_node": "9A76FE2243A4EBD85E5850827E539B7F",
					"dst_pin": "execute"
				},
				{
					"src_node": "BA12BF6F4F53B8217E580590CDB65A85",
					"src_pin": "DeltaSeconds",
					"dst_node": "B67C042A4FE762EE28F3E8932B9A5AA8",
					"dst_pin": "B"
				},
				{
					"src_node": "BA12BF6F4F53B8217E580590CDB65A85",
					"src_pin": "DeltaSeconds",
					"dst_node": "0A929772481BD56D631C8B9A9D4D33E6",
					"dst_pin": "A"
				},
				{
					"src_node": "BA12BF6F4F53B8217E580590CDB65A85",
					"src_pin": "DeltaSeconds",
					"dst_node": "02F7441C43894B9D257BC789B56C8987",
					"dst_pin": "B"
				},
				{
					"src_node": "9A76FE2243A4EBD85E5850827E539B7F",
					"src_pin": "then_0",
					"dst_node": "ADE0863A4436A43517572981A899DB22",
					"dst_pin": "execute"
				},
				{
					"src_node": "9A76FE2243A4EBD85E5850827E539B7F",
					"src_pin": "then_1",
					"dst_node": "FAF199E34DB176F64B1D1597F34855B5",
					"dst_pin": "execute"
				},
				{
					"src_node": "9A76FE2243A4EBD85E5850827E539B7F",
					"src_pin": "then_2",
					"dst_node": "D4ADF0DE4FFB294698277C86FE8E100F",
					"dst_pin": "execute"
				},
				{
					"src_node": "9A76FE2243A4EBD85E5850827E539B7F",
					"src_pin": "then_3",
					"dst_node": "DBC5553A480F68DA206AC498C324C074",
					"dst_pin": "execute"
				},
				{
					"src_node": "37FAB1AC4E6B339D3D22039561963A18",
					"src_pin": "else",
					"dst_node": "CCEC87D743CAC67AD8251CB45FF60C5D",
					"dst_pin": "execute"
				},
				{
					"src_node": "A641FD5A48466EF465617A972C4949C8",
					"src_pin": "else",
					"dst_node": "F44A960140A9948CCE322C8DA3CE8D32",
					"dst_pin": "execute"
				},
				{
					"src_node": "D49CEBDF400CBAA32BBE64A480C4C388",
					"src_pin": "else",
					"dst_node": "0ED66FD3490A81771AA88A82F3F98A64",
					"dst_pin": "execute"
				},
				{
					"src_node": "218AA61A4EB237E6E675F1AA08CE2808",
					"src_pin": "else",
					"dst_node": "76F942F44BEFD74682546488BC490996",
					"dst_pin": "execute"
				},
				{
					"src_node": "EF47E1FC479898B32268AAB5724FCFA2",
					"src_pin": "else",
					"dst_node": "4A7959E54E679AA5FB55C28D4EBC66DF",
					"dst_pin": "execute"
				},
				{
					"src_node": "B67C042A4FE762EE28F3E8932B9A5AA8",
					"src_pin": "ReturnValue",
					"dst_node": "7DE9A71643E0AE5978EB498943B0D399",
					"dst_pin": "FaceCameraPulseElapsed"
				},
				{
					"src_node": "B67C042A4FE762EE28F3E8932B9A5AA8",
					"src_pin": "ReturnValue",
					"dst_node": "C3758C684CD2BCC2A46654BE70EACCB7",
					"dst_pin": "A"
				},
				{
					"src_node": "C3758C684CD2BCC2A46654BE70EACCB7",
					"src_pin": "ReturnValue",
					"dst_node": "5FA0B7EE46A1D81339D8C6A33A6772BC",
					"dst_pin": "Condition"
				},
				{
					"src_node": "0A929772481BD56D631C8B9A9D4D33E6",
					"src_pin": "ReturnValue",
					"dst_node": "6125553D45D1925F03E32084991E15C6",
					"dst_pin": "B"
				},
				{
					"src_node": "ADE0863A4436A43517572981A899DB22",
					"src_pin": "then",
					"dst_node": "7DE9A71643E0AE5978EB498943B0D399",
					"dst_pin": "execute"
				},
				{
					"src_node": "7DE9A71643E0AE5978EB498943B0D399",
					"src_pin": "then",
					"dst_node": "5FA0B7EE46A1D81339D8C6A33A6772BC",
					"dst_pin": "execute"
				},
				{
					"src_node": "5FA0B7EE46A1D81339D8C6A33A6772BC",
					"src_pin": "then",
					"dst_node": "10F83EF441CAB0B2F7B374BA5CC621C3",
					"dst_pin": "execute"
				},
				{
					"src_node": "5FA0B7EE46A1D81339D8C6A33A6772BC",
					"src_pin": "else",
					"dst_node": "0BE2B6F54599DE4D5ED5D5B890FBDC61",
					"dst_pin": "execute"
				},
				{
					"src_node": "D408ECC0415BC0A42AF6828B7A9869C4",
					"src_pin": "then",
					"dst_node": "038C33794F7CBB0BFCC0B3853D2B2FD4",
					"dst_pin": "execute"
				},
				{
					"src_node": "038C33794F7CBB0BFCC0B3853D2B2FD4",
					"src_pin": "else",
					"dst_node": "959B47C34E459219747A569D8A5D70CE",
					"dst_pin": "execute"
				},
				{
					"src_node": "959B47C34E459219747A569D8A5D70CE",
					"src_pin": "then",
					"dst_node": "66E1D2BD444B68D0E60A888987D42E91",
					"dst_pin": "execute"
				},
				{
					"src_node": "EA7285984BC2974440DF64AD3410025A",
					"src_pin": "ReturnValue",
					"dst_node": "264BCD474BAA6EACE390D98542B36918",
					"dst_pin": "Condition"
				},
				{
					"src_node": "EA7285984BC2974440DF64AD3410025A",
					"src_pin": "ReturnValue",
					"dst_node": "044CB1A243A87F17FA7F18B5046576E6",
					"dst_pin": "Condition"
				},
				{
					"src_node": "11C6FA3440727EB6CCE1D3B9D56E7986",
					"src_pin": "ReturnValue",
					"dst_node": "2A936F8C4DFFCEEAB10997BD75FB719A",
					"dst_pin": "Condition"
				},
				{
					"src_node": "69881DF9473BEC896B0C21BEEDF7E166",
					"src_pin": "ReturnValue",
					"dst_node": "9786ECAB463B1F1B3037F39E6721E7A7",
					"dst_pin": "self"
				},
				{
					"src_node": "18E24BFD40A072B9CFE2F890B074A318",
					"src_pin": "ReturnValue",
					"dst_node": "10F83EF441CAB0B2F7B374BA5CC621C3",
					"dst_pin": "self"
				},
				{
					"src_node": "40D700DA46762B803A4A41A04744B386",
					"src_pin": "ReturnValue_Roll",
					"dst_node": "10F83EF441CAB0B2F7B374BA5CC621C3",
					"dst_pin": "NewRotation_Roll"
				},
				{
					"src_node": "40D700DA46762B803A4A41A04744B386",
					"src_pin": "ReturnValue_Pitch",
					"dst_node": "10F83EF441CAB0B2F7B374BA5CC621C3",
					"dst_pin": "NewRotation_Pitch"
				},
				{
					"src_node": "40D700DA46762B803A4A41A04744B386",
					"src_pin": "ReturnValue_Yaw",
					"dst_node": "6125553D45D1925F03E32084991E15C6",
					"dst_pin": "A"
				},
				{
					"src_node": "6125553D45D1925F03E32084991E15C6",
					"src_pin": "ReturnValue",
					"dst_node": "10F83EF441CAB0B2F7B374BA5CC621C3",
					"dst_pin": "NewRotation_Yaw"
				},
				{
					"src_node": "66E1D2BD444B68D0E60A888987D42E91",
					"src_pin": "then",
					"dst_node": "9D40110644F1657E59440A9C4F38261A",
					"dst_pin": "execute"
				},
				{
					"src_node": "9D40110644F1657E59440A9C4F38261A",
					"src_pin": "then",
					"dst_node": "044CB1A243A87F17FA7F18B5046576E6",
					"dst_pin": "execute"
				},
				{
					"src_node": "3932D068463E64F2DBFFABBCB72E3C20",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "ADE0863A4436A43517572981A899DB22",
					"dst_pin": "Condition"
				},
				{
					"src_node": "3932D068463E64F2DBFFABBCB72E3C20",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "5A3F3CC14D2A2B6074FA02AEFAC628CA",
					"dst_pin": "Condition"
				},
				{
					"src_node": "3932D068463E64F2DBFFABBCB72E3C20",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "A0613ACD45801D54758F479076B2E4D4",
					"dst_pin": "Condition"
				},
				{
					"src_node": "3932D068463E64F2DBFFABBCB72E3C20",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "37FAB1AC4E6B339D3D22039561963A18",
					"dst_pin": "Condition"
				},
				{
					"src_node": "3932D068463E64F2DBFFABBCB72E3C20",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "A641FD5A48466EF465617A972C4949C8",
					"dst_pin": "Condition"
				},
				{
					"src_node": "3932D068463E64F2DBFFABBCB72E3C20",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "D49CEBDF400CBAA32BBE64A480C4C388",
					"dst_pin": "Condition"
				},
				{
					"src_node": "3932D068463E64F2DBFFABBCB72E3C20",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "218AA61A4EB237E6E675F1AA08CE2808",
					"dst_pin": "Condition"
				},
				{
					"src_node": "3932D068463E64F2DBFFABBCB72E3C20",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "EF47E1FC479898B32268AAB5724FCFA2",
					"dst_pin": "Condition"
				},
				{
					"src_node": "3932D068463E64F2DBFFABBCB72E3C20",
					"src_pin": "FaceCameraPulseActive",
					"dst_node": "038C33794F7CBB0BFCC0B3853D2B2FD4",
					"dst_pin": "Condition"
				},
				{
					"src_node": "694676F64539049EC59BF28B0EA386CA",
					"src_pin": "FaceCameraPulseElapsed",
					"dst_node": "B67C042A4FE762EE28F3E8932B9A5AA8",
					"dst_pin": "A"
				},
				{
					"src_node": "322C0DEF4ACCAE6E6C469E8065022550",
					"src_pin": "CharacterMovement",
					"dst_node": "959B47C34E459219747A569D8A5D70CE",
					"dst_pin": "self"
				},
				{
					"src_node": "322C0DEF4ACCAE6E6C469E8065022550",
					"src_pin": "CharacterMovement",
					"dst_node": "EA7285984BC2974440DF64AD3410025A",
					"dst_pin": "self"
				},
				{
					"src_node": "322C0DEF4ACCAE6E6C469E8065022550",
					"src_pin": "CharacterMovement",
					"dst_node": "7157E27E4AB02395223D718BF5D0B1CB",
					"dst_pin": "self"
				},
				{
					"src_node": "322C0DEF4ACCAE6E6C469E8065022550",
					"src_pin": "CharacterMovement",
					"dst_node": "8132BF3C46314B100BA400AA18F7855B",
					"dst_pin": "self"
				},
				{
					"src_node": "322C0DEF4ACCAE6E6C469E8065022550",
					"src_pin": "CharacterMovement",
					"dst_node": "68B7CFFE43700866426042AE156D9781",
					"dst_pin": "self"
				},
				{
					"src_node": "CC1D0BA947166FEF7722FDB33F873100",
					"src_pin": "Mesh",
					"dst_node": "69881DF9473BEC896B0C21BEEDF7E166",
					"dst_pin": "self"
				},
				{
					"src_node": "B0CBF2C54990E60742FFBDACB07270EC",
					"src_pin": "Triggered",
					"dst_node": "A22489B2432C3D321F98E496530A49E2",
					"dst_pin": "execute"
				},
				{
					"src_node": "B0CBF2C54990E60742FFBDACB07270EC",
					"src_pin": "Completed",
					"dst_node": "A7B4D40745C848F3B2CB36A62F8AD048",
					"dst_pin": "execute"
				},
				{
					"src_node": "E6A67EE84C3D38DB6E6C538218560FDE",
					"src_pin": "Triggered",
					"dst_node": "3E3970C943CCC70D2F616EA1AB70AD91",
					"dst_pin": "execute"
				},
				{
					"src_node": "E6A67EE84C3D38DB6E6C538218560FDE",
					"src_pin": "Completed",
					"dst_node": "9B861C66422BAC9D5411369429AFD3F7",
					"dst_pin": "execute"
				},
				{
					"src_node": "7250E07040CD1AB6EE77A9A24B8F15F5",
					"src_pin": "Triggered",
					"dst_node": "7AA2CED04E5591E38D4C78AA3D2D1E62",
					"dst_pin": "execute"
				},
				{
					"src_node": "A22489B2432C3D321F98E496530A49E2",
					"src_pin": "then_0",
					"dst_node": "A97D751E49980AD4584BA99A2A935AC7",
					"dst_pin": "execute"
				},
				{
					"src_node": "A22489B2432C3D321F98E496530A49E2",
					"src_pin": "then_1",
					"dst_node": "83B36AD34E39069EF66943AC990C1426",
					"dst_pin": "execute"
				},
				{
					"src_node": "A7B4D40745C848F3B2CB36A62F8AD048",
					"src_pin": "then_0",
					"dst_node": "5AA5956246F1C23C615989A4C27F77A0",
					"dst_pin": "execute"
				},
				{
					"src_node": "A7B4D40745C848F3B2CB36A62F8AD048",
					"src_pin": "then_1",
					"dst_node": "0D14196F4B2FA24A0BD5FF827365521C",
					"dst_pin": "execute"
				},
				{
					"src_node": "3E3970C943CCC70D2F616EA1AB70AD91",
					"src_pin": "then_0",
					"dst_node": "79198F554A2F3FB53A1359B2FFBC9DCC",
					"dst_pin": "execute"
				},
				{
					"src_node": "3E3970C943CCC70D2F616EA1AB70AD91",
					"src_pin": "then_1",
					"dst_node": "56AC35EB41461D01BCDE7BB55526F156",
					"dst_pin": "execute"
				},
				{
					"src_node": "9B861C66422BAC9D5411369429AFD3F7",
					"src_pin": "then_0",
					"dst_node": "E869C6364DFD1201652D1D89B300C3CC",
					"dst_pin": "execute"
				},
				{
					"src_node": "9B861C66422BAC9D5411369429AFD3F7",
					"src_pin": "then_1",
					"dst_node": "384369DA4C470B0BD085C689C0659D6A",
					"dst_pin": "execute"
				},
				{
					"src_node": "7AA2CED04E5591E38D4C78AA3D2D1E62",
					"src_pin": "then_0",
					"dst_node": "C18FB98149E8F0006F0F5AA3DD6696C5",
					"dst_pin": "execute"
				},
				{
					"src_node": "7AA2CED04E5591E38D4C78AA3D2D1E62",
					"src_pin": "then_1",
					"dst_node": "E9238CA54E89F4CC6F138C9296542BCA",
					"dst_pin": "execute"
				},
				{
					"src_node": "A285F48A4A7B6281F8777DB0826E8E97",
					"src_pin": "SprintHeld",
					"dst_node": "D4ADF0DE4FFB294698277C86FE8E100F",
					"dst_pin": "Condition"
				},
				{
					"src_node": "456F5B4B447D2A3579B0338DC74D5AB3",
					"src_pin": "WalkHeld",
					"dst_node": "8538F8FA4D133445B7DC89BB6C29427D",
					"dst_pin": "Condition"
				},
				{
					"src_node": "B05181D4472E50634B000AB8C39D4B15",
					"src_pin": "then",
					"dst_node": "37FAB1AC4E6B339D3D22039561963A18",
					"dst_pin": "execute"
				},
				{
					"src_node": "1AD9C61A43703305ABC4A682F72987F5",
					"src_pin": "then",
					"dst_node": "A641FD5A48466EF465617A972C4949C8",
					"dst_pin": "execute"
				},
				{
					"src_node": "3ED9D5D949DB90031D1390957DB46229",
					"src_pin": "MoveForwardAxis",
					"dst_node": "C66742E34F4D3B3B894CAD97AF9ACD63",
					"dst_pin": "A"
				},
				{
					"src_node": "3ED9D5D949DB90031D1390957DB46229",
					"src_pin": "MoveForwardAxis",
					"dst_node": "EE6FB1834DC46700005BBFBB734D7EDA",
					"dst_pin": "A"
				},
				{
					"src_node": "CA0F4DBF46FC599391F136B34466CC66",
					"src_pin": "then_0",
					"dst_node": "C854D19B42934DBFEFB6CA87C5F84341",
					"dst_pin": "execute"
				},
				{
					"src_node": "CA0F4DBF46FC599391F136B34466CC66",
					"src_pin": "then_1",
					"dst_node": "B05181D4472E50634B000AB8C39D4B15",
					"dst_pin": "execute"
				},
				{
					"src_node": "DE23D8A845136C67EF1FE69A1508B057",
					"src_pin": "then_0",
					"dst_node": "A56CDB264FAB5C321DEC4DBCE83CC356",
					"dst_pin": "execute"
				},
				{
					"src_node": "DE23D8A845136C67EF1FE69A1508B057",
					"src_pin": "then_1",
					"dst_node": "F313970F44AABCB9728A539DC91455EA",
					"dst_pin": "execute"
				},
				{
					"src_node": "A4FADB904CD4DD80722C30A9C826836F",
					"src_pin": "then_0",
					"dst_node": "E7D96DF140FB6645DF0570B459FC5846",
					"dst_pin": "execute"
				},
				{
					"src_node": "A4FADB904CD4DD80722C30A9C826836F",
					"src_pin": "then_1",
					"dst_node": "D49CEBDF400CBAA32BBE64A480C4C388",
					"dst_pin": "execute"
				},
				{
					"src_node": "5B4B3BE747AF95A5723D84ABF2633B19",
					"src_pin": "then_0",
					"dst_node": "68EA868D4D4232BBB5BB5EAFE28340CE",
					"dst_pin": "execute"
				},
				{
					"src_node": "5B4B3BE747AF95A5723D84ABF2633B19",
					"src_pin": "then_1",
					"dst_node": "EF47E1FC479898B32268AAB5724FCFA2",
					"dst_pin": "execute"
				},
				{
					"src_node": "C66742E34F4D3B3B894CAD97AF9ACD63",
					"src_pin": "ReturnValue",
					"dst_node": "8D531E6847BF849C4219C2B8B5BBEF46",
					"dst_pin": "Condition"
				},
				{
					"src_node": "C66742E34F4D3B3B894CAD97AF9ACD63",
					"src_pin": "ReturnValue",
					"dst_node": "C2DC08CD47D804568291D9BE8DA8F944",
					"dst_pin": "Condition"
				},
				{
					"src_node": "C66742E34F4D3B3B894CAD97AF9ACD63",
					"src_pin": "ReturnValue",
					"dst_node": "E9238CA54E89F4CC6F138C9296542BCA",
					"dst_pin": "Condition"
				},
				{
					"src_node": "EE6FB1834DC46700005BBFBB734D7EDA",
					"src_pin": "ReturnValue",
					"dst_node": "2C177F5142CC18FCAA0292AD3427458B",
					"dst_pin": "Condition"
				},
				{
					"src_node": "D4ADF0DE4FFB294698277C86FE8E100F",
					"src_pin": "then",
					"dst_node": "8D531E6847BF849C4219C2B8B5BBEF46",
					"dst_pin": "execute"
				},
				{
					"src_node": "D4ADF0DE4FFB294698277C86FE8E100F",
					"src_pin": "else",
					"dst_node": "8538F8FA4D133445B7DC89BB6C29427D",
					"dst_pin": "execute"
				},
				{
					"src_node": "8D531E6847BF849C4219C2B8B5BBEF46",
					"src_pin": "then",
					"dst_node": "7157E27E4AB02395223D718BF5D0B1CB",
					"dst_pin": "execute"
				},
				{
					"src_node": "8D531E6847BF849C4219C2B8B5BBEF46",
					"src_pin": "else",
					"dst_node": "8538F8FA4D133445B7DC89BB6C29427D",
					"dst_pin": "execute"
				},
				{
					"src_node": "8538F8FA4D133445B7DC89BB6C29427D",
					"src_pin": "then",
					"dst_node": "C2DC08CD47D804568291D9BE8DA8F944",
					"dst_pin": "execute"
				},
				{
					"src_node": "8538F8FA4D133445B7DC89BB6C29427D",
					"src_pin": "else",
					"dst_node": "68B7CFFE43700866426042AE156D9781",
					"dst_pin": "execute"
				},
				{
					"src_node": "C2DC08CD47D804568291D9BE8DA8F944",
					"src_pin": "then",
					"dst_node": "8132BF3C46314B100BA400AA18F7855B",
					"dst_pin": "execute"
				},
				{
					"src_node": "C2DC08CD47D804568291D9BE8DA8F944",
					"src_pin": "else",
					"dst_node": "2C177F5142CC18FCAA0292AD3427458B",
					"dst_pin": "execute"
				},
				{
					"src_node": "2C177F5142CC18FCAA0292AD3427458B",
					"src_pin": "then",
					"dst_node": "8132BF3C46314B100BA400AA18F7855B",
					"dst_pin": "execute"
				},
				{
					"src_node": "2C177F5142CC18FCAA0292AD3427458B",
					"src_pin": "else",
					"dst_node": "68B7CFFE43700866426042AE156D9781",
					"dst_pin": "execute"
				},
				{
					"src_node": "E9238CA54E89F4CC6F138C9296542BCA",
					"src_pin": "then",
					"dst_node": "738B7C6944C48BAEC319119F8973E2E7",
					"dst_pin": "execute"
				},
				{
					"src_node": "5C3CC8254CF847EF14EE64BADC5BAFC9",
					"src_pin": "ReturnValue",
					"dst_node": "FCCD1A13479DA4192852E9A8FE46163F",
					"dst_pin": "A"
				},
				{
					"src_node": "FCCD1A13479DA4192852E9A8FE46163F",
					"src_pin": "ReturnValue",
					"dst_node": "D727020F480080C23906F8A4C076B9FA",
					"dst_pin": "B"
				},
				{
					"src_node": "325502B64EF9D7D9A12EB7B13EA7F0F7",
					"src_pin": "ReturnValue",
					"dst_node": "D727020F480080C23906F8A4C076B9FA",
					"dst_pin": "A"
				},
				{
					"src_node": "D727020F480080C23906F8A4C076B9FA",
					"src_pin": "ReturnValue",
					"dst_node": "738B7C6944C48BAEC319119F8973E2E7",
					"dst_pin": "NewLocation"
				},
				{
					"src_node": "738B7C6944C48BAEC319119F8973E2E7",
					"src_pin": "then",
					"dst_node": "ED2A26F6492F518F9ED2CE8C8B0753F3",
					"dst_pin": "execute"
				},
				{
					"src_node": "ED2A26F6492F518F9ED2CE8C8B0753F3",
					"src_pin": "then",
					"dst_node": "142487134A7DFFF7C85972AF16601A05",
					"dst_pin": "execute"
				},
				{
					"src_node": "142487134A7DFFF7C85972AF16601A05",
					"src_pin": "then",
					"dst_node": "91A21AAD4CF642D642DF10B74E95962A",
					"dst_pin": "execute"
				},
				{
					"src_node": "91A21AAD4CF642D642DF10B74E95962A",
					"src_pin": "then",
					"dst_node": "06C18BBA46578CCC2D08059BF267F6EF",
					"dst_pin": "execute"
				},
				{
					"src_node": "2C21C6D54C76B342C8C2868728C3D5A4",
					"src_pin": "DashBlurActive",
					"dst_node": "FAF199E34DB176F64B1D1597F34855B5",
					"dst_pin": "Condition"
				},
				{
					"src_node": "7072721D4537355A6BC303A9DE4BE4DB",
					"src_pin": "DashBlurElapsed",
					"dst_node": "02F7441C43894B9D257BC789B56C8987",
					"dst_pin": "A"
				},
				{
					"src_node": "FAF199E34DB176F64B1D1597F34855B5",
					"src_pin": "then",
					"dst_node": "E766279D4791DE740FF5BCB19B8E637F",
					"dst_pin": "execute"
				},
				{
					"src_node": "02F7441C43894B9D257BC789B56C8987",
					"src_pin": "ReturnValue",
					"dst_node": "E766279D4791DE740FF5BCB19B8E637F",
					"dst_pin": "DashBlurElapsed"
				},
				{
					"src_node": "02F7441C43894B9D257BC789B56C8987",
					"src_pin": "ReturnValue",
					"dst_node": "040879894003A6E3F850239D8D5983F5",
					"dst_pin": "A"
				},
				{
					"src_node": "E766279D4791DE740FF5BCB19B8E637F",
					"src_pin": "then",
					"dst_node": "B1DB2E67481014B68880168BE2B0BFE9",
					"dst_pin": "execute"
				},
				{
					"src_node": "B1DB2E67481014B68880168BE2B0BFE9",
					"src_pin": "then",
					"dst_node": "3C2CB78F48F1413DA3348EA82FD6EF7D",
					"dst_pin": "execute"
				},
				{
					"src_node": "040879894003A6E3F850239D8D5983F5",
					"src_pin": "ReturnValue",
					"dst_node": "B1DB2E67481014B68880168BE2B0BFE9",
					"dst_pin": "Condition"
				},
				{
					"src_node": "3C2CB78F48F1413DA3348EA82FD6EF7D",
					"src_pin": "then",
					"dst_node": "2EAF02AF4B388FE106E8739B175EE215",
					"dst_pin": "execute"
				},
				{
					"src_node": "1DD6319E40196E2F8DAD45ABEA1D8FA2",
					"src_pin": "FollowCamera",
					"dst_node": "91A21AAD4CF642D642DF10B74E95962A",
					"dst_pin": "self"
				},
				{
					"src_node": "1DD6319E40196E2F8DAD45ABEA1D8FA2",
					"src_pin": "FollowCamera",
					"dst_node": "3C2CB78F48F1413DA3348EA82FD6EF7D",
					"dst_pin": "self"
				},
				{
					"src_node": "06C18BBA46578CCC2D08059BF267F6EF",
					"src_pin": "then",
					"dst_node": "5E1BA97C4F91D9C96BE88292798DC821",
					"dst_pin": "execute"
				},
				{
					"src_node": "934E66CA42A1B713784AE8832C237788",
					"src_pin": "ReturnValue",
					"dst_node": "B1DDAB664F4B9B9294146E9541973CAC",
					"dst_pin": "A"
				},
				{
					"src_node": "B1DDAB664F4B9B9294146E9541973CAC",
					"src_pin": "ReturnValue",
					"dst_node": "FC67E24E49827A3B31F4129939E5CBC8",
					"dst_pin": "SlowMoEndTime"
				},
				{
					"src_node": "FC67E24E49827A3B31F4129939E5CBC8",
					"src_pin": "then",
					"dst_node": "9FE13AA8433F9F70FD266EAAA29703CA",
					"dst_pin": "execute"
				},
				{
					"src_node": "5E1BA97C4F91D9C96BE88292798DC821",
					"src_pin": "then",
					"dst_node": "FC67E24E49827A3B31F4129939E5CBC8",
					"dst_pin": "execute"
				},
				{
					"src_node": "DBC5553A480F68DA206AC498C324C074",
					"src_pin": "then",
					"dst_node": "2232B3AC40E8011ED37943B8FD2F31AD",
					"dst_pin": "execute"
				},
				{
					"src_node": "E760C67B4E5297ABCEB8D98F75005436",
					"src_pin": "ReturnValue",
					"dst_node": "CA912981475A504CDDE696A7130E2D89",
					"dst_pin": "A"
				},
				{
					"src_node": "CA912981475A504CDDE696A7130E2D89",
					"src_pin": "ReturnValue",
					"dst_node": "2232B3AC40E8011ED37943B8FD2F31AD",
					"dst_pin": "Condition"
				},
				{
					"src_node": "2232B3AC40E8011ED37943B8FD2F31AD",
					"src_pin": "then",
					"dst_node": "28D6A91241045BD070B8CBB51C869054",
					"dst_pin": "execute"
				},
				{
					"src_node": "28D6A91241045BD070B8CBB51C869054",
					"src_pin": "then",
					"dst_node": "EE27BEEC4F2C934699111B93683C4ABF",
					"dst_pin": "execute"
				},
				{
					"src_node": "044CB1A243A87F17FA7F18B5046576E6",
					"src_pin": "then",
					"dst_node": "1CD09B974C1E12AFDC72568F38BDA83B",
					"dst_pin": "execute"
				},
				{
					"src_node": "1CD09B974C1E12AFDC72568F38BDA83B",
					"src_pin": "then",
					"dst_node": "9BDC49E549A874E757E90A9F1D749D34",
					"dst_pin": "execute"
				},
				{
					"src_node": "F6E2D62B40F4B4E2F2250BAE63582AFD",
					"src_pin": "ReturnValue",
					"dst_node": "8B4BC6BA4D7BCD6BD14AA393C9320D26",
					"dst_pin": "A"
				},
				{
					"src_node": "8B4BC6BA4D7BCD6BD14AA393C9320D26",
					"src_pin": "ReturnValue",
					"dst_node": "3C7C6D7A406C2D665E9D53B345D83FA0",
					"dst_pin": "SlowMoEndTime"
				},
				{
					"src_node": "3C7C6D7A406C2D665E9D53B345D83FA0",
					"src_pin": "then",
					"dst_node": "C550F35D4D0BB06A4F8D38BBC220AC4F",
					"dst_pin": "execute"
				},
				{
					"src_node": "9BDC49E549A874E757E90A9F1D749D34",
					"src_pin": "then",
					"dst_node": "3C7C6D7A406C2D665E9D53B345D83FA0",
					"dst_pin": "execute"
				},
				{
					"src_node": "3D4D3FC047FF9CAFDB27B6A8C14C9F61",
					"src_pin": "SlowMoActive",
					"dst_node": "DBC5553A480F68DA206AC498C324C074",
					"dst_pin": "Condition"
				},
				{
					"src_node": "C3AEA0974D4B1B0B3DACDFA5908D16AD",
					"src_pin": "SlowMoEndTime",
					"dst_node": "CA912981475A504CDDE696A7130E2D89",
					"dst_pin": "B"
				},
				{
					"src_node": "2FD6A9FB4A9CC6B195710982DB882FC9",
					"src_pin": "SlowMoDuration",
					"dst_node": "B1DDAB664F4B9B9294146E9541973CAC",
					"dst_pin": "B"
				},
				{
					"src_node": "2FD6A9FB4A9CC6B195710982DB882FC9",
					"src_pin": "SlowMoDuration",
					"dst_node": "8B4BC6BA4D7BCD6BD14AA393C9320D26",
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
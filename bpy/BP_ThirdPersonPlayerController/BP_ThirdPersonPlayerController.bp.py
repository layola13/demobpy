# -*- coding: utf-8 -*-
"""
UE Blueprint Export
path:    /Game/ThirdPerson/Blueprints/BP_ThirdPersonPlayerController.BP_ThirdPersonPlayerController
Parent:  /Script/Engine.PlayerController
Type:    Normal
Schema:  1
"""
import json

# bp contains the full Blueprint structure in a single LLM-readable Python file.
bp = json.loads(r'''{
	"path": "/Game/ThirdPerson/Blueprints/BP_ThirdPersonPlayerController.BP_ThirdPersonPlayerController",
	"parent": "/Script/Engine.PlayerController",
	"bp_type": "Normal",
	"name": "BP_ThirdPersonPlayerController",
	"interfaces": [],
	"variables": [
		{
			"name": "Touch Controls Widget Class",
			"type": "class/UserWidget",
			"container": "single",
			"default": "/Script/UMG.WidgetBlueprintGeneratedClass'/Game/Input/Touch/UI_TouchSimple.UI_TouchSimple_C'",
			"category": "Input|Touch Controls",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Force Touch Controls",
			"type": "bool",
			"container": "single",
			"default": "False",
			"category": "Input|Touch Controls",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		}
	],
	"dispatchers": [],
	"components": [],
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
					"uid": "09C3A8AD4AD0FA0BC135DEBF1F8DA076",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "09C3A8AD4AD0FA0BC135DEBF1F8DA076",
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
						"then": "9AD8DBBB41ADA0C67D95E6A35FAD7430"
					}
				}
			],
			"connections": []
		},
		{
			"name": "Should Use Touch Controls",
			"graph_type": "function",
			"inputs": [],
			"outputs": [],
			"is_pure": false,
			"category": "",
			"nodes": [
				{
					"uid": "B55C18FD400E8B007C764DAA81ADA442",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "B55C18FD400E8B007C764DAA81ADA442",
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
						"then": "FD13969B446FD14EDAD79695D6B6E4ED"
					}
				},
				{
					"uid": "85CCC2F14A89C49118917590FB993E10",
					"node_class": "K2Node_FunctionResult",
					"pos_x": 1024,
					"pos_y": 0,
					"node_guid": "85CCC2F14A89C49118917590FB993E10",
					"member_name": "",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"Use Mobile Controls": "true"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "83B2C64E425C36E3B73ECBA1C71F8718",
						"Use Mobile Controls": "08FE520540ECCC3E37E6FD9DF93A0652"
					}
				},
				{
					"uid": "10B46A5842131EC75FA02085C03BD392",
					"node_class": "K2Node_FunctionResult",
					"pos_x": 1293,
					"pos_y": 342,
					"node_guid": "10B46A5842131EC75FA02085C03BD392",
					"member_name": "",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"Use Mobile Controls": "false"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "83B2C64E425C36E3B73ECBA1C71F8718",
						"Use Mobile Controls": "08FE520540ECCC3E37E6FD9DF93A0652"
					}
				},
				{
					"uid": "6832D35F4FE72330E6C6C282ADDDC78B",
					"node_class": "K2Node_SwitchString",
					"pos_x": 640,
					"pos_y": 0,
					"node_guid": "6832D35F4FE72330E6C6C282ADDDC78B",
					"member_name": "",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"NotEqual_StriStri": "/Script/Engine.Default__KismetStringLibrary"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Default": "7C6988324AD96A97358EC7AC084AB55D",
						"execute": "62EDAD1341F517A3304918AE81DB3272",
						"Selection": "E1F58F544100139DB2CFAE85209C6B3A",
						"NotEqual_StriStri": "F578292746034633CEA64598D93D0658"
					}
				},
				{
					"uid": "1CB4A89446769775C49D1DAE45A0D1C3",
					"node_class": "K2Node_CallFunction",
					"pos_x": 368,
					"pos_y": 96,
					"node_guid": "1CB4A89446769775C49D1DAE45A0D1C3",
					"member_name": "",
					"function_ref": "/Script/Engine.GameplayStatics::GetPlatformName",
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
						"self": "F370F75A428C65491D85AA95D5C09392",
						"ReturnValue": "89999FBD417C277F512AA3A93814D51E"
					}
				},
				{
					"uid": "9B2FC5114661FD32E2DAA691BB91C5A5",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1085,
					"pos_y": 438,
					"node_guid": "9B2FC5114661FD32E2DAA691BB91C5A5",
					"member_name": "Force Touch Controls",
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
						"VariableGuid": "0021CFBF4D8B569735885E902511AC02",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Force Touch Controls": "41481D02401B1EC5BFF3EB8409AB720E",
						"self": "9BEBA2CD48EA97D2B88B44B28DFE7809"
					}
				}
			],
			"connections": []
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
					"uid": "1CAE74EB44912A0C53269D951AD71D16",
					"node_class": "K2Node_Event",
					"pos_x": -1056,
					"pos_y": -224,
					"node_guid": "1CAE74EB44912A0C53269D951AD71D16",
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
						"OutputDelegate": "54D54F4841242F864247AA9114089894",
						"then": "329F54B24307459C25DE3685372C1896"
					}
				},
				{
					"uid": "9CF363A8965D545B853F3FEEF7D722F9",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 1504,
					"pos_y": -240,
					"node_guid": "9CF363A8965D545B853F3FEEF7D722F9",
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
						"execute": "5041450A488ED566CCF27C9EC7C5712E",
						"then_0": "5B88C05F412F135C441FA4B1C2830F97",
						"then_1": "8777081A4BB9A05AF846839068B772B0"
					}
				},
				{
					"uid": "413E158B4A21D167B11F80940898F7CF",
					"node_class": "K2Node_CallFunction",
					"pos_x": -448,
					"pos_y": -224,
					"node_guid": "413E158B4A21D167B11F80940898F7CF",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "PC BeginPlay",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=1.000000,G=1.000000,B=1.000000,A=1.000000)",
						"Duration": "2.000000",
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
						"execute": "944FD1CE4BEBD35ECFA617A244E0D8A5",
						"then": "7D3A57B44400A862D6EF4480A1DE0116",
						"self": "D0F9E36A4867B8FEFC22D3981979AFE1",
						"WorldContextObject": "5F9BEDC04EEC619909EE60AF0289CE92",
						"InString": "C8840AD44EF957D4A571CBA9FCF7F9B3",
						"bPrintToScreen": "4622D53F4509F15B2A63EC81FF153A1B",
						"bPrintToLog": "19C686FB420171D86998E5A8B6D5BEE9",
						"TextColor": "1AD9AF624B6AFFA9BB7117B32EC30C38",
						"Duration": "B8BAB38E46FDA4BB0B05D5A43A8EF479",
						"Key": "6D5A4FDA4E68BC328B47E3B4F17258E6"
					}
				},
				{
					"uid": "5AF54F08481119AC28A66D98DA3B9152",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -48,
					"pos_y": -224,
					"node_guid": "5AF54F08481119AC28A66D98DA3B9152",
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
						"execute": "420944204DB5773A0DCE258C775DC6D2",
						"Condition": "7822A5CD4F8613168BAF4B8948E55C68",
						"True": "940F98D54A49814FFA817FB715BDDA45",
						"False": "2CB228A04E63E3F6C76493A8FFA4E7E7"
					}
				},
				{
					"uid": "231F6FD5D45A5653850AB45AB5011713",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 1504,
					"pos_y": -16,
					"node_guid": "231F6FD5D45A5653850AB45AB5011713",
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
						"execute": "DA53BF6E4D77FB32B326C8A7612AFFFF",
						"then_0": "2C3723D543B96DBB45A57CAEAF5CDC21",
						"then_1": "C16CC11741D7929D9EB6109A5C00CB68"
					}
				},
				{
					"uid": "580973974A3671B6394933B613CA99EB",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 800,
					"pos_y": -240,
					"node_guid": "580973974A3671B6394933B613CA99EB",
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
						"execute": "F648DC6C496F7408A970CFA7710FCDC7",
						"then_0": "836AAC464452FADCF5831197455A11E0",
						"then_1": "6C365E4C4CEB76160DBB57A17454848F"
					}
				},
				{
					"uid": "8DCA28FD424EFC3753C5EC8572D0CCAF",
					"node_class": "K2Node_CallFunction",
					"pos_x": 464,
					"pos_y": -96,
					"node_guid": "8DCA28FD424EFC3753C5EC8572D0CCAF",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "PC Add IMC_Default",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=1.000000,G=0.750000,B=0.250000,A=1.000000)",
						"Duration": "2.000000",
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
						"execute": "0BDF29F848BD0EFCFEDCE0B769A9B2F3",
						"then": "7922F8E94CD0221CD6322C8B12CB747A",
						"self": "BFF1C273418767534023CD8BCB2B1A17",
						"WorldContextObject": "A69320144EE93B2090D61B932F3ABF7C",
						"InString": "2C0258D743167C0E3804A3816C6A9447",
						"bPrintToScreen": "A297B673437ED49FAE0D1EAF5EDEECA5",
						"bPrintToLog": "4CDE112C422D967E3D6FC79FFAF98775",
						"TextColor": "EBB46BA74E6E540A24A39BA01DA4155E",
						"Duration": "9792E29340E1588B6F5C4E9233732119",
						"Key": "A50FFE3642ABA8B4AC9509A8BAE4F8B4"
					}
				},
				{
					"uid": "3580379C4D3E1F9C8707EF944E14E3A8",
					"node_class": "K2Node_CallFunction",
					"pos_x": -752,
					"pos_y": -128,
					"node_guid": "3580379C4D3E1F9C8707EF944E14E3A8",
					"member_name": "",
					"function_ref": "/Script/EnhancedInput.EnhancedInputSubsystemInterface::AddMappingContext",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"MappingContext": "/Game/Input/IMC_Default.IMC_Default",
						"Priority": "0",
						"Options": "(bIgnoreAllPressedKeysUntilRelease=True,bForceImmediately=False,bNotifyUserSettings=False)"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/EnhancedInput.EnhancedInputSubsystemInterface"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "530F842645AE5A0357100585A7FE2883",
						"then": "EB7734CA4C0F4034F50E10819A0187F0",
						"self": "2DC882754912D3AF5FE1A2BDD2D1B426",
						"MappingContext": "D32881194172ADC7662BEFA5F74A3045",
						"Priority": "D3833D4A48AE0A7C6D4B6CAC7A9F053E",
						"Options": "5F63E0994C06EE0C08F3849C658D6922"
					}
				},
				{
					"uid": "C9A96A8947FFF0A8D8AF52B7EF23E36A",
					"node_class": "K2Node_GetSubsystem",
					"pos_x": 416,
					"pos_y": 288,
					"node_guid": "C9A96A8947FFF0A8D8AF52B7EF23E36A",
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
						"CustomClass": "/Script/EnhancedInput.EnhancedInputLocalPlayerSubsystem"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"ReturnValue": "DA936EEB4A754DCBE20DDB95E55136DD"
					}
				},
				{
					"uid": "5E2BC40B4C1F3FB69311F0928FE1389A",
					"node_class": "K2Node_CallFunction",
					"pos_x": 688,
					"pos_y": 288,
					"node_guid": "5E2BC40B4C1F3FB69311F0928FE1389A",
					"member_name": "",
					"function_ref": "IsLocalPlayerController",
					"target_type": "",
					"tunnel_type": "",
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
						"self": "A6BDC4F6400173BC81FC409C40C9BC8A",
						"ReturnValue": "10E8E5A247EC5AE1B388C88BF955B61F"
					}
				},
				{
					"uid": "6D27658948D0D9EC555327B0C7029627",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 1072,
					"pos_y": 272,
					"node_guid": "6D27658948D0D9EC555327B0C7029627",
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
						"execute": "E7D016FC4E0E6D3DDE317AB6C7717D69",
						"Condition": "6CC1CBA141E31468BF434A867115ACBB",
						"True": "63052B9B49423CD6E3910198974AE414",
						"False": "1704B4394C851A87C43CB39A57F53CAA"
					}
				},
				{
					"uid": "71C56A39C20450278337F9282B65AD66",
					"node_class": "K2Node_CreateWidget",
					"pos_x": 1504,
					"pos_y": 208,
					"node_guid": "71C56A39C20450278337F9282B65AD66",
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
						"execute": "5421905C488922F7252816AA3A467E0E",
						"then": "CA0E292748BF2C239967CF9DDDD47AEE",
						"Class": "CC8A4D4B4E3E97287EBEA99AC21D7CFD",
						"ReturnValue": "A42F503A4AFC6C4FAA7947903801CACE",
						"OwningPlayer": "CD466F714C1FFBCFA991A286AAC44E5D"
					}
				},
				{
					"uid": "E5BD01EA4A1623F54F78F0B18EAAC29F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1120,
					"pos_y": 768,
					"node_guid": "E5BD01EA4A1623F54F78F0B18EAAC29F",
					"member_name": "",
					"function_ref": "/Script/UMG.UserWidget::AddToPlayerScreen",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"ZOrder": "0"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/UMG.UserWidget"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "F648DC6C496F7408A970CFA7710FCDC7",
						"then": "836AAC464452FADCF5831197455A11E0",
						"self": "B5E9F3B94265534B58EF3C8E2FD3A3EE",
						"ZOrder": "B5ACCCE247E638A87199F1A0BD47F4A9",
						"ReturnValue": "066128AC44D2484934A982A93DFCF751"
					}
				},
				{
					"uid": "04145C354F82BBB2B0D35BAAA5F4C1CC",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": 800,
					"pos_y": 896,
					"node_guid": "04145C354F82BBB2B0D35BAAA5F4C1CC",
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
						"execute": "952CE246464F5392CF388BA11021FCB5",
						"then_0": "9D526B5842E2348304D3E584B455D628",
						"then_1": "AB9C445A431715F58187F0A1D64564E0"
					}
				},
				{
					"uid": "1659267F4FFFCCF016B44C91B0C332A0",
					"node_class": "K2Node_CallFunction",
					"pos_x": 400,
					"pos_y": 480,
					"node_guid": "1659267F4FFFCCF016B44C91B0C332A0",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetSystemLibrary::PrintString",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetSystemLibrary",
						"InString": "PC Add IMC_MouseLook",
						"bPrintToScreen": "true",
						"bPrintToLog": "true",
						"TextColor": "(R=0.500000,G=0.850000,B=1.000000,A=1.000000)",
						"Duration": "2.000000",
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
						"execute": "A10D9EB74A074A4681B2718FD5F11BA1",
						"then": "19CB5514448DC121BDC3BEBC3BADF025",
						"self": "CA6F50B24CCC4594C4DA2896962C96D9",
						"WorldContextObject": "2944CEB54849E0408C498E89EB529421",
						"InString": "E050EFB8453E22155030D5B523C8FF44",
						"bPrintToScreen": "481D46FD444E6B43CA48EBB014BA6661",
						"bPrintToLog": "4B016E464262289403B02E89FCDFACF5",
						"TextColor": "7579442748B7CBDA41D2BB9E2E716757",
						"Duration": "D1F7208D4927DC20287D78A94DD1E04F",
						"Key": "95B6FA164EB9404479643690EEC067E3"
					}
				},
				{
					"uid": "F9553CAC47E68F2D57D28293611BDBD2",
					"node_class": "K2Node_CallFunction",
					"pos_x": 688,
					"pos_y": 432,
					"node_guid": "F9553CAC47E68F2D57D28293611BDBD2",
					"member_name": "",
					"function_ref": "/Script/EnhancedInput.EnhancedInputSubsystemInterface::AddMappingContext",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"MappingContext": "/Game/Input/IMC_MouseLook.IMC_MouseLook",
						"Priority": "0",
						"Options": "(bIgnoreAllPressedKeysUntilRelease=True,bForceImmediately=False,bNotifyUserSettings=False)"
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/EnhancedInput.EnhancedInputSubsystemInterface"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "67CAAF4E44FE40B4B4FA6F841F868804",
						"then": "6BB050EE4E559CDD83AD62BC7966BFE2",
						"self": "71A825AF4BC3597B5BFA76B60A2E5781",
						"MappingContext": "470282DD41AF785246C21D9C6A6C533E",
						"Priority": "DA193C53470E9247011772901E6D4CDB",
						"Options": "F8734C3C44CD523656DC64A91D371D91"
					}
				},
				{
					"uid": "C4D9212E43634BA3920494816A37159F",
					"node_class": "K2Node_GetSubsystem",
					"pos_x": 144,
					"pos_y": 384,
					"node_guid": "C4D9212E43634BA3920494816A37159F",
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
						"CustomClass": "/Script/EnhancedInput.EnhancedInputLocalPlayerSubsystem"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"ReturnValue": "020B50DF4340C9D0A03DCCA7E720C9D8"
					}
				},
				{
					"uid": "51BA7224B72353B4B03F71887BDBE0F5",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1504,
					"pos_y": 432,
					"node_guid": "51BA7224B72353B4B03F71887BDBE0F5",
					"member_name": "Touch Controls Widget Class",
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
						"VariableGuid": "C6F6EEFD4AB2273543BD08839DB9AFFB",
						"VariableType": "class/UserWidget",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Touch Controls Widget Class": "EDF5AACE4C1126FFD709B089516C8B83",
						"self": "76D38E3648D38781005F73ADB7C34050"
					}
				},
				{
					"uid": "F5D9FCA6454E5AC2A44FA82A29512803",
					"node_class": "K2Node_Self",
					"pos_x": 1504,
					"pos_y": 656,
					"node_guid": "F5D9FCA6454E5AC2A44FA82A29512803",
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
						"self": "AAD6A87949850671AC389887B048C2CC"
					}
				},
				{
					"uid": "01EE15C0C22055D2915A6F32EACF147B",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1504,
					"pos_y": 880,
					"node_guid": "01EE15C0C22055D2915A6F32EACF147B",
					"member_name": "",
					"function_ref": "Should Use Touch Controls",
					"target_type": "",
					"tunnel_type": "",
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
						"self": "18DA4C5F44724232AF702BA420D8B2E6",
						"Use Mobile Controls": "DB822B5B4791EDD9AB9D0981F5EA87C9"
					}
				}
			],
			"connections": [
				{
					"src_node": "1CAE74EB44912A0C53269D951AD71D16",
					"src_pin": "then",
					"dst_node": "9CF363A8965D545B853F3FEEF7D722F9",
					"dst_pin": "execute"
				},
				{
					"src_node": "9CF363A8965D545B853F3FEEF7D722F9",
					"src_pin": "then_0",
					"dst_node": "413E158B4A21D167B11F80940898F7CF",
					"dst_pin": "execute"
				},
				{
					"src_node": "9CF363A8965D545B853F3FEEF7D722F9",
					"src_pin": "then_1",
					"dst_node": "5AF54F08481119AC28A66D98DA3B9152",
					"dst_pin": "execute"
				},
				{
					"src_node": "5AF54F08481119AC28A66D98DA3B9152",
					"src_pin": "then",
					"dst_node": "231F6FD5D45A5653850AB45AB5011713",
					"dst_pin": "execute"
				},
				{
					"src_node": "231F6FD5D45A5653850AB45AB5011713",
					"src_pin": "then_0",
					"dst_node": "580973974A3671B6394933B613CA99EB",
					"dst_pin": "execute"
				},
				{
					"src_node": "231F6FD5D45A5653850AB45AB5011713",
					"src_pin": "then_1",
					"dst_node": "6D27658948D0D9EC555327B0C7029627",
					"dst_pin": "execute"
				},
				{
					"src_node": "580973974A3671B6394933B613CA99EB",
					"src_pin": "then_0",
					"dst_node": "8DCA28FD424EFC3753C5EC8572D0CCAF",
					"dst_pin": "execute"
				},
				{
					"src_node": "580973974A3671B6394933B613CA99EB",
					"src_pin": "then_1",
					"dst_node": "3580379C4D3E1F9C8707EF944E14E3A8",
					"dst_pin": "execute"
				},
				{
					"src_node": "C9A96A8947FFF0A8D8AF52B7EF23E36A",
					"src_pin": "ReturnValue",
					"dst_node": "3580379C4D3E1F9C8707EF944E14E3A8",
					"dst_pin": "self"
				},
				{
					"src_node": "5E2BC40B4C1F3FB69311F0928FE1389A",
					"src_pin": "ReturnValue",
					"dst_node": "5AF54F08481119AC28A66D98DA3B9152",
					"dst_pin": "Condition"
				},
				{
					"src_node": "6D27658948D0D9EC555327B0C7029627",
					"src_pin": "then",
					"dst_node": "71C56A39C20450278337F9282B65AD66",
					"dst_pin": "execute"
				},
				{
					"src_node": "6D27658948D0D9EC555327B0C7029627",
					"src_pin": "else",
					"dst_node": "04145C354F82BBB2B0D35BAAA5F4C1CC",
					"dst_pin": "execute"
				},
				{
					"src_node": "71C56A39C20450278337F9282B65AD66",
					"src_pin": "then",
					"dst_node": "E5BD01EA4A1623F54F78F0B18EAAC29F",
					"dst_pin": "execute"
				},
				{
					"src_node": "71C56A39C20450278337F9282B65AD66",
					"src_pin": "ReturnValue",
					"dst_node": "E5BD01EA4A1623F54F78F0B18EAAC29F",
					"dst_pin": "self"
				},
				{
					"src_node": "04145C354F82BBB2B0D35BAAA5F4C1CC",
					"src_pin": "then_0",
					"dst_node": "1659267F4FFFCCF016B44C91B0C332A0",
					"dst_pin": "execute"
				},
				{
					"src_node": "04145C354F82BBB2B0D35BAAA5F4C1CC",
					"src_pin": "then_1",
					"dst_node": "F9553CAC47E68F2D57D28293611BDBD2",
					"dst_pin": "execute"
				},
				{
					"src_node": "C4D9212E43634BA3920494816A37159F",
					"src_pin": "ReturnValue",
					"dst_node": "F9553CAC47E68F2D57D28293611BDBD2",
					"dst_pin": "self"
				},
				{
					"src_node": "51BA7224B72353B4B03F71887BDBE0F5",
					"src_pin": "Touch Controls Widget Class",
					"dst_node": "71C56A39C20450278337F9282B65AD66",
					"dst_pin": "Class"
				},
				{
					"src_node": "F5D9FCA6454E5AC2A44FA82A29512803",
					"src_pin": "self",
					"dst_node": "71C56A39C20450278337F9282B65AD66",
					"dst_pin": "OwningPlayer"
				},
				{
					"src_node": "01EE15C0C22055D2915A6F32EACF147B",
					"src_pin": "Use Mobile Controls",
					"dst_node": "6D27658948D0D9EC555327B0C7029627",
					"dst_pin": "Condition"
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
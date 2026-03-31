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
					"uid": "580973974A3671B6394933B613CA99EB",
					"node_class": "K2Node_CallFunction",
					"pos_x": 800,
					"pos_y": -240,
					"node_guid": "580973974A3671B6394933B613CA99EB",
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
						"execute": "F648DC6C496F7408A970CFA7710FCDC7",
						"then": "836AAC464452FADCF5831197455A11E0",
						"self": "B5E9F3B94265534B58EF3C8E2FD3A3EE",
						"MappingContext": "892E49A24F5AF163C3F9BDA6C93EA47E",
						"Priority": "8E7C260F442330DC604D1E98424BC402",
						"Options": "A11BDC494D3D0796ED369089ACD8B128"
					}
				},
				{
					"uid": "8DCA28FD424EFC3753C5EC8572D0CCAF",
					"node_class": "K2Node_GetSubsystem",
					"pos_x": 464,
					"pos_y": -96,
					"node_guid": "8DCA28FD424EFC3753C5EC8572D0CCAF",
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
						"ReturnValue": "91A066FB4615D00F55677A948F2E1678"
					}
				},
				{
					"uid": "5AF54F08481119AC28A66D98DA3B9152",
					"node_class": "K2Node_ExecutionSequence",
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
					},
					"pin_ids":
					{
						"execute": "420944204DB5773A0DCE258C775DC6D2",
						"then_0": "710901C149AF79AF6A5B5EA85D24AC28",
						"then_1": "940F98D54A49814FFA817FB715BDDA45"
					}
				},
				{
					"uid": "3580379C4D3E1F9C8707EF944E14E3A8",
					"node_class": "K2Node_CallFunction",
					"pos_x": -752,
					"pos_y": -128,
					"node_guid": "3580379C4D3E1F9C8707EF944E14E3A8",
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
						"self": "2DC882754912D3AF5FE1A2BDD2D1B426",
						"ReturnValue": "93FE19C942D004D7C134A284E1FB2C61"
					}
				},
				{
					"uid": "413E158B4A21D167B11F80940898F7CF",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -448,
					"pos_y": -224,
					"node_guid": "413E158B4A21D167B11F80940898F7CF",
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
						"execute": "944FD1CE4BEBD35ECFA617A244E0D8A5",
						"Condition": "354EDBA1450523933785DC87782E4D62",
						"True": "7D3A57B44400A862D6EF4480A1DE0116",
						"False": "A883F6FC4486C132F2D1409F38C09DF8"
					}
				},
				{
					"uid": "5E2BC40B4C1F3FB69311F0928FE1389A",
					"node_class": "K2Node_CreateWidget",
					"pos_x": 688,
					"pos_y": 288,
					"node_guid": "5E2BC40B4C1F3FB69311F0928FE1389A",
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
						"execute": "C26498E1464FAB1B353694A0BD3DA494",
						"then": "4A975C994F8A7984EFB2E7883890CD2C",
						"Class": "6B6A55FC49D2DDEFA4E615BAFB8C8B6D",
						"ReturnValue": "10E8E5A247EC5AE1B388C88BF955B61F",
						"OwningPlayer": "8C5716ED400AA3A83DA61388C155BF32"
					}
				},
				{
					"uid": "6D27658948D0D9EC555327B0C7029627",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1072,
					"pos_y": 272,
					"node_guid": "6D27658948D0D9EC555327B0C7029627",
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
						"execute": "E7D016FC4E0E6D3DDE317AB6C7717D69",
						"then": "63052B9B49423CD6E3910198974AE414",
						"self": "2E0D78DE4842DBB66D5705AF42A5D654",
						"ZOrder": "07C3AC994D69A68895C714A42F5253BF",
						"ReturnValue": "4124DBE9477784AB3639FF9448265D9E"
					}
				},
				{
					"uid": "E5BD01EA4A1623F54F78F0B18EAAC29F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1120,
					"pos_y": 768,
					"node_guid": "E5BD01EA4A1623F54F78F0B18EAAC29F",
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
						"execute": "F648DC6C496F7408A970CFA7710FCDC7",
						"then": "836AAC464452FADCF5831197455A11E0",
						"self": "B5E9F3B94265534B58EF3C8E2FD3A3EE",
						"MappingContext": "892E49A24F5AF163C3F9BDA6C93EA47E",
						"Priority": "8E7C260F442330DC604D1E98424BC402",
						"Options": "A11BDC494D3D0796ED369089ACD8B128"
					}
				},
				{
					"uid": "04145C354F82BBB2B0D35BAAA5F4C1CC",
					"node_class": "K2Node_GetSubsystem",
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
						"CustomClass": "/Script/EnhancedInput.EnhancedInputLocalPlayerSubsystem"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"ReturnValue": "91A066FB4615D00F55677A948F2E1678"
					}
				},
				{
					"uid": "1659267F4FFFCCF016B44C91B0C332A0",
					"node_class": "K2Node_VariableGet",
					"pos_x": 400,
					"pos_y": 480,
					"node_guid": "1659267F4FFFCCF016B44C91B0C332A0",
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
						"Touch Controls Widget Class": "419BC949457290D0EE0DD5AABB506F9B",
						"self": "CA6F50B24CCC4594C4DA2896962C96D9"
					}
				},
				{
					"uid": "F9553CAC47E68F2D57D28293611BDBD2",
					"node_class": "K2Node_Self",
					"pos_x": 688,
					"pos_y": 432,
					"node_guid": "F9553CAC47E68F2D57D28293611BDBD2",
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
						"self": "71A825AF4BC3597B5BFA76B60A2E5781"
					}
				},
				{
					"uid": "C9A96A8947FFF0A8D8AF52B7EF23E36A",
					"node_class": "K2Node_IfThenElse",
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
					},
					"pin_aliases":
					{
						"True": "then",
						"False": "else"
					},
					"pin_ids":
					{
						"execute": "984BEE424BF2DF0B6322C8A32CF2C22C",
						"Condition": "2C74CF924DBC918F1657F48B7FED86ED",
						"True": "343363E74ABCD30CEE85EB8C4C3D5FC7",
						"False": "9BBF3BC7417A628DE4D0FB80A2893EBA"
					}
				},
				{
					"uid": "C4D9212E43634BA3920494816A37159F",
					"node_class": "K2Node_CallFunction",
					"pos_x": 144,
					"pos_y": 384,
					"node_guid": "C4D9212E43634BA3920494816A37159F",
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
						"self": "F7BA9D2B407EAD46B6F083B97EC39A67",
						"Use Mobile Controls": "28CEE7954AB00BF697F4E08A7395FDA7"
					}
				}
			],
			"connections": [
				{
					"src_node": "1CAE74EB44912A0C53269D951AD71D16",
					"src_pin": "then",
					"dst_node": "413E158B4A21D167B11F80940898F7CF",
					"dst_pin": "execute"
				},
				{
					"src_node": "8DCA28FD424EFC3753C5EC8572D0CCAF",
					"src_pin": "ReturnValue",
					"dst_node": "580973974A3671B6394933B613CA99EB",
					"dst_pin": "self"
				},
				{
					"src_node": "5AF54F08481119AC28A66D98DA3B9152",
					"src_pin": "then_0",
					"dst_node": "580973974A3671B6394933B613CA99EB",
					"dst_pin": "execute"
				},
				{
					"src_node": "5AF54F08481119AC28A66D98DA3B9152",
					"src_pin": "then_1",
					"dst_node": "C9A96A8947FFF0A8D8AF52B7EF23E36A",
					"dst_pin": "execute"
				},
				{
					"src_node": "3580379C4D3E1F9C8707EF944E14E3A8",
					"src_pin": "ReturnValue",
					"dst_node": "413E158B4A21D167B11F80940898F7CF",
					"dst_pin": "Condition"
				},
				{
					"src_node": "413E158B4A21D167B11F80940898F7CF",
					"src_pin": "then",
					"dst_node": "5AF54F08481119AC28A66D98DA3B9152",
					"dst_pin": "execute"
				},
				{
					"src_node": "5E2BC40B4C1F3FB69311F0928FE1389A",
					"src_pin": "then",
					"dst_node": "6D27658948D0D9EC555327B0C7029627",
					"dst_pin": "execute"
				},
				{
					"src_node": "5E2BC40B4C1F3FB69311F0928FE1389A",
					"src_pin": "ReturnValue",
					"dst_node": "6D27658948D0D9EC555327B0C7029627",
					"dst_pin": "self"
				},
				{
					"src_node": "04145C354F82BBB2B0D35BAAA5F4C1CC",
					"src_pin": "ReturnValue",
					"dst_node": "E5BD01EA4A1623F54F78F0B18EAAC29F",
					"dst_pin": "self"
				},
				{
					"src_node": "1659267F4FFFCCF016B44C91B0C332A0",
					"src_pin": "Touch Controls Widget Class",
					"dst_node": "5E2BC40B4C1F3FB69311F0928FE1389A",
					"dst_pin": "Class"
				},
				{
					"src_node": "F9553CAC47E68F2D57D28293611BDBD2",
					"src_pin": "self",
					"dst_node": "5E2BC40B4C1F3FB69311F0928FE1389A",
					"dst_pin": "OwningPlayer"
				},
				{
					"src_node": "C9A96A8947FFF0A8D8AF52B7EF23E36A",
					"src_pin": "then",
					"dst_node": "5E2BC40B4C1F3FB69311F0928FE1389A",
					"dst_pin": "execute"
				},
				{
					"src_node": "C9A96A8947FFF0A8D8AF52B7EF23E36A",
					"src_pin": "else",
					"dst_node": "E5BD01EA4A1623F54F78F0B18EAAC29F",
					"dst_pin": "execute"
				},
				{
					"src_node": "C4D9212E43634BA3920494816A37159F",
					"src_pin": "Use Mobile Controls",
					"dst_node": "C9A96A8947FFF0A8D8AF52B7EF23E36A",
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
# -*- coding: utf-8 -*-
"""
UE Blueprint Export
path:    /Game/ThirdPerson/Blueprints/BP_ThirdPersonPlayerController1.BP_ThirdPersonPlayerController1
Parent:  /Script/Engine.PlayerController
Type:    Normal
Schema:  1
"""
import json

# bp contains the full Blueprint structure in a single LLM-readable Python file.
bp = json.loads(r'''{
	"path": "/Game/ThirdPerson/Blueprints/BP_ThirdPersonPlayerController1.BP_ThirdPersonPlayerController1",
	"parent": "/Script/Engine.PlayerController",
	"bp_type": "Normal",
	"name": "BP_ThirdPersonPlayerController1",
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
					"uid": "A86E14354E1C19537C813D9A4DE9429F",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "A86E14354E1C19537C813D9A4DE9429F",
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
					"uid": "2D986C084CA65592AEFD968AD3564A2A",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "2D986C084CA65592AEFD968AD3564A2A",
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
					"uid": "BC63E38047E8C847A3EC988066FBE0E8",
					"node_class": "K2Node_FunctionResult",
					"pos_x": 1024,
					"pos_y": 0,
					"node_guid": "BC63E38047E8C847A3EC988066FBE0E8",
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
					"uid": "2DB064F244AC10E868DC439DB6ED341B",
					"node_class": "K2Node_FunctionResult",
					"pos_x": 1293,
					"pos_y": 342,
					"node_guid": "2DB064F244AC10E868DC439DB6ED341B",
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
					"uid": "31F4CAC14B9E6A22E916AA82A7C4D39E",
					"node_class": "K2Node_SwitchString",
					"pos_x": 640,
					"pos_y": 0,
					"node_guid": "31F4CAC14B9E6A22E916AA82A7C4D39E",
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
					"uid": "06463EF249C7AE50918FF1B6DF188782",
					"node_class": "K2Node_CallFunction",
					"pos_x": 368,
					"pos_y": 96,
					"node_guid": "06463EF249C7AE50918FF1B6DF188782",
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
					"uid": "E984F7A24BADD970386CC193948C8CEB",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1085,
					"pos_y": 438,
					"node_guid": "E984F7A24BADD970386CC193948C8CEB",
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
						"VariableGuid": "2B20AD34491CC2DD683B47BCB21E911A",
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
					"uid": "1C0A41FA42EEF667FC3344948C191C09",
					"node_class": "K2Node_Event",
					"pos_x": -1056,
					"pos_y": -224,
					"node_guid": "1C0A41FA42EEF667FC3344948C191C09",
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
					"uid": "B8E21FAF4A41DD88DAF8249C631792BA",
					"node_class": "K2Node_CallFunction",
					"pos_x": 800,
					"pos_y": -240,
					"node_guid": "B8E21FAF4A41DD88DAF8249C631792BA",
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
					"uid": "65BBB9F240061F8AFB5B9AB8108ABF47",
					"node_class": "K2Node_GetSubsystem",
					"pos_x": 464,
					"pos_y": -96,
					"node_guid": "65BBB9F240061F8AFB5B9AB8108ABF47",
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
					"uid": "552622164F3BFC3978F7B7B393A936B4",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": -48,
					"pos_y": -224,
					"node_guid": "552622164F3BFC3978F7B7B393A936B4",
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
					"uid": "DD0ED1734E7343C965E9B59E6EAA8BED",
					"node_class": "K2Node_CallFunction",
					"pos_x": -752,
					"pos_y": -128,
					"node_guid": "DD0ED1734E7343C965E9B59E6EAA8BED",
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
					"uid": "31570C324254DEA7A9A625BC3856C203",
					"node_class": "K2Node_IfThenElse",
					"pos_x": -448,
					"pos_y": -224,
					"node_guid": "31570C324254DEA7A9A625BC3856C203",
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
					"uid": "742BD91046EB9EFE71A183AC7EA54586",
					"node_class": "K2Node_CreateWidget",
					"pos_x": 688,
					"pos_y": 288,
					"node_guid": "742BD91046EB9EFE71A183AC7EA54586",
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
					"uid": "57FA775943C0F9DB529436979BB7E0BA",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1072,
					"pos_y": 272,
					"node_guid": "57FA775943C0F9DB529436979BB7E0BA",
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
					"uid": "237999B7416F5B793576B596F4D1FE1C",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1120,
					"pos_y": 768,
					"node_guid": "237999B7416F5B793576B596F4D1FE1C",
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
					"uid": "5A7228DE4399F0F31455148B858444E1",
					"node_class": "K2Node_GetSubsystem",
					"pos_x": 800,
					"pos_y": 896,
					"node_guid": "5A7228DE4399F0F31455148B858444E1",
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
					"uid": "697294E349164BBC19764AB627502987",
					"node_class": "K2Node_VariableGet",
					"pos_x": 400,
					"pos_y": 480,
					"node_guid": "697294E349164BBC19764AB627502987",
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
						"VariableGuid": "EAFE21CD4744A21C5CDA25B49C30CD05",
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
					"uid": "BEC30854421E134A0FB94C84675A0A47",
					"node_class": "K2Node_Self",
					"pos_x": 688,
					"pos_y": 432,
					"node_guid": "BEC30854421E134A0FB94C84675A0A47",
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
					"uid": "62F1B12142D7C7E0C27FA19D34637B8C",
					"node_class": "K2Node_IfThenElse",
					"pos_x": 416,
					"pos_y": 288,
					"node_guid": "62F1B12142D7C7E0C27FA19D34637B8C",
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
					"uid": "EC7985BB49A165FBA6187CADBAF9854C",
					"node_class": "K2Node_CallFunction",
					"pos_x": 144,
					"pos_y": 384,
					"node_guid": "EC7985BB49A165FBA6187CADBAF9854C",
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
					"src_node": "1C0A41FA42EEF667FC3344948C191C09",
					"src_pin": "then",
					"dst_node": "31570C324254DEA7A9A625BC3856C203",
					"dst_pin": "execute"
				},
				{
					"src_node": "65BBB9F240061F8AFB5B9AB8108ABF47",
					"src_pin": "ReturnValue",
					"dst_node": "B8E21FAF4A41DD88DAF8249C631792BA",
					"dst_pin": "self"
				},
				{
					"src_node": "552622164F3BFC3978F7B7B393A936B4",
					"src_pin": "then_0",
					"dst_node": "B8E21FAF4A41DD88DAF8249C631792BA",
					"dst_pin": "execute"
				},
				{
					"src_node": "552622164F3BFC3978F7B7B393A936B4",
					"src_pin": "then_1",
					"dst_node": "62F1B12142D7C7E0C27FA19D34637B8C",
					"dst_pin": "execute"
				},
				{
					"src_node": "DD0ED1734E7343C965E9B59E6EAA8BED",
					"src_pin": "ReturnValue",
					"dst_node": "31570C324254DEA7A9A625BC3856C203",
					"dst_pin": "Condition"
				},
				{
					"src_node": "31570C324254DEA7A9A625BC3856C203",
					"src_pin": "then",
					"dst_node": "552622164F3BFC3978F7B7B393A936B4",
					"dst_pin": "execute"
				},
				{
					"src_node": "742BD91046EB9EFE71A183AC7EA54586",
					"src_pin": "then",
					"dst_node": "57FA775943C0F9DB529436979BB7E0BA",
					"dst_pin": "execute"
				},
				{
					"src_node": "742BD91046EB9EFE71A183AC7EA54586",
					"src_pin": "ReturnValue",
					"dst_node": "57FA775943C0F9DB529436979BB7E0BA",
					"dst_pin": "self"
				},
				{
					"src_node": "5A7228DE4399F0F31455148B858444E1",
					"src_pin": "ReturnValue",
					"dst_node": "237999B7416F5B793576B596F4D1FE1C",
					"dst_pin": "self"
				},
				{
					"src_node": "697294E349164BBC19764AB627502987",
					"src_pin": "Touch Controls Widget Class",
					"dst_node": "742BD91046EB9EFE71A183AC7EA54586",
					"dst_pin": "Class"
				},
				{
					"src_node": "BEC30854421E134A0FB94C84675A0A47",
					"src_pin": "self",
					"dst_node": "742BD91046EB9EFE71A183AC7EA54586",
					"dst_pin": "OwningPlayer"
				},
				{
					"src_node": "62F1B12142D7C7E0C27FA19D34637B8C",
					"src_pin": "then",
					"dst_node": "742BD91046EB9EFE71A183AC7EA54586",
					"dst_pin": "execute"
				},
				{
					"src_node": "62F1B12142D7C7E0C27FA19D34637B8C",
					"src_pin": "else",
					"dst_node": "237999B7416F5B793576B596F4D1FE1C",
					"dst_pin": "execute"
				},
				{
					"src_node": "EC7985BB49A165FBA6187CADBAF9854C",
					"src_pin": "Use Mobile Controls",
					"dst_node": "62F1B12142D7C7E0C27FA19D34637B8C",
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
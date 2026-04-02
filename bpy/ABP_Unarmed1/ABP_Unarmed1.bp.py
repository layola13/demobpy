# -*- coding: utf-8 -*-
"""
UE Blueprint Export
path:    /Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed1.ABP_Unarmed1
Parent:  /Script/Engine.AnimInstance
Type:    AnimBlueprint
Schema:  1
"""
import json

# bp contains the full Blueprint structure in a single LLM-readable Python file.
bp = json.loads(r'''{
	"path": "/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed1.ABP_Unarmed1",
	"parent": "/Script/Engine.AnimInstance",
	"bp_type": "AnimBlueprint",
	"name": "ABP_Unarmed1",
	"interfaces": [],
	"variables": [
		{
			"name": "Character",
			"type": "object/Character",
			"container": "single",
			"default": "None",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "MovementComponent",
			"type": "object/CharacterMovementComponent",
			"container": "single",
			"default": "None",
			"category": "Default",
			"replicated": false,
			"rep_notify": "None",
			"instance_editable": true,
			"tooltip": ""
		},
		{
			"name": "Velocity",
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
			"name": "GroundSpeed",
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
			"name": "Direction",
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
			"name": "ShouldMove",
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
			"name": "IsFalling",
			"type": "bool",
			"container": "single",
			"default": "False",
			"category": "Default",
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
			"name": "AnimGraph",
			"graph_type": "function",
			"inputs": [],
			"outputs": [],
			"is_pure": false,
			"category": "",
			"nodes": [
				{
					"uid": "A3AA92034158BDA69491ACB3F8154B53",
					"node_class": "AnimGraphNode_Root",
					"pos_x": -64,
					"pos_y": 80,
					"node_guid": "A3AA92034158BDA69491ACB3F8154B53",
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
						"Result": "C559953046796EBAFBBBF5902ABDC419"
					}
				},
				{
					"uid": "B34709AC45A7EC84F3E24A9B30A4EF0D",
					"node_class": "AnimGraphNode_StateMachine",
					"pos_x": -768,
					"pos_y": 0,
					"node_guid": "B34709AC45A7EC84F3E24A9B30A4EF0D",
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
						"Pose": "E2ED1B6547EE4DF36E0A3AB4A58527EC"
					}
				},
				{
					"uid": "99C98A244EA175762E9FA3B9FBDCC057",
					"node_class": "AnimGraphNode_SaveCachedPose",
					"pos_x": -576,
					"pos_y": 16,
					"node_guid": "99C98A244EA175762E9FA3B9FBDCC057",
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
						"Pose": "A02D6EF242A9AE2F90CD659B966036DD"
					}
				},
				{
					"uid": "976124F04DCB4EC9626F2AA3C1929245",
					"node_class": "AnimGraphNode_StateMachine",
					"pos_x": -768,
					"pos_y": 128,
					"node_guid": "976124F04DCB4EC9626F2AA3C1929245",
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
						"Pose": "C7B937614712D4C3DF282985045F95C7"
					}
				},
				{
					"uid": "934E807440EC02AA03F98E8C6F982E82",
					"node_class": "AnimGraphNode_Slot",
					"pos_x": -576,
					"pos_y": 128,
					"node_guid": "934E807440EC02AA03F98E8C6F982E82",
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
						"Source": "AD439FD249D654EC075ECB98C217723E",
						"Pose": "00B06C1743840B34CE78A99F724D6412"
					}
				},
				{
					"uid": "1FDC56A5448EE6D80C4274BBF57B3AF9",
					"node_class": "K2Node_VariableGet",
					"pos_x": -320,
					"pos_y": 336,
					"node_guid": "1FDC56A5448EE6D80C4274BBF57B3AF9",
					"member_name": "IsFalling",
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
						"VariableGuid": "3E53A638416CF196553D01B98ECBBB9C",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"IsFalling": "DA10041C475C604EDF9E91BBAE4A5E87",
						"self": "4DCAE13C44E5B629910B9C9DEA4C3ACB"
					}
				},
				{
					"uid": "98DDE0C44134387DCC4A96A5F52BC53E",
					"node_class": "K2Node_CallFunction",
					"pos_x": -320,
					"pos_y": 288,
					"node_guid": "98DDE0C44134387DCC4A96A5F52BC53E",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Not_PreBool",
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
						"self": "E80F7E574DB9D463F864CCB82C01C5E9",
						"A": "F8D5290248BF249B52BC628EF9A35E48",
						"ReturnValue": "38E165AD4E76BE37FCF93C8B575B0B50"
					}
				},
				{
					"uid": "C14C5D7843BC44FA19CCDEB71432AF03",
					"node_class": "AnimGraphNode_ControlRig",
					"pos_x": -352,
					"pos_y": 144,
					"node_guid": "C14C5D7843BC44FA19CCDEB71432AF03",
					"member_name": "",
					"function_ref": "",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"Alpha": "1.000000",
						"bAlphaBoolEnabled": "True",
						"AlphaCurveName": "None"
					},
					"node_props":
					{
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Source": "E8F2817A492ABCDCC4C4DB84CF2115D5",
						"Alpha": "E09054B145A5AE47A35FE3988CA0063E",
						"bAlphaBoolEnabled": "E09D06B24622803F8341D4B2725CD7CC",
						"AlphaCurveName": "922764B1473179D5FA53DE8F91A0E27C",
						"Pose": "53C85CF746B0F5258155C99D0055A7EC",
						"ShouldDoIKTrace": "AB5CF1B4464DC4C34A8348B0915E60BD"
					}
				}
			],
			"connections": [
				{
					"src_node": "B34709AC45A7EC84F3E24A9B30A4EF0D",
					"src_pin": "Pose",
					"dst_node": "99C98A244EA175762E9FA3B9FBDCC057",
					"dst_pin": "Pose"
				},
				{
					"src_node": "976124F04DCB4EC9626F2AA3C1929245",
					"src_pin": "Pose",
					"dst_node": "934E807440EC02AA03F98E8C6F982E82",
					"dst_pin": "Source"
				},
				{
					"src_node": "934E807440EC02AA03F98E8C6F982E82",
					"src_pin": "Pose",
					"dst_node": "C14C5D7843BC44FA19CCDEB71432AF03",
					"dst_pin": "Source"
				},
				{
					"src_node": "1FDC56A5448EE6D80C4274BBF57B3AF9",
					"src_pin": "IsFalling",
					"dst_node": "98DDE0C44134387DCC4A96A5F52BC53E",
					"dst_pin": "A"
				},
				{
					"src_node": "98DDE0C44134387DCC4A96A5F52BC53E",
					"src_pin": "ReturnValue",
					"dst_node": "C14C5D7843BC44FA19CCDEB71432AF03",
					"dst_pin": "ShouldDoIKTrace"
				},
				{
					"src_node": "C14C5D7843BC44FA19CCDEB71432AF03",
					"src_pin": "Pose",
					"dst_node": "A3AA92034158BDA69491ACB3F8154B53",
					"dst_pin": "Result"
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
					"uid": "B85BD37242828CFBA4F1F7BCFABC614E",
					"node_class": "K2Node_Event",
					"pos_x": -1264,
					"pos_y": -112,
					"node_guid": "B85BD37242828CFBA4F1F7BCFABC614E",
					"member_name": "BlueprintUpdateAnimation",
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
						"OutputDelegate": "8734B47F432A858DA91EB491C963E965",
						"then": "D5737FF04E2FDC7F5FC4729E5C669A50",
						"DeltaTimeX": "27FD5B1741D16DF56F91B0B8C3DD3F4B"
					}
				},
				{
					"uid": "35FF052041A22F5FF5DC248FD2D8FE6A",
					"node_class": "K2Node_Event",
					"pos_x": -1264,
					"pos_y": -640,
					"node_guid": "35FF052041A22F5FF5DC248FD2D8FE6A",
					"member_name": "BlueprintInitializeAnimation",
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
						"OutputDelegate": "33C37B45444648FE4D17759F2BBA5E23",
						"then": "F9308A1A4343E9D9FFA297B52183E548"
					}
				},
				{
					"uid": "C2F206BC479F6F825F341FA1A8FEF67E",
					"node_class": "K2Node_VariableGet",
					"pos_x": -880,
					"pos_y": -112,
					"node_guid": "C2F206BC479F6F825F341FA1A8FEF67E",
					"member_name": "Character",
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
						"VariableGuid": "0BA3A51849AFA2F5E147D78F0CF10E37",
						"VariableType": "object/Character",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "5ADB796E426B4203252646A65B45B43F",
						"then": "3B89DA2E4F9435965E8040AD7E71BFA4",
						"else": "365539594429DF6215A1169F28E33A00",
						"Character": "EDBFC77749BC7AB10B7AA7A9D66121C7",
						"self": "15CCF2E74418077B96BCBEABD2AA0F5C"
					}
				},
				{
					"uid": "DCBFA23A47032A625AA55789E0A3BF71",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1216,
					"pos_y": -576,
					"node_guid": "DCBFA23A47032A625AA55789E0A3BF71",
					"member_name": "",
					"function_ref": "GetOwningActor",
					"target_type": "",
					"tunnel_type": "",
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
						"self": "F04981FD4FC044601B03E1847491FC76",
						"ReturnValue": "595384DF4D5C2A7E7ACFFE830B49552E"
					}
				},
				{
					"uid": "1929E71144F71E2A7191D88ECA63BABC",
					"node_class": "K2Node_DynamicCast",
					"pos_x": -912,
					"pos_y": -640,
					"node_guid": "1929E71144F71E2A7191D88ECA63BABC",
					"member_name": "",
					"function_ref": "",
					"target_type": "/Script/Engine.Character",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"TargetType": "/Script/Engine.Character"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "68701F914EFEE9A8C493F6AE98638800",
						"then": "A9C0AD2943CC715E2098DAA07AAF862B",
						"CastFailed": "46CC0D6C404A575555E31AB6A1362E2C",
						"Object": "736C438944FABF92C1A27093C42530B6",
						"AsCharacter": "329B44B645C8E9F6AF011A9E283C0567",
						"bSuccess": "9B9DBA104E55A721B3E1E9859B3B1E69"
					}
				},
				{
					"uid": "2A13401C4728185C1747CAA043FD74AA",
					"node_class": "K2Node_VariableGet",
					"pos_x": -448,
					"pos_y": -560,
					"node_guid": "2A13401C4728185C1747CAA043FD74AA",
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
						"VariableScope": "External",
						"VariableOwnerClass": "/Script/Engine.Character",
						"VariableType": "object/CharacterMovementComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"CharacterMovement": "D831D0B948F1645724D4C4AAAB29CF17",
						"self": "043B1D374576E1CFD8455685D213363A"
					}
				},
				{
					"uid": "06E84FE94D5496A02B01319B245CB0C0",
					"node_class": "K2Node_VariableSet",
					"pos_x": -656,
					"pos_y": -624,
					"node_guid": "06E84FE94D5496A02B01319B245CB0C0",
					"member_name": "Character",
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
						"VariableGuid": "0BA3A51849AFA2F5E147D78F0CF10E37",
						"VariableType": "object/Character",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "7FC05F02416F1044CFBB79AA5EA67833",
						"then": "584C3CE745CF19E62D91BE83CD3FEAC0",
						"Character": "8BC44B564DD1817EBEE6D5ABBA21BC21",
						"Output_Get": "9994689743E4F66337F681A904CF33E8",
						"self": "44BF19D54CE55D5F799A5DB356DD58A6"
					}
				},
				{
					"uid": "935DCB0F4D2C2AD9E99629BDB9EB834F",
					"node_class": "K2Node_VariableSet",
					"pos_x": -144,
					"pos_y": -624,
					"node_guid": "935DCB0F4D2C2AD9E99629BDB9EB834F",
					"member_name": "MovementComponent",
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
						"VariableGuid": "71CD7E704B4E4353CB367BA3EADBB55E",
						"VariableType": "object/CharacterMovementComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "EB18706640658C68A1E8F8A69EB8389E",
						"then": "9CCBF2AC40EC07386ABAE0BB922F450B",
						"MovementComponent": "2EF5B9D34779AB2F29EAF9983E43E039",
						"Output_Get": "ACFAEB364FF1C2CF3DC9AEAB25D48A38",
						"self": "E1CB1B84472D67042805758A0968F926"
					}
				},
				{
					"uid": "D41970404FF864CEB3A7EB8AC1A6C71A",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": -528,
					"pos_y": -112,
					"node_guid": "D41970404FF864CEB3A7EB8AC1A6C71A",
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
						"execute": "3A0F9AA2440526ECE5932C9E715DBD31",
						"then_0": "1DAEDA714C941C5ABDCD2BA3289BD324",
						"then_1": "224CF5614D22062B99ED6BA175E0AE16",
						"then_2": "216D201445B9BF23794D19972A694459"
					}
				},
				{
					"uid": "8B808FFD40BB54A86294999A25F70B17",
					"node_class": "K2Node_VariableSet",
					"pos_x": 144,
					"pos_y": -224,
					"node_guid": "8B808FFD40BB54A86294999A25F70B17",
					"member_name": "Velocity",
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
						"VariableGuid": "59DB1EB84D78EE32263B48A9A55744B6",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "6253DB474605BDEED8C086A1E5C725F7",
						"then": "9391258346DA941CBE15B1A7C86E9850",
						"Velocity": "BBCEFA564E8C89C70FFB6A9FF6D6DA60",
						"Output_Get": "74549AA34F47EDF73DE61BBEB2CC75C4",
						"self": "A52632024C380454224D66AAF0E41441"
					}
				},
				{
					"uid": "478E79AA4CD42305B790DEBF0EB6EDB2",
					"node_class": "K2Node_VariableGet",
					"pos_x": -240,
					"pos_y": -176,
					"node_guid": "478E79AA4CD42305B790DEBF0EB6EDB2",
					"member_name": "MovementComponent",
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
						"VariableGuid": "71CD7E704B4E4353CB367BA3EADBB55E",
						"VariableType": "object/CharacterMovementComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"MovementComponent": "EB10CC824A0C9D2CE75EC1BACD34704F",
						"self": "215F7E2349453229924271A9462DFA26"
					}
				},
				{
					"uid": "4944B59E4C8206EEAC7C71824A84A88C",
					"node_class": "K2Node_VariableGet",
					"pos_x": -48,
					"pos_y": -176,
					"node_guid": "4944B59E4C8206EEAC7C71824A84A88C",
					"member_name": "Velocity",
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
						"VariableOwnerClass": "/Script/Engine.MovementComponent",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Velocity": "9F70A95D4F844F94F8175690CD4BED5D",
						"self": "D3EEF2994AD62E4AFDAA7EB653C4E197"
					}
				},
				{
					"uid": "148DF99D46C10A8548331CA38670294A",
					"node_class": "K2Node_CallFunction",
					"pos_x": 320,
					"pos_y": -192,
					"node_guid": "148DF99D46C10A8548331CA38670294A",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::VSizeXY",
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
						"self": "6B2A4C084F08ECC9C662938CAC47F73E",
						"A": "224B90094F11C937A79184BF1B194FEC",
						"ReturnValue": "6AE64A34428D9EE12C95A391DA2C8195"
					}
				},
				{
					"uid": "E26BA328402075A71768AF91C1B6D022",
					"node_class": "K2Node_VariableSet",
					"pos_x": 528,
					"pos_y": -224,
					"node_guid": "E26BA328402075A71768AF91C1B6D022",
					"member_name": "GroundSpeed",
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
						"VariableGuid": "E0EA55F04075B6E5560F968FA8A50313",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "AF8300E84C31BEBCFF31D6B21C76B94A",
						"then": "A0D51F234D0DA645C86B5DB6E3ED9D09",
						"GroundSpeed": "8C87B7ED4F0EEE1A4BFDE8ADD3614374",
						"Output_Get": "6C63F2904D05E014790A9BA8A3EB4E50",
						"self": "1A2ABCCD4BEEE4FD0FA645A872EA78D3"
					}
				},
				{
					"uid": "EF87CCD04B1B8D35863EF4890E0753D4",
					"node_class": "K2Node_VariableSet",
					"pos_x": 768,
					"pos_y": 16,
					"node_guid": "EF87CCD04B1B8D35863EF4890E0753D4",
					"member_name": "ShouldMove",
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
						"VariableGuid": "93E2B19149C488655C4AC681EEDF0B26",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "439251B644A15CED83D64B93EB4246E1",
						"then": "7A0050AC4B10A39B9FA8619D08E70286",
						"ShouldMove": "E4326AE94B5102B68839DD96E6590B02",
						"Output_Get": "45DAEF1642BECDF8B8BBFABCC8D10B82",
						"self": "CE0BD8A444A590EDF79B6A9EAC69F2BF"
					}
				},
				{
					"uid": "2580E8C74AA3E5E8CB35229B42ACCA6C",
					"node_class": "K2Node_VariableGet",
					"pos_x": 240,
					"pos_y": 64,
					"node_guid": "2580E8C74AA3E5E8CB35229B42ACCA6C",
					"member_name": "GroundSpeed",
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
						"VariableGuid": "E0EA55F04075B6E5560F968FA8A50313",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"GroundSpeed": "FD4E22164284E524A8A9E3AD2A4F15EF",
						"self": "BF15656C4E979CC20764168BF0407CEC"
					}
				},
				{
					"uid": "9318273F4457EA27A80F23AA7859FF7B",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 384,
					"pos_y": 64,
					"node_guid": "9318273F4457EA27A80F23AA7859FF7B",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::Greater_DoubleDouble",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"B": "0.010000"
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
						"A": "8A6ABBC04348553BC5277C9D6EBEB621",
						"B": "61234366461966F4F4F4D2884E86B6D8",
						"ReturnValue": "4ACEC3354BE4ABFFB2CB33AC45EF1CB4",
						"ErrorTolerance": "9FC061B64C0F8E5A62EAC1887CA628E2"
					}
				},
				{
					"uid": "7AA8306D4CE166AFFB3C9789631E24A6",
					"node_class": "K2Node_CommutativeAssociativeBinaryOperator",
					"pos_x": 576,
					"pos_y": 112,
					"node_guid": "7AA8306D4CE166AFFB3C9789631E24A6",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::BooleanAND",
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
						"self": "8F527B36467B0364203D3D9EA5AEF832",
						"A": "1E506E0441776A4FFABA588DC46DC104",
						"B": "EF39620B406D84DF59BC128A19332E15",
						"ReturnValue": "71C8980042F2CE6B4714438E00DF1206"
					}
				},
				{
					"uid": "050F419849CF2CA20E2724849CD66D8D",
					"node_class": "K2Node_VariableGet",
					"pos_x": -256,
					"pos_y": 144,
					"node_guid": "050F419849CF2CA20E2724849CD66D8D",
					"member_name": "MovementComponent",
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
						"VariableGuid": "71CD7E704B4E4353CB367BA3EADBB55E",
						"VariableType": "object/CharacterMovementComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"MovementComponent": "EB10CC824A0C9D2CE75EC1BACD34704F",
						"self": "215F7E2349453229924271A9462DFA26"
					}
				},
				{
					"uid": "A0E6B0C64B2A9FF8B472688EFE6FE32C",
					"node_class": "K2Node_CallFunction",
					"pos_x": -64,
					"pos_y": 96,
					"node_guid": "A0E6B0C64B2A9FF8B472688EFE6FE32C",
					"member_name": "",
					"function_ref": "/Script/Engine.CharacterMovementComponent::GetCurrentAcceleration",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.CharacterMovementComponent"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"self": "9812B3154472354F0454349866747C1A",
						"ReturnValue": "0A7A425244C28A8CB0C6DE9F65A373E6"
					}
				},
				{
					"uid": "76D1BC364E49F1641B88518F6F618DBA",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 256,
					"pos_y": 144,
					"node_guid": "76D1BC364E49F1641B88518F6F618DBA",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::NotEqual_VectorVector",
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
						"A": "FC93122B481DE6BEACF710B2F2EE8516",
						"B": "169661EB44C4AF2CB27082B689009C3B",
						"ReturnValue": "1B5101EE48C3451C3DEE08A10A1858E1",
						"ErrorTolerance": "9E8AAF03425759A8CA6676B557DCDFC0"
					}
				},
				{
					"uid": "801E4AE74BAE3684FC7BDE9EE51AEB34",
					"node_class": "K2Node_VariableSet",
					"pos_x": 272,
					"pos_y": 368,
					"node_guid": "801E4AE74BAE3684FC7BDE9EE51AEB34",
					"member_name": "IsFalling",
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
						"VariableGuid": "3E53A638416CF196553D01B98ECBBB9C",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "57E849B640728498573BB482B4B8E6AF",
						"then": "8207273B4171C15A04285E9BBD81356A",
						"IsFalling": "B0F6924E4FDC96FB895FB089FD6E7AFE",
						"Output_Get": "433C688D417E9244C424F595E58C5C1A",
						"self": "03AE4B804EF0565EA3C5358A6E30581C"
					}
				},
				{
					"uid": "75A451E647FB74849EA01FAD16CBFC04",
					"node_class": "K2Node_VariableGet",
					"pos_x": -240,
					"pos_y": 464,
					"node_guid": "75A451E647FB74849EA01FAD16CBFC04",
					"member_name": "MovementComponent",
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
						"VariableGuid": "71CD7E704B4E4353CB367BA3EADBB55E",
						"VariableType": "object/CharacterMovementComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"MovementComponent": "EB10CC824A0C9D2CE75EC1BACD34704F",
						"self": "215F7E2349453229924271A9462DFA26"
					}
				},
				{
					"uid": "55C8CF624D1F2FF85C9A4F9291751D77",
					"node_class": "K2Node_CallFunction",
					"pos_x": -32,
					"pos_y": 416,
					"node_guid": "55C8CF624D1F2FF85C9A4F9291751D77",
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
						"self": "55451BAD4CEF0093267AB3A7E76C21AA",
						"ReturnValue": "0F01C2E647A10E9B189BFCB7FEC64DC3"
					}
				},
				{
					"uid": "D6429D2B4562531D84B428BE2DCF48B8",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2176,
					"pos_y": -224,
					"node_guid": "D6429D2B4562531D84B428BE2DCF48B8",
					"member_name": "Direction",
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
						"VariableGuid": "E67FFB484693C31EB2E722A1EEBAFF71",
						"VariableType": "real/double",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"execute": "CB9D835C419B4BD89629BB8A5FEA95E8",
						"then": "56733ED4421EE1D2C4B9D7BFD5B48C55",
						"Direction": "12A527A6436964C269369CA74DE264B4",
						"Output_Get": "8FB3D71F489493ACE81B0B813882B1DE",
						"self": "E15468A54CE4D113F998E8A74408AADC"
					}
				},
				{
					"uid": "323F3395460E1D7C188F1BA7A9D575DD",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1408,
					"pos_y": -176,
					"node_guid": "323F3395460E1D7C188F1BA7A9D575DD",
					"member_name": "",
					"function_ref": "CalculateDirection",
					"target_type": "",
					"tunnel_type": "",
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
						"self": "0D36126A4031718EF449A896E9F6B777",
						"Velocity": "17A9F42748FB45E66E6DBA8C3E8BB84D",
						"BaseRotation": "0ECDFBAE4ECFB1A0F63126977ADA6106",
						"ReturnValue": "56A2291742C98FF18C6DCFA9FD2CBA4C"
					}
				},
				{
					"uid": "73481BD24620F9FC729DC1AE5B01FB40",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1248,
					"pos_y": -128,
					"node_guid": "73481BD24620F9FC729DC1AE5B01FB40",
					"member_name": "Velocity",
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
						"VariableGuid": "59DB1EB84D78EE32263B48A9A55744B6",
						"VariableType": "struct/Vector",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Velocity": "CA8F58D34742C8B00C6305A71EB666C5",
						"self": "45A7C30240DD694E149A8B93DF4DA013"
					}
				},
				{
					"uid": "17B8FB8F48B306956039739BD2239679",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1040,
					"pos_y": -32,
					"node_guid": "17B8FB8F48B306956039739BD2239679",
					"member_name": "Character",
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
						"VariableGuid": "0BA3A51849AFA2F5E147D78F0CF10E37",
						"VariableType": "object/Character",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Character": "71AA3E90433E3DF71B40D0A18BDF3CBE",
						"self": "FDC521804D56F3074946B18FC6992ECD"
					}
				},
				{
					"uid": "1033C76A4826BAC3B387B7A87761BA5A",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1184,
					"pos_y": -80,
					"node_guid": "1033C76A4826BAC3B387B7A87761BA5A",
					"member_name": "",
					"function_ref": "/Script/Engine.Actor::K2_GetActorRotation",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
					},
					"node_props":
					{
						"FunctionOwnerClass": "/Script/Engine.Actor"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"self": "46093B8446F062C33614B0A872CA0B50",
						"ReturnValue": "2E22BCE54E4957266D6B418B4467F6C5"
					}
				},
				{
					"uid": "314AD42543797CE32407F3A1C5D507D5",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1680,
					"pos_y": -96,
					"node_guid": "314AD42543797CE32407F3A1C5D507D5",
					"member_name": "",
					"function_ref": "/Script/Engine.KismetMathLibrary::FClamp",
					"target_type": "",
					"tunnel_type": "",
					"custom_params": [],
					"defaults":
					{
						"self": "/Script/Engine.Default__KismetMathLibrary",
						"Min": "-45.000000",
						"Max": "45.000000"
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
						"self": "C17E754A4D183595F9B6BABDCB9E381B",
						"Value": "66B139554360778C3E1B2388A14A9719",
						"Min": "2E7369324969BA5D717492BCD988BD2D",
						"Max": "5430673642D386D179214C9BC91AD2F3",
						"ReturnValue": "F4B911974EAB97E4F40EE7AAA8F3C4D3"
					}
				},
				{
					"uid": "2BCF3D5B4C8AD2C24CBDE3A6037AD90B",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1409,
					"pos_y": 56,
					"node_guid": "2BCF3D5B4C8AD2C24CBDE3A6037AD90B",
					"member_name": "MovementComponent",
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
						"VariableGuid": "71CD7E704B4E4353CB367BA3EADBB55E",
						"VariableType": "object/CharacterMovementComponent",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"MovementComponent": "C06A440642E0E51FE039EE85B2192C6B",
						"self": "380F07404835F2FFFAB241A100A6F7A2"
					}
				},
				{
					"uid": "6FD0CC3C409A95D57E61F5860C8CEDFE",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1617,
					"pos_y": 56,
					"node_guid": "6FD0CC3C409A95D57E61F5860C8CEDFE",
					"member_name": "bOrientRotationToMovement",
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
						"VariableOwnerClass": "/Script/Engine.CharacterMovementComponent",
						"VariableType": "bool",
						"VariableContainer": "single",
						"VariableKind": "Member"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"bOrientRotationToMovement": "1DA2C3CF474B33279CA990B5963B0FAB",
						"self": "5ABACC0F4D8DA0827C67D1AD63008F07"
					}
				},
				{
					"uid": "489595784A86B882997B55BA0F4B3770",
					"node_class": "K2Node_Select",
					"pos_x": 1936,
					"pos_y": -160,
					"node_guid": "489595784A86B882997B55BA0F4B3770",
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
						"IndexType": "bool",
						"IndexContainer": "single"
					},
					"pin_aliases":
					{
					},
					"pin_ids":
					{
						"Option 0": "5D34AB6445A339034343A38551A53F15",
						"Option 1": "C806D6A54143421E6A71F5BF01A78C64",
						"Index": "45C9866B4B1B6A552326FDA7483451A7",
						"ReturnValue": "CB68030B4A4B32B5B08F529EBC6510F5"
					}
				}
			],
			"connections": [
				{
					"src_node": "B85BD37242828CFBA4F1F7BCFABC614E",
					"src_pin": "then",
					"dst_node": "C2F206BC479F6F825F341FA1A8FEF67E",
					"dst_pin": "execute"
				},
				{
					"src_node": "35FF052041A22F5FF5DC248FD2D8FE6A",
					"src_pin": "then",
					"dst_node": "1929E71144F71E2A7191D88ECA63BABC",
					"dst_pin": "execute"
				},
				{
					"src_node": "C2F206BC479F6F825F341FA1A8FEF67E",
					"src_pin": "then",
					"dst_node": "D41970404FF864CEB3A7EB8AC1A6C71A",
					"dst_pin": "execute"
				},
				{
					"src_node": "DCBFA23A47032A625AA55789E0A3BF71",
					"src_pin": "ReturnValue",
					"dst_node": "1929E71144F71E2A7191D88ECA63BABC",
					"dst_pin": "Object"
				},
				{
					"src_node": "1929E71144F71E2A7191D88ECA63BABC",
					"src_pin": "then",
					"dst_node": "06E84FE94D5496A02B01319B245CB0C0",
					"dst_pin": "execute"
				},
				{
					"src_node": "1929E71144F71E2A7191D88ECA63BABC",
					"src_pin": "AsCharacter",
					"dst_node": "06E84FE94D5496A02B01319B245CB0C0",
					"dst_pin": "Character"
				},
				{
					"src_node": "2A13401C4728185C1747CAA043FD74AA",
					"src_pin": "CharacterMovement",
					"dst_node": "935DCB0F4D2C2AD9E99629BDB9EB834F",
					"dst_pin": "MovementComponent"
				},
				{
					"src_node": "06E84FE94D5496A02B01319B245CB0C0",
					"src_pin": "then",
					"dst_node": "935DCB0F4D2C2AD9E99629BDB9EB834F",
					"dst_pin": "execute"
				},
				{
					"src_node": "06E84FE94D5496A02B01319B245CB0C0",
					"src_pin": "Output_Get",
					"dst_node": "2A13401C4728185C1747CAA043FD74AA",
					"dst_pin": "self"
				},
				{
					"src_node": "D41970404FF864CEB3A7EB8AC1A6C71A",
					"src_pin": "then_0",
					"dst_node": "8B808FFD40BB54A86294999A25F70B17",
					"dst_pin": "execute"
				},
				{
					"src_node": "D41970404FF864CEB3A7EB8AC1A6C71A",
					"src_pin": "then_1",
					"dst_node": "EF87CCD04B1B8D35863EF4890E0753D4",
					"dst_pin": "execute"
				},
				{
					"src_node": "D41970404FF864CEB3A7EB8AC1A6C71A",
					"src_pin": "then_2",
					"dst_node": "801E4AE74BAE3684FC7BDE9EE51AEB34",
					"dst_pin": "execute"
				},
				{
					"src_node": "8B808FFD40BB54A86294999A25F70B17",
					"src_pin": "then",
					"dst_node": "E26BA328402075A71768AF91C1B6D022",
					"dst_pin": "execute"
				},
				{
					"src_node": "8B808FFD40BB54A86294999A25F70B17",
					"src_pin": "Output_Get",
					"dst_node": "148DF99D46C10A8548331CA38670294A",
					"dst_pin": "A"
				},
				{
					"src_node": "478E79AA4CD42305B790DEBF0EB6EDB2",
					"src_pin": "MovementComponent",
					"dst_node": "4944B59E4C8206EEAC7C71824A84A88C",
					"dst_pin": "self"
				},
				{
					"src_node": "4944B59E4C8206EEAC7C71824A84A88C",
					"src_pin": "Velocity",
					"dst_node": "8B808FFD40BB54A86294999A25F70B17",
					"dst_pin": "Velocity"
				},
				{
					"src_node": "148DF99D46C10A8548331CA38670294A",
					"src_pin": "ReturnValue",
					"dst_node": "E26BA328402075A71768AF91C1B6D022",
					"dst_pin": "GroundSpeed"
				},
				{
					"src_node": "E26BA328402075A71768AF91C1B6D022",
					"src_pin": "then",
					"dst_node": "D6429D2B4562531D84B428BE2DCF48B8",
					"dst_pin": "execute"
				},
				{
					"src_node": "2580E8C74AA3E5E8CB35229B42ACCA6C",
					"src_pin": "GroundSpeed",
					"dst_node": "9318273F4457EA27A80F23AA7859FF7B",
					"dst_pin": "A"
				},
				{
					"src_node": "9318273F4457EA27A80F23AA7859FF7B",
					"src_pin": "ReturnValue",
					"dst_node": "7AA8306D4CE166AFFB3C9789631E24A6",
					"dst_pin": "A"
				},
				{
					"src_node": "7AA8306D4CE166AFFB3C9789631E24A6",
					"src_pin": "ReturnValue",
					"dst_node": "EF87CCD04B1B8D35863EF4890E0753D4",
					"dst_pin": "ShouldMove"
				},
				{
					"src_node": "050F419849CF2CA20E2724849CD66D8D",
					"src_pin": "MovementComponent",
					"dst_node": "A0E6B0C64B2A9FF8B472688EFE6FE32C",
					"dst_pin": "self"
				},
				{
					"src_node": "A0E6B0C64B2A9FF8B472688EFE6FE32C",
					"src_pin": "ReturnValue",
					"dst_node": "76D1BC364E49F1641B88518F6F618DBA",
					"dst_pin": "A"
				},
				{
					"src_node": "76D1BC364E49F1641B88518F6F618DBA",
					"src_pin": "ReturnValue",
					"dst_node": "7AA8306D4CE166AFFB3C9789631E24A6",
					"dst_pin": "B"
				},
				{
					"src_node": "75A451E647FB74849EA01FAD16CBFC04",
					"src_pin": "MovementComponent",
					"dst_node": "55C8CF624D1F2FF85C9A4F9291751D77",
					"dst_pin": "self"
				},
				{
					"src_node": "55C8CF624D1F2FF85C9A4F9291751D77",
					"src_pin": "ReturnValue",
					"dst_node": "801E4AE74BAE3684FC7BDE9EE51AEB34",
					"dst_pin": "IsFalling"
				},
				{
					"src_node": "323F3395460E1D7C188F1BA7A9D575DD",
					"src_pin": "ReturnValue",
					"dst_node": "314AD42543797CE32407F3A1C5D507D5",
					"dst_pin": "Value"
				},
				{
					"src_node": "323F3395460E1D7C188F1BA7A9D575DD",
					"src_pin": "ReturnValue",
					"dst_node": "489595784A86B882997B55BA0F4B3770",
					"dst_pin": "Option 0"
				},
				{
					"src_node": "73481BD24620F9FC729DC1AE5B01FB40",
					"src_pin": "Velocity",
					"dst_node": "323F3395460E1D7C188F1BA7A9D575DD",
					"dst_pin": "Velocity"
				},
				{
					"src_node": "17B8FB8F48B306956039739BD2239679",
					"src_pin": "Character",
					"dst_node": "1033C76A4826BAC3B387B7A87761BA5A",
					"dst_pin": "self"
				},
				{
					"src_node": "1033C76A4826BAC3B387B7A87761BA5A",
					"src_pin": "ReturnValue",
					"dst_node": "323F3395460E1D7C188F1BA7A9D575DD",
					"dst_pin": "BaseRotation"
				},
				{
					"src_node": "314AD42543797CE32407F3A1C5D507D5",
					"src_pin": "ReturnValue",
					"dst_node": "489595784A86B882997B55BA0F4B3770",
					"dst_pin": "Option 1"
				},
				{
					"src_node": "2BCF3D5B4C8AD2C24CBDE3A6037AD90B",
					"src_pin": "MovementComponent",
					"dst_node": "6FD0CC3C409A95D57E61F5860C8CEDFE",
					"dst_pin": "self"
				},
				{
					"src_node": "6FD0CC3C409A95D57E61F5860C8CEDFE",
					"src_pin": "bOrientRotationToMovement",
					"dst_node": "489595784A86B882997B55BA0F4B3770",
					"dst_pin": "Index"
				},
				{
					"src_node": "489595784A86B882997B55BA0F4B3770",
					"src_pin": "ReturnValue",
					"dst_node": "D6429D2B4562531D84B428BE2DCF48B8",
					"dst_pin": "Direction"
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
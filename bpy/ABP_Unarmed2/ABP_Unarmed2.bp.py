# -*- coding: utf-8 -*-
"""
UE Blueprint Export
path:    /Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed2.ABP_Unarmed2
Parent:  /Script/Engine.AnimInstance
Type:    AnimBlueprint
Schema:  1
"""
import json

# bp contains the full Blueprint structure in a single LLM-readable Python file.
bp = json.loads(r'''{
	"path": "/Game/Characters/Mannequins/Anims/Unarmed/ABP_Unarmed2.ABP_Unarmed2",
	"parent": "/Script/Engine.AnimInstance",
	"bp_type": "AnimBlueprint",
	"name": "ABP_Unarmed2",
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
					"uid": "D8BB47364ADAE9C869948CA1E1192FCE",
					"node_class": "AnimGraphNode_Root",
					"pos_x": -64,
					"pos_y": 80,
					"node_guid": "D8BB47364ADAE9C869948CA1E1192FCE",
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
					"uid": "E1B3554841662779776D739033C38C05",
					"node_class": "AnimGraphNode_StateMachine",
					"pos_x": -768,
					"pos_y": 0,
					"node_guid": "E1B3554841662779776D739033C38C05",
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
					"uid": "622DFF164FA32A40A90210ACE329867A",
					"node_class": "AnimGraphNode_SaveCachedPose",
					"pos_x": -576,
					"pos_y": 16,
					"node_guid": "622DFF164FA32A40A90210ACE329867A",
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
					"uid": "C6037E1C4D8E63666DF60C8612A3C90C",
					"node_class": "AnimGraphNode_StateMachine",
					"pos_x": -768,
					"pos_y": 128,
					"node_guid": "C6037E1C4D8E63666DF60C8612A3C90C",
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
					"uid": "B94A483C4F7DA25D7B05DBBC7C636158",
					"node_class": "AnimGraphNode_Slot",
					"pos_x": -576,
					"pos_y": 128,
					"node_guid": "B94A483C4F7DA25D7B05DBBC7C636158",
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
					"uid": "ADCE3C2A459FF85B5C75AA9D091EA10A",
					"node_class": "K2Node_VariableGet",
					"pos_x": -320,
					"pos_y": 336,
					"node_guid": "ADCE3C2A459FF85B5C75AA9D091EA10A",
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
						"VariableGuid": "6AD6AD584D50DEE933891FA092F5F6E2",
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
					"uid": "77D9CE2D4A28E5AC55884CB2A523FF81",
					"node_class": "K2Node_CallFunction",
					"pos_x": -320,
					"pos_y": 288,
					"node_guid": "77D9CE2D4A28E5AC55884CB2A523FF81",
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
					"uid": "C8ED2F0B435074909500F18EAE16BEBC",
					"node_class": "AnimGraphNode_ControlRig",
					"pos_x": -352,
					"pos_y": 144,
					"node_guid": "C8ED2F0B435074909500F18EAE16BEBC",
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
					"src_node": "E1B3554841662779776D739033C38C05",
					"src_pin": "Pose",
					"dst_node": "622DFF164FA32A40A90210ACE329867A",
					"dst_pin": "Pose"
				},
				{
					"src_node": "C6037E1C4D8E63666DF60C8612A3C90C",
					"src_pin": "Pose",
					"dst_node": "B94A483C4F7DA25D7B05DBBC7C636158",
					"dst_pin": "Source"
				},
				{
					"src_node": "B94A483C4F7DA25D7B05DBBC7C636158",
					"src_pin": "Pose",
					"dst_node": "C8ED2F0B435074909500F18EAE16BEBC",
					"dst_pin": "Source"
				},
				{
					"src_node": "ADCE3C2A459FF85B5C75AA9D091EA10A",
					"src_pin": "IsFalling",
					"dst_node": "77D9CE2D4A28E5AC55884CB2A523FF81",
					"dst_pin": "A"
				},
				{
					"src_node": "77D9CE2D4A28E5AC55884CB2A523FF81",
					"src_pin": "ReturnValue",
					"dst_node": "C8ED2F0B435074909500F18EAE16BEBC",
					"dst_pin": "ShouldDoIKTrace"
				},
				{
					"src_node": "C8ED2F0B435074909500F18EAE16BEBC",
					"src_pin": "Pose",
					"dst_node": "D8BB47364ADAE9C869948CA1E1192FCE",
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
					"uid": "3805ECE8449A2C3536E301B168860179",
					"node_class": "K2Node_Event",
					"pos_x": -1264,
					"pos_y": -112,
					"node_guid": "3805ECE8449A2C3536E301B168860179",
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
					"uid": "B18D82974E8AE76FA9AFC0B8110D1E86",
					"node_class": "K2Node_Event",
					"pos_x": -1264,
					"pos_y": -640,
					"node_guid": "B18D82974E8AE76FA9AFC0B8110D1E86",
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
					"uid": "C87B5AFA4F263D01193C8EB7F64611F1",
					"node_class": "K2Node_VariableGet",
					"pos_x": -880,
					"pos_y": -112,
					"node_guid": "C87B5AFA4F263D01193C8EB7F64611F1",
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
						"VariableGuid": "B12234C548B35C547323C78C52E202E9",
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
					"uid": "AFF135814C6A33A46197BE93A025F334",
					"node_class": "K2Node_CallFunction",
					"pos_x": -1216,
					"pos_y": -576,
					"node_guid": "AFF135814C6A33A46197BE93A025F334",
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
					"uid": "C017F29941193488B1915BA9CC39B155",
					"node_class": "K2Node_DynamicCast",
					"pos_x": -912,
					"pos_y": -640,
					"node_guid": "C017F29941193488B1915BA9CC39B155",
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
					"uid": "A1B123C04B879D2F6A21D8BE925343AC",
					"node_class": "K2Node_VariableGet",
					"pos_x": -448,
					"pos_y": -560,
					"node_guid": "A1B123C04B879D2F6A21D8BE925343AC",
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
					"uid": "97DBDC1846AE056D0409A2AD7DEE7296",
					"node_class": "K2Node_VariableSet",
					"pos_x": -656,
					"pos_y": -624,
					"node_guid": "97DBDC1846AE056D0409A2AD7DEE7296",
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
						"VariableGuid": "B12234C548B35C547323C78C52E202E9",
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
					"uid": "F5CCE1A14FD517B73243349FF6F31EA6",
					"node_class": "K2Node_VariableSet",
					"pos_x": -144,
					"pos_y": -624,
					"node_guid": "F5CCE1A14FD517B73243349FF6F31EA6",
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
						"VariableGuid": "E230B7ED4B57A24B3EFDECBC8B0BAC60",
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
					"uid": "DE2462944C4893CE89707094D52854BF",
					"node_class": "K2Node_ExecutionSequence",
					"pos_x": -528,
					"pos_y": -112,
					"node_guid": "DE2462944C4893CE89707094D52854BF",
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
					"uid": "749256B84A6B06C4924C64A0FCE01683",
					"node_class": "K2Node_VariableSet",
					"pos_x": 144,
					"pos_y": -224,
					"node_guid": "749256B84A6B06C4924C64A0FCE01683",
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
						"VariableGuid": "66353FA344966492E5D6DDB352805771",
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
					"uid": "901DE65F4F14A152C401AABD79B7FD45",
					"node_class": "K2Node_VariableGet",
					"pos_x": -240,
					"pos_y": -176,
					"node_guid": "901DE65F4F14A152C401AABD79B7FD45",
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
						"VariableGuid": "E230B7ED4B57A24B3EFDECBC8B0BAC60",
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
					"uid": "2AD62FA848A50A067CD27CB60303D587",
					"node_class": "K2Node_VariableGet",
					"pos_x": -48,
					"pos_y": -176,
					"node_guid": "2AD62FA848A50A067CD27CB60303D587",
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
					"uid": "3E361FF14ECFF5CD735253BE947E88F9",
					"node_class": "K2Node_CallFunction",
					"pos_x": 320,
					"pos_y": -192,
					"node_guid": "3E361FF14ECFF5CD735253BE947E88F9",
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
					"uid": "CEFC217B486403A502151AB07440D7F3",
					"node_class": "K2Node_VariableSet",
					"pos_x": 528,
					"pos_y": -224,
					"node_guid": "CEFC217B486403A502151AB07440D7F3",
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
						"VariableGuid": "EDE19D554A5E207430EAB99AAD0D85B2",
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
					"uid": "950B751E4052E23BE6696083995B98E0",
					"node_class": "K2Node_VariableSet",
					"pos_x": 768,
					"pos_y": 16,
					"node_guid": "950B751E4052E23BE6696083995B98E0",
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
						"VariableGuid": "448BF1E1441FFF4ED940D386FDE5CB26",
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
					"uid": "F4521F9C44EA33DDDB1788AA3631C7F1",
					"node_class": "K2Node_VariableGet",
					"pos_x": 240,
					"pos_y": 64,
					"node_guid": "F4521F9C44EA33DDDB1788AA3631C7F1",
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
						"VariableGuid": "EDE19D554A5E207430EAB99AAD0D85B2",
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
					"uid": "208ACBA84331D29455B3B489220CFF98",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 384,
					"pos_y": 64,
					"node_guid": "208ACBA84331D29455B3B489220CFF98",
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
						"ErrorTolerance": "AD0A45CC49C0A124916E8691D4C5E45E"
					}
				},
				{
					"uid": "6DDD0A3A4F66973FD3E0D69674089F7A",
					"node_class": "K2Node_CommutativeAssociativeBinaryOperator",
					"pos_x": 576,
					"pos_y": 112,
					"node_guid": "6DDD0A3A4F66973FD3E0D69674089F7A",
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
					"uid": "BC4AA1714D60408480DDCAA92C6AD5B2",
					"node_class": "K2Node_VariableGet",
					"pos_x": -256,
					"pos_y": 144,
					"node_guid": "BC4AA1714D60408480DDCAA92C6AD5B2",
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
						"VariableGuid": "E230B7ED4B57A24B3EFDECBC8B0BAC60",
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
					"uid": "7AB9294D486F6A469C9B3B9261AF1FC8",
					"node_class": "K2Node_CallFunction",
					"pos_x": -64,
					"pos_y": 96,
					"node_guid": "7AB9294D486F6A469C9B3B9261AF1FC8",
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
					"uid": "9CBD163B449A22459EE61B9FDDD3384E",
					"node_class": "K2Node_PromotableOperator",
					"pos_x": 256,
					"pos_y": 144,
					"node_guid": "9CBD163B449A22459EE61B9FDDD3384E",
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
					"uid": "E777C8514753D3F4E710F2988495D76A",
					"node_class": "K2Node_VariableSet",
					"pos_x": 272,
					"pos_y": 368,
					"node_guid": "E777C8514753D3F4E710F2988495D76A",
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
						"VariableGuid": "6AD6AD584D50DEE933891FA092F5F6E2",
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
					"uid": "6F60ADB447C1A7B60BFC0CAEECFA7167",
					"node_class": "K2Node_VariableGet",
					"pos_x": -240,
					"pos_y": 464,
					"node_guid": "6F60ADB447C1A7B60BFC0CAEECFA7167",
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
						"VariableGuid": "E230B7ED4B57A24B3EFDECBC8B0BAC60",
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
					"uid": "5EE5DD604A22E1AE6DC95DACF84D4932",
					"node_class": "K2Node_CallFunction",
					"pos_x": -32,
					"pos_y": 416,
					"node_guid": "5EE5DD604A22E1AE6DC95DACF84D4932",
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
					"uid": "31ECDB8F46539F4461EF1A9402C447ED",
					"node_class": "K2Node_VariableSet",
					"pos_x": 2176,
					"pos_y": -224,
					"node_guid": "31ECDB8F46539F4461EF1A9402C447ED",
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
						"VariableGuid": "65E8FAE54F9039E9529F86B5CC0B083D",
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
					"uid": "0DBB8BF7484CBC1EA4B4C39DAF9E4BB3",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1408,
					"pos_y": -176,
					"node_guid": "0DBB8BF7484CBC1EA4B4C39DAF9E4BB3",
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
					"uid": "05E743A3485ED052892E43BFF93F16B8",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1248,
					"pos_y": -128,
					"node_guid": "05E743A3485ED052892E43BFF93F16B8",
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
						"VariableGuid": "66353FA344966492E5D6DDB352805771",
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
					"uid": "05E1051446D7F28EFE80EAB43E566AF9",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1040,
					"pos_y": -32,
					"node_guid": "05E1051446D7F28EFE80EAB43E566AF9",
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
						"VariableGuid": "B12234C548B35C547323C78C52E202E9",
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
					"uid": "414B35274BFC0CE5D03851BAE331BE70",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1184,
					"pos_y": -80,
					"node_guid": "414B35274BFC0CE5D03851BAE331BE70",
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
					"uid": "7175113F4EAFF6904DB4059C9F65B9FE",
					"node_class": "K2Node_CallFunction",
					"pos_x": 1680,
					"pos_y": -96,
					"node_guid": "7175113F4EAFF6904DB4059C9F65B9FE",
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
					"uid": "F911939B4FE41FAA9AFA9FA3C643D4DC",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1409,
					"pos_y": 56,
					"node_guid": "F911939B4FE41FAA9AFA9FA3C643D4DC",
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
						"VariableGuid": "E230B7ED4B57A24B3EFDECBC8B0BAC60",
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
					"uid": "AE5BDEEF485626A71ECCE3A589512100",
					"node_class": "K2Node_VariableGet",
					"pos_x": 1617,
					"pos_y": 56,
					"node_guid": "AE5BDEEF485626A71ECCE3A589512100",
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
					"uid": "8E8846704AE46AEBCE5422B5F12E76BE",
					"node_class": "K2Node_Select",
					"pos_x": 1936,
					"pos_y": -160,
					"node_guid": "8E8846704AE46AEBCE5422B5F12E76BE",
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
					"src_node": "3805ECE8449A2C3536E301B168860179",
					"src_pin": "then",
					"dst_node": "C87B5AFA4F263D01193C8EB7F64611F1",
					"dst_pin": "execute"
				},
				{
					"src_node": "B18D82974E8AE76FA9AFC0B8110D1E86",
					"src_pin": "then",
					"dst_node": "C017F29941193488B1915BA9CC39B155",
					"dst_pin": "execute"
				},
				{
					"src_node": "C87B5AFA4F263D01193C8EB7F64611F1",
					"src_pin": "then",
					"dst_node": "DE2462944C4893CE89707094D52854BF",
					"dst_pin": "execute"
				},
				{
					"src_node": "AFF135814C6A33A46197BE93A025F334",
					"src_pin": "ReturnValue",
					"dst_node": "C017F29941193488B1915BA9CC39B155",
					"dst_pin": "Object"
				},
				{
					"src_node": "C017F29941193488B1915BA9CC39B155",
					"src_pin": "then",
					"dst_node": "97DBDC1846AE056D0409A2AD7DEE7296",
					"dst_pin": "execute"
				},
				{
					"src_node": "C017F29941193488B1915BA9CC39B155",
					"src_pin": "AsCharacter",
					"dst_node": "97DBDC1846AE056D0409A2AD7DEE7296",
					"dst_pin": "Character"
				},
				{
					"src_node": "A1B123C04B879D2F6A21D8BE925343AC",
					"src_pin": "CharacterMovement",
					"dst_node": "F5CCE1A14FD517B73243349FF6F31EA6",
					"dst_pin": "MovementComponent"
				},
				{
					"src_node": "97DBDC1846AE056D0409A2AD7DEE7296",
					"src_pin": "then",
					"dst_node": "F5CCE1A14FD517B73243349FF6F31EA6",
					"dst_pin": "execute"
				},
				{
					"src_node": "97DBDC1846AE056D0409A2AD7DEE7296",
					"src_pin": "Output_Get",
					"dst_node": "A1B123C04B879D2F6A21D8BE925343AC",
					"dst_pin": "self"
				},
				{
					"src_node": "DE2462944C4893CE89707094D52854BF",
					"src_pin": "then_0",
					"dst_node": "749256B84A6B06C4924C64A0FCE01683",
					"dst_pin": "execute"
				},
				{
					"src_node": "DE2462944C4893CE89707094D52854BF",
					"src_pin": "then_1",
					"dst_node": "950B751E4052E23BE6696083995B98E0",
					"dst_pin": "execute"
				},
				{
					"src_node": "DE2462944C4893CE89707094D52854BF",
					"src_pin": "then_2",
					"dst_node": "E777C8514753D3F4E710F2988495D76A",
					"dst_pin": "execute"
				},
				{
					"src_node": "749256B84A6B06C4924C64A0FCE01683",
					"src_pin": "then",
					"dst_node": "CEFC217B486403A502151AB07440D7F3",
					"dst_pin": "execute"
				},
				{
					"src_node": "749256B84A6B06C4924C64A0FCE01683",
					"src_pin": "Output_Get",
					"dst_node": "3E361FF14ECFF5CD735253BE947E88F9",
					"dst_pin": "A"
				},
				{
					"src_node": "901DE65F4F14A152C401AABD79B7FD45",
					"src_pin": "MovementComponent",
					"dst_node": "2AD62FA848A50A067CD27CB60303D587",
					"dst_pin": "self"
				},
				{
					"src_node": "2AD62FA848A50A067CD27CB60303D587",
					"src_pin": "Velocity",
					"dst_node": "749256B84A6B06C4924C64A0FCE01683",
					"dst_pin": "Velocity"
				},
				{
					"src_node": "3E361FF14ECFF5CD735253BE947E88F9",
					"src_pin": "ReturnValue",
					"dst_node": "CEFC217B486403A502151AB07440D7F3",
					"dst_pin": "GroundSpeed"
				},
				{
					"src_node": "CEFC217B486403A502151AB07440D7F3",
					"src_pin": "then",
					"dst_node": "31ECDB8F46539F4461EF1A9402C447ED",
					"dst_pin": "execute"
				},
				{
					"src_node": "F4521F9C44EA33DDDB1788AA3631C7F1",
					"src_pin": "GroundSpeed",
					"dst_node": "208ACBA84331D29455B3B489220CFF98",
					"dst_pin": "A"
				},
				{
					"src_node": "208ACBA84331D29455B3B489220CFF98",
					"src_pin": "ReturnValue",
					"dst_node": "6DDD0A3A4F66973FD3E0D69674089F7A",
					"dst_pin": "A"
				},
				{
					"src_node": "6DDD0A3A4F66973FD3E0D69674089F7A",
					"src_pin": "ReturnValue",
					"dst_node": "950B751E4052E23BE6696083995B98E0",
					"dst_pin": "ShouldMove"
				},
				{
					"src_node": "BC4AA1714D60408480DDCAA92C6AD5B2",
					"src_pin": "MovementComponent",
					"dst_node": "7AB9294D486F6A469C9B3B9261AF1FC8",
					"dst_pin": "self"
				},
				{
					"src_node": "7AB9294D486F6A469C9B3B9261AF1FC8",
					"src_pin": "ReturnValue",
					"dst_node": "9CBD163B449A22459EE61B9FDDD3384E",
					"dst_pin": "A"
				},
				{
					"src_node": "9CBD163B449A22459EE61B9FDDD3384E",
					"src_pin": "ReturnValue",
					"dst_node": "6DDD0A3A4F66973FD3E0D69674089F7A",
					"dst_pin": "B"
				},
				{
					"src_node": "6F60ADB447C1A7B60BFC0CAEECFA7167",
					"src_pin": "MovementComponent",
					"dst_node": "5EE5DD604A22E1AE6DC95DACF84D4932",
					"dst_pin": "self"
				},
				{
					"src_node": "5EE5DD604A22E1AE6DC95DACF84D4932",
					"src_pin": "ReturnValue",
					"dst_node": "E777C8514753D3F4E710F2988495D76A",
					"dst_pin": "IsFalling"
				},
				{
					"src_node": "0DBB8BF7484CBC1EA4B4C39DAF9E4BB3",
					"src_pin": "ReturnValue",
					"dst_node": "7175113F4EAFF6904DB4059C9F65B9FE",
					"dst_pin": "Value"
				},
				{
					"src_node": "0DBB8BF7484CBC1EA4B4C39DAF9E4BB3",
					"src_pin": "ReturnValue",
					"dst_node": "8E8846704AE46AEBCE5422B5F12E76BE",
					"dst_pin": "Option 0"
				},
				{
					"src_node": "05E743A3485ED052892E43BFF93F16B8",
					"src_pin": "Velocity",
					"dst_node": "0DBB8BF7484CBC1EA4B4C39DAF9E4BB3",
					"dst_pin": "Velocity"
				},
				{
					"src_node": "05E1051446D7F28EFE80EAB43E566AF9",
					"src_pin": "Character",
					"dst_node": "414B35274BFC0CE5D03851BAE331BE70",
					"dst_pin": "self"
				},
				{
					"src_node": "414B35274BFC0CE5D03851BAE331BE70",
					"src_pin": "ReturnValue",
					"dst_node": "0DBB8BF7484CBC1EA4B4C39DAF9E4BB3",
					"dst_pin": "BaseRotation"
				},
				{
					"src_node": "7175113F4EAFF6904DB4059C9F65B9FE",
					"src_pin": "ReturnValue",
					"dst_node": "8E8846704AE46AEBCE5422B5F12E76BE",
					"dst_pin": "Option 1"
				},
				{
					"src_node": "F911939B4FE41FAA9AFA9FA3C643D4DC",
					"src_pin": "MovementComponent",
					"dst_node": "AE5BDEEF485626A71ECCE3A589512100",
					"dst_pin": "self"
				},
				{
					"src_node": "AE5BDEEF485626A71ECCE3A589512100",
					"src_pin": "bOrientRotationToMovement",
					"dst_node": "8E8846704AE46AEBCE5422B5F12E76BE",
					"dst_pin": "Index"
				},
				{
					"src_node": "8E8846704AE46AEBCE5422B5F12E76BE",
					"src_pin": "ReturnValue",
					"dst_node": "31ECDB8F46539F4461EF1A9402C447ED",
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
# -*- coding: utf-8 -*-
"""
UE Blueprint Export
path:    /Game/__CodexTemp/BP_ReturnProbe.BP_ReturnProbe
Parent:  /Script/Engine.Actor
Type:    Normal
Schema:  1
"""
import json

# bp contains the full Blueprint structure in a single LLM-readable Python file.
bp = json.loads(r'''{
	"path": "/Game/__CodexTemp/BP_ReturnProbe.BP_ReturnProbe",
	"parent": "/Script/Engine.Actor",
	"bp_type": "Normal",
	"name": "BP_ReturnProbe",
	"interfaces": [],
	"variables": [],
	"dispatchers": [],
	"components": [
		{
			"name": "DefaultSceneRoot",
			"class_name": "SceneComponent",
			"parent": "",
			"properties":
			{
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
					"uid": "FB3DD2974EEB4166F986509C9ABE8FF3",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "FB3DD2974EEB4166F986509C9ABE8FF3",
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
						"then": "4239C4B4414132125243E1A72BD22092"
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
					"uid": "5167FF434664908C6CFC0D987E04C66D",
					"node_class": "K2Node_Event",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "5167FF434664908C6CFC0D987E04C66D",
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
						"OutputDelegate": "0C3028054E988D53B5680DBF4ACD11CF",
						"then": "BE2D25AA450BF6B899E33080E4BB2CCF"
					}
				},
				{
					"uid": "9806F4404FB10214ADE8C2B7A985F65F",
					"node_class": "K2Node_Event",
					"pos_x": 0,
					"pos_y": 208,
					"node_guid": "9806F4404FB10214ADE8C2B7A985F65F",
					"member_name": "ReceiveActorBeginOverlap",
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
						"OutputDelegate": "A79F1192446D8739C65434A59D38713B",
						"then": "09BCD4A840E675B144A32E9A20246D9A",
						"OtherActor": "9D7EB6084FCF480F3F9855A52F2C5A8E"
					}
				},
				{
					"uid": "EBB25DF34B12ADAB46E9A3A558622FCC",
					"node_class": "K2Node_Event",
					"pos_x": 0,
					"pos_y": 416,
					"node_guid": "EBB25DF34B12ADAB46E9A3A558622FCC",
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
						"OutputDelegate": "7E264F5445B966EC124D47AC725F65FE",
						"then": "8BD89ED745B4DDB1D9036F868DD2164E",
						"DeltaSeconds": "26E1F0E44B978FE8FC29099D0D3E73C1"
					}
				}
			],
			"connections": []
		}
	],
	"timelines": []
}''')

def get_blueprint_data():
    return json.loads(json.dumps(bp))

if __name__ == "__main__":
    print(json.dumps(bp, ensure_ascii=False, indent=2))
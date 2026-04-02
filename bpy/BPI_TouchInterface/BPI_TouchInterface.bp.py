# -*- coding: utf-8 -*-
"""
UE Blueprint Export
path:    /Game/Input/Touch/BPI_TouchInterface.BPI_TouchInterface
Parent:  /Script/CoreUObject.Interface
Type:    Normal
Schema:  1
"""
import json

# bp contains the full Blueprint structure in a single LLM-readable Python file.
bp = json.loads(r'''{
	"path": "/Game/Input/Touch/BPI_TouchInterface.BPI_TouchInterface",
	"parent": "/Script/CoreUObject.Interface",
	"bp_type": "Normal",
	"name": "BPI_TouchInterface",
	"interfaces": [],
	"variables": [],
	"dispatchers": [],
	"components": [],
	"graphs": [
		{
			"name": "Primary Thumbstick",
			"graph_type": "function",
			"inputs": [],
			"outputs": [],
			"is_pure": false,
			"category": "",
			"nodes": [
				{
					"uid": "2D720C2A4CEEB758ABAA7A8AF1E4D0A5",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "2D720C2A4CEEB758ABAA7A8AF1E4D0A5",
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
						"then": "1C6E3DA54E78D42F92A204A7EA0F2DC7",
						"Axis": "32FB425F4FAD4E8C875D4E93A1773309"
					}
				}
			],
			"connections": []
		},
		{
			"name": "Secondary Thumbstick",
			"graph_type": "function",
			"inputs": [],
			"outputs": [],
			"is_pure": false,
			"category": "",
			"nodes": [
				{
					"uid": "04F8636446D2F0542DA0DAB8B712C3AB",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "04F8636446D2F0542DA0DAB8B712C3AB",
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
						"then": "82F5BA234CD6959D9A896597596BCE44",
						"Axis": "C28E83C642D30A8CD55E9098B8EAC9AA"
					}
				}
			],
			"connections": []
		},
		{
			"name": "Touch Jump Start",
			"graph_type": "function",
			"inputs": [],
			"outputs": [],
			"is_pure": false,
			"category": "",
			"nodes": [
				{
					"uid": "B3812C134E22EC71AD5DBF815E82C2C6",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "B3812C134E22EC71AD5DBF815E82C2C6",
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
						"then": "8DF5E79E4F77FD0E6F4863BB9A4F969C"
					}
				}
			],
			"connections": []
		},
		{
			"name": "Touch Jump End",
			"graph_type": "function",
			"inputs": [],
			"outputs": [],
			"is_pure": false,
			"category": "",
			"nodes": [
				{
					"uid": "AA2447304A690210168AD4AFD76EB5D9",
					"node_class": "K2Node_FunctionEntry",
					"pos_x": 0,
					"pos_y": 0,
					"node_guid": "AA2447304A690210168AD4AFD76EB5D9",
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
						"then": "1A3A8B3F4182709A33270A84331029CC"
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
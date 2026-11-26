import uuid
import os
import json

class GenerateProject:
	def __init__(self, project_name, namespace = "test"):
		self.project_name = project_name
		self.namespace     = namespace 
		self.uuids               = [str( uuid.uuid4() ) for _ in range(5)]
		
	def create(self, path = ""):
		folder = os.path.join(path, self.project_name)
		os.makedirs(folder, exist_ok=True)
		
		assets_folder = os.path.join(folder, "assets")
		os.makedirs(assets_folder, exist_ok=True)
		
		info = {
			"schema": "dragonium99m/NiumScript",
			"project_name": self.project_name,
			"namespace": self.namespace,
			"pack_version": [1, 0, 0],
			"min_engine_version": [1, 21, 80],
			"module_version": [1, 19, 0],
			"description": "nothing yet :p",
			"__uuid": self.uuids
		}
		info_path = os.path.join(folder, "info.niumscript")
		
		with open(info_path, "w") as f:
			f.write("\n".join(f"{keys} {value}" for keys, value in info.items()))
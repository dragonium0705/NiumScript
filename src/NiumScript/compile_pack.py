import json
import os
import shutil

class CompilePack:
	def __init__(self, path = ""):
		self.path = path
		
	def compile(self):
		# setup the paths
		info_path = os.path.join(self.path, "info.niumscript")
		output_path = os.path.join(self.path, "__output")
		bp_path = os.path.join(output_path, "bp")
		rp_path = os.path.join(output_path, "rp")
		
		# open info.json
		with open(info_path, "r", encoding="utf-8") as f:
			info = json.load(f)
			
		# refresh output folder
		shutil.rmtree(output_path, ignore_errors=True)
		os.makedirs(output_path, exist_ok=True)
		os.makedirs(bp_path, exist_ok=True)
		os.makedirs(rp_path, exist_ok=True)
		
		manifest_bp = {
  "format_version": 2,
  "metadata": {
    "product_type": "addon"
  },
  "header": {
    "description": info["description"],
    "name": info["project_name"],
    "uuid": info["__uuid"][0],
    "min_engine_version": info["min_engine_version"],
    "version": info["pack_version"]
  },
  "modules": [
    {
      "type": "data",
      "uuid": info["__uuid"][1],
      "version": [
        1,
        0,
        0
      ],
      "description": info["description"],
    },
    {
      "type": "script",
      "language": "javascript",
      "entry": "scripts/main.js",
      "uuid": info["__uuid"][2],
      "version": [
        1,
        0,
        0
      ],
      "description": info["description"]
    }
  ],
  "dependencies": [
    {
      "module_name": "@minecraft/server",
      "version": info["module_version"]
    },
    {
      "uuid": info["__uuid"][3],
      "version": info["pack_version"]
    }
  ]
}
# == manifest rp ==

		manifest_rp = {
  "format_version": 2,
  "metadata": {
    "product_type": "addon"
  },
  "header": {
    "description": info["description"],
    "name": "test RP",
    "uuid": info["__uuid"][3],
     "min_engine_version": info["min_engine_version"],
    "version": info["pack_version"]
   },
  "modules": [
    {
      "type": "resources",
      "uuid": info["__uuid"][4],
      "version": [
        1,
        0,
        0
      ],
      "description": info["description"]
    }
  ],
  "dependencies": [
    {
      "uuid": info["__uuid"][0],
      "version": [
        1,
        0,
        0
      ]
    }
  ]
}
		
		
		with open(os.path.join(bp_path, "manifest.json"), "w", encoding="utf-8") as f:
			json.dump(manifest_bp, f, indent=4)
			
		with open(os.path.join(rp_path, "manifest.json"), "w", encoding="utf-8") as f:
			json.dump(manifest_rp, f, indent=4)
			
		return info
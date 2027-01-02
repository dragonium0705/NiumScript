import os
import json

from .generate import GenerateProject
from .lexer import Lexer
from .compile_pack import CompilePack

def create_project(project_name="test", path="", namespace = "unknown"):
	project = GenerateProject(project_name, namespace)
	project.create(path)
	print(f"Project: {project_name} is successfully created")


def compile(path):
	details = __pack_check(path)
	if details == 0:
		return

	CompilePack(path).compile()

	current_path = [path]
	all_items = __folder_explore(current_path)

	all_lexer_output = []
	for item in all_items:
		lexer_file = Lexer(item)
		lexer_output = lexer_file.parse()
		if lexer_file.has_error():
			lexer_file.print_error()
			continue

		all_lexer_output.extend( lexer_output )

	for i in range(len(all_lexer_output)):
		print(f"{i}: {all_lexer_output[i]}")


# ========================

def __folder_explore(current_path):
	all_items = []

	for item in os.listdir( os.path.join( *current_path ) ):
		current_path.append( item )
		if os.path.isfile( os.path.join( *current_path ) ):
			if item.endswith(".nms"):
				all_items.append( os.path.join( *current_path ) )

		elif os.path.isdir( os.path.join( *current_path ) ):
			if item.startswith( "__" ):
				current_path.pop()
				continue

			else:
				all_items.extend( __folder_explore( current_path ) )

		current_path.pop()

	return all_items

# ===============

def __pack_check(path):
	if not os.path.isdir(path): # check if folder exist
		print(f"[ Error ] folder doesn't exist")
		return 0

	file_info = os.path.join(path, "info.niumscript")
	if not os.path.isfile(file_info): # check if file identity exist
		print(f"[ Error ] info file not found")
		return 0

	try:
		with open(file_info, "r", encoding="utf-8") as f:
			project_info = json.load(f)
	except (json.JSONDecodeError, OSError) as e:
		print(f"[ Error ] info file unreadable: {e}")

	if "schema" not in project_info: # check if schema exist
		print(f"[ Error ] schema not found")
		return 0

	if project_info["schema"] != "dragonium99m/NiumScript":
		print(f"[ Error ] Invalid project type")
		return 0

	return project_info
import os

from .generate import GenerateProject
from .lexer import Lexer

def create_project(project_name="test", path="", namespace = "unknown"):
	project = GenerateProject(project_name, namespace)
	project.create(path)
	print(f"Project: {project_name} is successfully created")


def compile(path):
	if not os.path.isdir(path):
		print(f"[ Error ] folder doesn't exist")
		
	if not os.path.isfile():
		pass
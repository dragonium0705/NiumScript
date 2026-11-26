from .generate import GenerateProject

def create_project(project_name="test", path="", namespace = "unknown"):
	project = GenerateProject(project_name, namespace)
	project.create(path)
	print(f"Project: {project_name} is successfully created")


class NiumScript:
	pass
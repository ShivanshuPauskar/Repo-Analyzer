import git
import os

def get_tree(path):

    tree = []

    for root, dirs, files in os.walk(path):

        dirs[:] = [
            d for d in dirs
            if d not in [".git", "node_modules"]
        ]

        for file in files:

            relative_path = os.path.relpath(
               os.path.join(root, file),
               path
            )

            tree.append(relative_path)

    return tree

def build_tree(files):

    tree = {}

    for file_path in files:

        parts = file_path.replace("\\", "/").split("/")

        current = tree

        for part in parts[:-1]:

            current = current.setdefault(part, {})

        current[parts[-1]] = None

    return tree

def detect_tech_stack(files):

    tech = set()

    for file in files:

        file = file.lower()

        if file.endswith(".py"):
            tech.add("Python")

        if file.endswith(".java"):
            tech.add("Java")

        if file.endswith(".cpp"):
            tech.add("C++")

        if file.endswith(".js"):
            tech.add("JavaScript")

        if file.endswith(".jsx"):
            tech.add("React")

        if file.endswith(".ts"):
            tech.add("TypeScript")

        if file.endswith(".tsx"):
            tech.add("React + TypeScript")

        if "requirements.txt" in file:
            tech.add("Python")

        if "package.json" in file:
            tech.add("Node.js")

    return list(tech)

def get_important_files(files):

    important_patterns = [

        "readme.md",
        "requirements.txt",
        "package.json",
        "dockerfile",
        "main.py",
        "app.py",
        "manage.py",
        "pom.xml",
        "build.gradle",
        "index.js",
        "index.ts",
        "server.js"
    ]

    important_files = []

    for file in files:

        file_lower = file.lower()

        for pattern in important_patterns:

            if pattern in file_lower:
                important_files.append(file)
                break

    return important_files

def clone_repo(repo_url):

    repo_name = repo_url.split("/")[-1]

    clone_path = f"repos/{repo_name}"

    if not os.path.exists(clone_path):
        git.Repo.clone_from(repo_url, clone_path)

    files = get_tree(clone_path)

    return {
    "repo_name": repo_name,
    "files": files,
    "tree": build_tree(files),
    "tech_stack": detect_tech_stack(files),
    "important_files": get_important_files(files)
}



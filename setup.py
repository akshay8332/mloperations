from setuptools import setup, find_packages

def get_requirements(file_path):
    with open(file_path) as f:
        requirements = f.readlines()
    requirements = [req.strip() for req in requirements if req.strip() and not req.startswith('#')]
    return requirements

setup(
    name = "mymlproject",
    version="0.1.0",
    author="Akshay",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt"),
)
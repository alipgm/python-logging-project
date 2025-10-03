import os

directories = [
    "src/assignments/multi_module",
    "src/utils", 
    "configs",
    "tests",
    "examples",
    "logs"
]

for directory in directories:
    os.makedirs(directory, exist_ok=True)
    print(f"Created directory: {directory}")

files_structure = {
    "requirements.txt": "",
    "setup.py": "",
    "run_examples.py": "", 
    "README.md": "",
    "src/__init__.py": "",
    "src/assignments/__init__.py": "",
    "src/assignments/basic_logging.py": "",
    "src/assignments/handlers.py": "",
    "src/assignments/formatting.py": "",
    "src/assignments/rotating_files.py": "",
    "src/assignments/exceptions.py": "",
    "src/assignments/contextual.py": "",  
    "src/assignments/dict_config.py": "",
    "src/assignments/multi_module/__init__.py": "",
    "src/assignments/multi_module/main.py": "",
    "src/assignments/multi_module/module_a.py": "",
    "src/assignments/multi_module/module_b.py": "",
    "src/assignments/performance.py": "",
    "src/assignments/advanced_config.py": "",
    "src/utils/__init__.py": "",
    "src/utils/config_loader.py": "",
    "configs/logging.conf": "",
    "tests/__init__.py": "",
    "tests/test_basic_logging.py": "",
    "tests/test_handlers.py": "",
    "tests/test_performance.py": "",
    "examples/basic_usage.py": "",
    "examples/web_app_example.py": "",
    "examples/cli_app_example.py": "",
    "logs/.gitkeep": ""
}

#create files 
for file_path, content in files_structure.items():
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Created file: {file_path}")
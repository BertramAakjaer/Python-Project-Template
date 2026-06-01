# project_name
Descript project


### Install UV & Usage
1. Installation of [UV](https://docs.astral.sh/uv/)
```bash
# Install UV on windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Install on MAC
curl -LsSf https://astral.sh/uv/install.sh | sh
# or
wget -qO- https://astral.sh/uv/install.sh | sh
```
If nothing works visit: https://docs.astral.sh/uv/getting-started/installation/


2. Usage Examples of UV
- `uv run` Run a command in the project environment. (like python main.py)

- `uv sync` Sync the project's dependencies with the environment.
  
- `uv add` Add a dependency to the project.

- `uv self update` Update uv to the latest version.
  
- `uv remove` Remove a dependency from the project.
    
- `uv init` Create a new Python project.


## Installation & Setup
1. Clone the repository
```bash
# Clone this repository with git
git clone project_link

# Open the directory in terminal
cd project_name/
```

1. Create Virtual Environment & Install requirements
```bash
# For Users
uv sync --no-dev --link-mode=copy

# For Devs
uv sync --link-mode=copy
```

2. Run the program
```bash
uv run project_name
```


# Tools for the project

**add new requirements in pyproject**
```bash
uv add <package_name>
```
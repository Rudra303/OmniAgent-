"""
OmniAgent - Continuous optimization for AI agents

A multi-agent system for continuous optimization and evolution of AI agents through intelligent observability.
"""
import sys
import importlib.util
from pathlib import Path

__version__ = "0.1.0"
__author__ = "Rudra Pratap Singh"
__license__ = "MIT"


def _load_main_module():
    """Load the main omniagent.py module from project root."""
    # First check if omniagent.py is in sys.path (when running from project directory)
    # This happens when cli.py adds the project root to sys.path
    for path in sys.path:
        omniagent_py_path = Path(path) / "omniagent.py"
        if omniagent_py_path.exists():
            # Load the module dynamically to avoid circular import
            spec = importlib.util.spec_from_file_location("_omniagent_main", omniagent_py_path)
            if spec is not None and spec.loader is not None:
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                return module

    # Fallback: try to find it relative to this file (for development mode)
    project_root = Path(__file__).parent.parent.parent
    omniagent_py_path = project_root / "omniagent.py"

    if omniagent_py_path.exists():
        spec = importlib.util.spec_from_file_location("_omniagent_main", omniagent_py_path)
        if spec is not None and spec.loader is not None:
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module

    raise ImportError(
        "Could not find omniagent.py. Make sure you're running from the project directory "
        "or that the project root is in your Python path."
    )


def main():
    """Lazy load the main module and execute."""
    _omniagent_module = _load_main_module()
    return _omniagent_module.main()

__all__ = ["__version__", "__author__", "__license__", "main"]

import os
import shutil
import subprocess
from pathlib import Path
import pytest

@pytest.fixture
def sandbox_project(tmp_path):
    """Sets up a mock sandbox project directory for testing the Spec Kit bundle."""
    project_root = tmp_path / "target-project"
    project_root.mkdir()
    
    # Initialize Git repository (required by specify CLI)
    subprocess.run(["git", "init"], cwd=project_root, capture_output=True, check=True)
    subprocess.run(["git", "config", "user.name", "Test User"], cwd=project_root, capture_output=True, check=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=project_root, capture_output=True, check=True)
    
    # Create initial commit to establish HEAD
    (project_root / "README.md").write_text("# Sandbox Project\n")
    subprocess.run(["git", "add", "README.md"], cwd=project_root, capture_output=True, check=True)
    subprocess.run(["git", "commit", "-m", "Initial commit"], cwd=project_root, capture_output=True, check=True)
    
    yield project_root

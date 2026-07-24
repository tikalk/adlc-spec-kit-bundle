import os
import json
import subprocess
import shutil
from pathlib import Path
import pytest

def test_bundle_installation_e2e(sandbox_project):
    """E2E Test: Verify that the adlc-spec-kit bundle can be installed cleanly."""
    bundle_repo_root = Path(__file__).parent.parent.resolve()
    catalog_path = bundle_repo_root / "catalog.json"
    
    # 1. Run specify init on the project
    specify_bin = shutil.which("specify")
    if not specify_bin:
        # Fallback to current virtualenv if available
        specify_bin = os.path.expanduser("~/dev/agentic-sdlc/agentic-sdlc-spec-kit/.venv/bin/specify")
        if not os.path.exists(specify_bin):
            pytest.skip("specify CLI is not installed or available on PATH")
            
    # Init project with opencode integration (skipping preinstalled fork bundles for testing)
    result = subprocess.run(
        [specify_bin, "init", ".", "--force", "--integration", "opencode"],
        cwd=sandbox_project,
        env={**os.environ, "SPECKIT_SKIP_BUNDLED": "1"},
        capture_output=True,
        text=True,
        check=True
    )
    assert result.returncode == 0
    assert (sandbox_project / ".specify").exists()

    # 2. Add local bundle catalog
    result = subprocess.run(
        [specify_bin, "bundle", "catalog", "add", str(catalog_path)],
        cwd=sandbox_project,
        capture_output=True,
        text=True,
        check=True
    )
    assert result.returncode == 0

    # 3. Install the adlc-spec-kit bundle using the local bundle.yml
    result = subprocess.run(
        [specify_bin, "bundle", "install", str(bundle_repo_root / "bundle.yml")],
        cwd=sandbox_project,
        capture_output=True,
        text=True,
        check=True
    )
    assert result.returncode == 0
    
    # 4. Verify extensions are copied
    assert (sandbox_project / ".specify" / "extensions" / "git").exists()
    assert (sandbox_project / ".specify" / "extensions" / "tdd").exists()
    assert (sandbox_project / ".specify" / "extensions" / "bug").exists()
    assert (sandbox_project / ".specify" / "extensions" / "agent-context").exists()
    
    # 5. Verify presets are copied
    assert (sandbox_project / ".specify" / "presets" / "agentic-sdlc").exists()
    assert (sandbox_project / ".specify" / "presets" / "agentic-change").exists()
    assert (sandbox_project / ".specify" / "presets" / "agentic-quick").exists()
    
    # 6. Verify that levelup is NOT present as an extension (deleted)
    assert not (sandbox_project / ".specify" / "extensions" / "levelup").exists()

    # 7. Verify that trace.md command in the bundle repo has the correct updated script path
    local_trace_file = bundle_repo_root / "presets" / "agentic-sdlc" / "commands" / "adlc.spec.trace.md"
    assert local_trace_file.exists()
    local_trace_content = local_trace_file.read_text(encoding="utf-8")
    assert ".specify/presets/agentic-sdlc/scripts/bash/generate-trace.sh" in local_trace_content
    assert ".specify/extensions/levelup" not in local_trace_content

import os
import shutil
import subprocess
from pathlib import Path
import pytest

BUNDLE_ROOT = Path(__file__).parent.parent.resolve()


def _run(args, cwd, env=None):
    """Run a subprocess, surfacing stdout/stderr on failure for clear diagnostics."""
    result = subprocess.run(
        args,
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise AssertionError(
            f"Command failed ({result.returncode}): {' '.join(str(a) for a in args)}\n"
            f"--- stdout ---\n{result.stdout}\n"
            f"--- stderr ---\n{result.stderr}"
        )
    return result


def _specify_bin():
    specify_bin = shutil.which("specify")
    if specify_bin:
        return specify_bin
    fallback = os.path.expanduser(
        "~/dev/agentic-sdlc/agentic-sdlc-spec-kit/.venv/bin/specify"
    )
    if os.path.exists(fallback):
        return fallback
    pytest.skip("specify CLI is not installed or available on PATH")


def test_bundle_manifest_validates_against_upstream():
    """E2E: the bundle manifest is well-formed and valid per the upstream CLI.

    Runs `specify bundle validate` offline. Component references resolve from
    catalogs at real install time (published release artifacts), so offline
    validation only asserts structural + manifest correctness — which is the
    honest guarantee a bundle repo can make in CI without published artifacts.
    """
    specify_bin = _specify_bin()
    result = _run(
        [specify_bin, "bundle", "validate", "--path", str(BUNDLE_ROOT), "--offline"],
        cwd=BUNDLE_ROOT,
    )
    assert "well-formed and valid" in (result.stdout + result.stderr)


def test_bundle_component_sources_exist():
    """Every component `source` declared in bundle.yml must exist on disk."""
    import yaml

    manifest = yaml.safe_load((BUNDLE_ROOT / "bundle.yml").read_text())
    provides = manifest["provides"]

    for kind in ("extensions", "presets"):
        for component in provides.get(kind, []):
            source = BUNDLE_ROOT / component["source"]
            assert source.exists(), f"missing source dir for {component['id']}: {source}"

    # Extensions carry their own manifest; presets carry preset.yml.
    for ext in provides.get("extensions", []):
        assert (BUNDLE_ROOT / ext["source"] / "extension.yml").exists()
    for preset in provides.get("presets", []):
        assert (BUNDLE_ROOT / preset["source"] / "preset.yml").exists()


def test_agentic_sdlc_trace_uses_self_contained_scripts():
    """The agentic-sdlc preset's trace command must not depend on the removed
    levelup extension; it uses preset-local scripts instead."""
    trace_cmd = (
        BUNDLE_ROOT
        / "presets"
        / "agentic-sdlc"
        / "commands"
        / "adlc.spec.trace.md"
    )
    assert trace_cmd.exists()
    content = trace_cmd.read_text(encoding="utf-8")
    assert ".specify/presets/agentic-sdlc/scripts/bash/generate-trace.sh" in content
    assert ".specify/extensions/levelup" not in content


def test_no_upstream_id_collisions():
    """Bundle must not ship ids that collide with upstream's bundled extensions
    (git, bug, agent-context) or community catalog entries (tdd), which the
    bundler resolves before catalog/source."""
    import yaml

    manifest = yaml.safe_load((BUNDLE_ROOT / "bundle.yml").read_text())
    ext_ids = {e["id"] for e in manifest["provides"].get("extensions", [])}
    collisions = ext_ids & {"git", "bug", "agent-context", "tdd"}
    assert not collisions, f"colliding extension ids with upstream: {collisions}"

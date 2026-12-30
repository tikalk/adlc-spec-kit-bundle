# Graph Report - adlc-spec-kit-bundle  (2026-12-30)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 399 nodes · 731 edges · 37 communities (20 shown, 17 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 8 edges (avg confidence: 0.59)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9ebb7a53`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Community 0
- Community 1
- Community 2
- Community 3
- Community 4
- Community 5
- Community 6
- Community 7
- Community 8
- Community 9
- Community 10
- Community 11
- Community 12
- Community 13
- Community 14
- Community 15
- Community 18
- Community 19
- Community 20
- Community 21
- Community 23
- Community 24
- Community 25
- Community 26
- Community 27
- Community 30

## God Nodes (most connected - your core abstractions)
1. `create-new-feature-branch.sh script` - 21 edges
2. `main()` - 20 edges
3. `Get-WorktreeConfigValue()` - 16 edges
4. `_worktree_config_value()` - 16 edges
5. `get_repo_root()` - 15 edges
6. `_have_jq()` - 15 edges
7. `_die()` - 11 edges
8. `tasks-dag.sh script` - 10 edges
9. `main()` - 9 edges
10. `workspace-submodules.sh script` - 9 edges

## Surprising Connections (you probably didn't know these)
- `Invoke-CreateFeatureWorktree()` --calls--> `Has-Git()`  [INFERRED]
  extensions/adlc-git/scripts/powershell/worktree-utils.ps1 → extensions/adlc-git/scripts/powershell/git-common.ps1
- `create-new-feature-branch.sh script` --calls--> `get_repo_root()`  [EXTRACTED]
  extensions/adlc-git/scripts/bash/create-new-feature-branch.sh → extensions/adlc-git/scripts/bash/git-common.sh
- `tasks-dag.sh script` --calls--> `get_repo_root()`  [EXTRACTED]
  extensions/adlc-git/scripts/bash/tasks-dag.sh → extensions/adlc-git/scripts/bash/git-common.sh
- `worktree-cleanup.sh script` --calls--> `get_repo_root()`  [EXTRACTED]
  extensions/adlc-git/scripts/bash/worktree-cleanup.sh → extensions/adlc-git/scripts/bash/git-common.sh
- `worktree-utils.sh script` --calls--> `get_repo_root()`  [EXTRACTED]
  extensions/adlc-git/scripts/bash/worktree-utils.sh → extensions/adlc-git/scripts/bash/git-common.sh

## Import Cycles
- None detected.

## Communities (37 total, 17 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.08
Nodes (33): check_feature_branch(), find_specify_root(), get_repo_root(), has_git(), git-common.sh script, spec_kit_branch_matches_configured_template(), spec_kit_branch_template_config_path(), spec_kit_branch_template_enabled() (+25 more)

### Community 1 - "Community 1"
Cohesion: 0.12
Nodes (37): dataclasses, datetime, Args, branch_token(), _byte_length(), check_existing_branches(), clean_branch_name(), _err() (+29 more)

### Community 2 - "Community 2"
Cohesion: 0.20
Nodes (26): Add-ManifestTask(), Add-WorktreeManifestExclude(), ConvertTo-KebabSlug(), ConvertTo-RelativePath(), Die(), Emit-Json(), Find-ManifestTaskBranch(), Get-ManifestTaskBranches() (+18 more)

### Community 3 - "Community 3"
Cohesion: 0.17
Nodes (27): branch_scope_prefix(), branch_token(), build_branch_name(), _byte_length(), check_existing_branches(), clean_branch_name(), extract_feature_num_from_branch(), _extract_highest_number() (+19 more)

### Community 4 - "Community 4"
Cohesion: 0.24
Nodes (26): cmd_create_feature_worktree(), cmd_create_task_branch(), cmd_finish_feature(), cmd_is_in_worktree(), cmd_list_worktrees(), cmd_merge_task_branch(), cmd_read_manifest(), cmd_remove_feature_worktree() (+18 more)

### Community 5 - "Community 5"
Cohesion: 0.13
Nodes (21): Assert-BranchTemplateValid(), ConvertTo-BranchToken(), ConvertTo-CleanBranchName(), Expand-BranchTemplate(), Get-AppToken(), Get-BranchName(), Get-BranchScopePrefix(), Get-GitAuthorToken() (+13 more)

### Community 6 - "Community 6"
Cohesion: 0.15
Nodes (19): _build_section(), _collect_context_files(), ensure_mdc_frontmatter(), _err(), _get_str(), main(), Return an error message when the path escapes the project root., Derive the plan path: feature.json first, then the mtime fallback. (+11 more)

### Community 7 - "Community 7"
Cohesion: 0.21
Nodes (13): Find-SpecifyRoot(), Get-RepoRoot(), Get-SpecKitBranchTemplateConfigPath(), Get-SpecKitBranchTemplateScalar(), Get-SpecKitBranchTemplateValidationMessage(), Get-SpecKitEffectiveBranchName(), Get-SpecKitIssueKeyRegex(), Get-SpecKitResolvedBranchTemplate() (+5 more)

### Community 8 - "Community 8"
Cohesion: 0.27
Nodes (12): ConvertTo-TasksJson(), ConvertTo-WavesJson(), Die(), Extract-Files(), Get-ExecutionMode(), Invoke-Classify(), Invoke-Coalesce(), Invoke-Generate() (+4 more)

### Community 9 - "Community 9"
Cohesion: 0.31
Nodes (11): _build_task_obj(), _classify_execution_mode(), _compute_waves(), _detect_phase(), _die(), _err(), _extract_files(), _have_jq() (+3 more)

### Community 10 - "Community 10"
Cohesion: 0.18
Nodes (3): _find_project_root(), generate_trace(), generate-trace.sh script

### Community 11 - "Community 11"
Cohesion: 0.18
Nodes (12): pytest, Run a subprocess, surfacing stdout/stderr on failure for clear diagnostics., E2E: the bundle manifest is well-formed and valid per the upstream CLI. Runs…, Every component `source` declared in bundle.yml must exist on disk., The agentic-sdlc preset's trace command must not depend on the removed levelup…, Bundle must not ship ids that collide with upstream's bundled extensions (git,…, _run(), _specify_bin() (+4 more)

### Community 12 - "Community 12"
Cohesion: 0.24
Nodes (10): _find_project_root(), main(), _parse_auto_commit_config(), Path, Git extension: auto_commit.py Automatically commit changes after a Spec Kit…, Strip one leading quote and all trailing quotes, mirroring the bash sed., Parse the auto_commit section for this event, mirroring the bash line parser.…, _strip_quotes() (+2 more)

### Community 13 - "Community 13"
Cohesion: 0.29
Nodes (9): Extract-DecisionPatterns(), Extract-EvidenceLinks(), Extract-ExecutionContext(), Extract-FinalSolution(), Extract-KeyDecisions(), Extract-ProblemStatement(), Extract-ReusablePatterns(), Extract-SessionOverview() (+1 more)

### Community 14 - "Community 14"
Cohesion: 0.20
Nodes (10): check_feature_branch(), effective_branch_name(), has_git(), Path, Check if we have git available at the repo root., Git-specific common helpers for the git extension. Python port of ``git-…, Strip a single optional path segment (e.g. gitflow "feat/004-name" ->…, Validate that a branch name matches the expected feature branch pattern.… (+2 more)

### Community 15 - "Community 15"
Cohesion: 0.31
Nodes (8): _find_project_root(), main(), Path, Git extension: initialize_repo.py Initialize a Git repository with an initial…, Read init_commit_message from git-config.yml, mirroring the bash sed pipeline., _read_commit_message(), subprocess, sys

### Community 18 - "Community 18"
Cohesion: 0.70
Nodes (4): analyze_file(), find_test_files(), main(), validate-test-quality.sh script

### Community 19 - "Community 19"
Cohesion: 0.70
Nodes (4): run-deterministic.sh script, run_lint(), run_smoke(), run_tests()

### Community 21 - "Community 21"
Cohesion: 0.83
Nodes (3): generate_risk_tests(), parse_risks(), generate-risk-tests.sh script

### Community 23 - "Community 23"
Cohesion: 0.83
Nodes (3): _find_project_root(), validate-trace.sh script, validate_section()

## Knowledge Gaps
- **10 isolated node(s):** `git-common.sh script`, `ADDED_IGNORE`, `ADDED_NEGATIONS`, `VERIFIED_IGNORE`, `VERIFIED_NEGATIONS` (+5 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 106 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_repo_root()` connect `Community 0` to `Community 9`, `Community 3`, `Community 4`?**
  _High betweenness centrality (0.011) - this node is a cross-community bridge._
- **Why does `create-new-feature-branch.sh script` connect `Community 3` to `Community 0`?**
  _High betweenness centrality (0.008) - this node is a cross-community bridge._
- **Why does `Invoke-CreateFeatureWorktree()` connect `Community 2` to `Community 7`?**
  _High betweenness centrality (0.006) - this node is a cross-community bridge._
- **What connects `git-common.sh script`, `ADDED_IGNORE`, `ADDED_NEGATIONS` to the rest of the system?**
  _10 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Community 0` be split into smaller, more focused modules?**
  _Cohesion score 0.08194905869324474 - nodes in this community are weakly interconnected._
- **Should `Community 1` be split into smaller, more focused modules?**
  _Cohesion score 0.11806543385490754 - nodes in this community are weakly interconnected._
- **Should `Community 5` be split into smaller, more focused modules?**
  _Cohesion score 0.12535612535612536 - nodes in this community are weakly interconnected._
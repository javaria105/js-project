import requests
from typing import Dict, Any
from pydantic import BaseModel

# Define a Pydantic model to represent the structure of project settings
class ProjectSettings(BaseModel):
    # Core project settings
    default_branch: str
    visibility: str
    request_access_enabled: bool
    merge_method: str
    only_allow_merge_if_pipeline_succeeds: bool
    only_allow_merge_if_all_discussions_are_resolved: bool
    allow_merge_on_skipped_pipeline: bool
    remove_source_branch_after_merge: bool
    squash_option: str
    autoclose_referenced_issues: bool
    issues_enabled: bool
    jobs_enabled: bool
    # Push rule and security settings
    reject_unsigned_commits: bool
    commit_committer_check: bool
    prevent_secrets: bool
    # Additional settings
    protected_branches: list
    error_tracking_active: bool
    ci_config_path: str

# Fetch all relevant project settings from the GitLab API
def fetch_project_settings(project_id: str, token: str) -> Dict[str, Any]:
    # Prepare headers for authentication
    headers = {"PRIVATE-TOKEN": token}
    url = f"https://gitlab.com/api/v4/projects/{project_id}"
    response = requests.get(url, headers=headers)

    # Check for successful response
    if response.status_code != 200:
        raise RuntimeError(f"Failed to fetch project: {response.text}")

    data = response.json()

    # Fetch protected branches (names and code owner approval requirement)
    pb_url = f"{url}/protected_branches"
    pb_response = requests.get(pb_url, headers=headers)
    protected_branches_json = pb_response.json() if pb_response.status_code == 200 else []

    # Build a dict: branch name -> code_owner_approval_required
    protected_branches = [branch.get("name") for branch in protected_branches_json]
    code_owner_approval_required = {
        branch.get("name"): branch.get("code_owner_approval_required")
        for branch in protected_branches_json
    }

    # Fetch error tracking settings
    et_url = f"{url}/error_tracking/settings"
    et_response = requests.get(et_url, headers=headers)
    error_tracking_settings = et_response.json() if et_response.status_code == 200 else {}
    error_tracking_active = error_tracking_settings.get("active")

    # Fetch push rule settings
    pr_url = f"{url}/push_rule"
    pr_response = requests.get(pr_url, headers=headers)
    push_rule = pr_response.json() if pr_response.status_code == 200 else {}
    reject_unsigned_commits = push_rule.get("reject_unsigned_commits")
    commit_committer_check = push_rule.get("commit_committer_check")
    prevent_secrets = push_rule.get("prevent_secrets")

    # Fetch CI/CD config path
    ci_config_path = data.get("ci_config_path")

    # Return a dictionary of all relevant settings
    return {
        "default_branch": data.get("default_branch"),
        "visibility": data.get("visibility"),
        "request_access_enabled": data.get("request_access_enabled"),
        "merge_method": data.get("merge_method"),
        "only_allow_merge_if_pipeline_succeeds": data.get("only_allow_merge_if_pipeline_succeeds"),
        "only_allow_merge_if_all_discussions_are_resolved": data.get("only_allow_merge_if_all_discussions_are_resolved"),
        "allow_merge_on_skipped_pipeline": data.get("allow_merge_on_skipped_pipeline"),
        "remove_source_branch_after_merge": data.get("remove_source_branch_after_merge"),
        "squash_option": data.get("squash_option"),
        "autoclose_referenced_issues": data.get("autoclose_referenced_issues"),
        "issues_enabled": data.get("issues_enabled"),
        "jobs_enabled": data.get("jobs_enabled"),
        "reject_unsigned_commits": reject_unsigned_commits,
        "commit_committer_check": commit_committer_check,
        "prevent_secrets": prevent_secrets,
        "protected_branches": protected_branches,
        "code_owner_approval_required": code_owner_approval_required,
        "error_tracking_active": error_tracking_active,
        "ci_config_path": ci_config_path,
    }

# Compare actual project settings to the expected (template) settings
def compare_configs(actual: Dict[str, Any], expected: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    results = {}
    # For each setting in the template, compare with the actual value
    for key in expected.keys():
        actual_value = actual.get(key)
        expected_value = expected.get(key)
        # Store the comparison result for reporting
        results[key] = {
            "expected": expected_value,
            "actual": actual_value,
            "match": actual_value == expected_value
        }
    return results

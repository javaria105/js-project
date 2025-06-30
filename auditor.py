import requests
from typing import Dict, Any
from pydantic import BaseModel


class ProjectSettings(BaseModel):
    default_branch: str
    merge_method: str
    only_allow_merge_if_pipeline_succeeds: bool
    only_allow_merge_if_all_discussions_are_resolved: bool
    request_access_enabled: bool


def fetch_project_settings(project_id: str, token: str) -> Dict[str, Any]:
    headers = {"PRIVATE-TOKEN": token}
    url = f"https://gitlab.com/api/v4/projects/{project_id}"
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise RuntimeError(f"Failed to fetch project: {response.text}")

    data = response.json()
    return {
        "default_branch": data.get("default_branch"),
        "merge_method": data.get("merge_method"),
        "only_allow_merge_if_pipeline_succeeds": data.get("only_allow_merge_if_pipeline_succeeds"),
        "only_allow_merge_if_all_discussions_are_resolved": data.get("only_allow_merge_if_all_discussions_are_resolved"),
        "request_access_enabled": data.get("request_access_enabled"),
        "visibility": data.get("visibility"),
        "only_allow_merge_if_commit_signatures_verified": data.get("only_allow_merge_if_commit_signatures_verified"),
    }


def compare_configs(actual: Dict[str, Any], expected: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    results = {}
    for key in expected.keys():
        actual_value = actual.get(key)
        expected_value = expected.get(key)
        results[key] = {
            "expected": expected_value,
            "actual": actual_value,
            "match": actual_value == expected_value
        }
    return results

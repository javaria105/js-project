# javariasarwar-project

## ✨ Description
This CLI tool audits one or more GitLab projects against a predefined YAML settings template.
It fetches project settings via the GitLab API, compares them to expected values, and outputs 
a detailed compliance report in a table.

## 🗂️ Project Structure
```
javariasarwar-project/
├── auditor_project/
│   ├── __init__.py
│   ├── auditor.py                  # Core logic
│   └── cli.py                      # CLI entrypoint
├── sample-outputs/
│   ├── all-settings-compliant.png  # Screenshot of a compliant project audit
│   └── differences-found.png       # Screenshot of a non-compliant project audit
├── README.md
├── config_template.yaml            # Sample compliance template
└── requirements.txt
```

## 🚀 How To Run

⚠️ **Pre-requisites:** Make sure Python 3.12+ is installed, then:

1. Install dependencies:  
```
pip install -r requirements.txt
```
2. Run audit:
```
python3 -m auditor_project.cli audit <PROJECT-ID> <ANOTHER-ID> \
  --token <YOUR_GITLAB_TOKEN> \
  --template-file config_template.yaml  
```
3. (Optional) To see all available commands:
```
python3 -m auditor_project.cli --help
```

## 📊 Sample Outputs
🟡 Differences Found Output:
![Differences Found Output](sample-outputs/differences-found.png)

🟢 All Settings Compliant Output:
![All Settings Compliant Output](sample-outputs/all-settings-compliant.png)

## 📦 Dependencies
```
typer
PyYAML
pydantic
rich
requests
```

## ✅ Settings Audited
```
default_branch
visibility
request_access_enabled
merge_method
only_allow_merge_if_pipeline_succeeds
only_allow_merge_if_all_discussions_are_resolved
allow_merge_on_skipped_pipeline
remove_source_branch_after_merge
squash_option
autoclose_referenced_issues
issues_enabled
jobs_enabled
reject_unsigned_commits
commit_committer_check
prevent_secrets
protected_branches
code_owner_approval_required
error_tracking_active
ci_config_path
```

## 👩‍💻 Author
Built by Javaria Sarwar for Oklo DevOps tooling.

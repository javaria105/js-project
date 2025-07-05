# javariasarwar-project

## Description
This project accepts GitLab project IDs and a personal access token to fetch the project's settings via GitLab API and compare 
them against settings in `config_template.yaml` and prints mismatches in a table.

## Project Structure
```
gitlab_project_auditor/
├── auditor.py          # Core logic
├── cli.py              # CLI entrypoint
├── config_template.yaml # Sample compliance template
├── requirements.txt
├── sample-outputs/
└── README.md
```

## How to run
1. Install dependencies:
```
pip install -r requirements.txt
```
2. Run audit:
```
python cli.py --token YOUR_GITLAB_TOKEN --template-file config_template.yaml <project-id> <another-id>
```

## Sample Outputs
![Differences Found Output](sample-outputs/differences-found.png)
![All Settings Compliant Output](sample-outputs/all-settings-compliant.png)
## Maintains
- Modern Python practices (typer, pydantic, structural matching if needed)

- Human-readable output via rich

- Fully read-only GitLab access

- Easily extensible for more checks


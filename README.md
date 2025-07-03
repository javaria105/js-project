# javariasarwar-project



## Project Structure
```
gitlab_project_auditor/
├── auditor.py          # Core logic
├── cli.py              # CLI entrypoint
├── config_template.yaml # Sample compliance template
├── requirements.txt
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

## Maintains
- Modern Python practices (typer, pydantic, structural matching if needed)

- Human-readable output via rich

- Fully read-only GitLab access

- Easily extensible for more checks


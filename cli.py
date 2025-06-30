import typer
import yaml
from pathlib import Path
from auditor import fetch_project_settings, compare_configs
from rich.console import Console

app = typer.Typer(invoke_without_command=True)
console = Console()


def main():
    app()


@app.command("")
def audit(
    token: str = typer.Option(..., prompt=True, help="GitLab Personal Access Token"),
    project_ids: list[str] = typer.Argument(..., help="One or more GitLab project IDs or URLs"),
    template_file: Path = typer.Option(..., help="Path to template YAML config file")
):
    with open(template_file, 'r') as f:
        template = yaml.safe_load(f)

    for pid in project_ids:
        console.rule(f"[bold blue] Auditing Project {pid}")
        try:
            settings = fetch_project_settings(pid, token)
            results = compare_configs(settings, template)

            if all(info["match"] for info in results.values()):
                console.print("[bold green]:white_check_mark: No differences found![/bold green]")
            else:
                console.print("[bold red]:x: Differences found:[/bold red]")

                for key, info in results.items():
                    if info["match"]:
                        console.print(
                            f":white_check_mark: [bold]{key}[/bold]: Expected=[cyan]{info['expected']}[/cyan], Actual=[magenta]{info['actual']}[/magenta] [green]MATCH[/green]"
                     )
                    else:
                        console.print(
                            f":x: [bold]{key}[/bold]: Expected=[cyan]{info['expected']}[/cyan], Actual=[magenta]{info['actual']}[/magenta] [red]MISMATCH[/red]"
                        )

        except Exception as e:
            console.print(f"[bold red]Error: {e}[/bold red]")


if __name__ == "__main__":
    main()

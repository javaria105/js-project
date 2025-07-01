import typer
import yaml
from pathlib import Path
from auditor import fetch_project_settings, compare_configs
from rich.console import Console
from rich.table import Table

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
        console.rule(f"[bold blue] Auditing Project {pid}", style="blue")
        try:
            settings = fetch_project_settings(pid, token)
            results = compare_configs(settings, template)

            if all(info["match"] for info in results.values()):
                console.print()
                console.print("[bold green]:tada: All Settings Compliant! :tada:[/bold green]")
                console.print()
            else:
                console.print()
                console.print("[bold red]:cry: Difference(s) Found! :cry:[/bold red]")
                console.print()

                table = Table(show_header=True, header_style="bold magenta")
                table.add_column("Status", style="bold", justify="center")
                table.add_column("Setting", style="bold cyan")
                table.add_column("Expected", style="green")
                table.add_column("Actual", style="yellow")
                table.add_column("Result", style="bold")

                for key, info in results.items():
                    status = ":white_check_mark:" if info["match"] else ":x:"
                    result = "[bright_green]MATCH[/bright_green]" if info["match"] else "[bright_red]MISMATCH[/bright_red]"
                    table.add_row(
                        status,
                        key,
                        str(info["expected"]),
                        str(info["actual"]),
                        result
                    )
                console.print(table)

        except Exception as e:
            console.print(f"[bold red]Error: {e}[/bold red]")


if __name__ == "__main__":
    main()

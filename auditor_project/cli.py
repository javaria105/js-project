import typer
import yaml
from pathlib import Path
from auditor_project.auditor import fetch_project_settings, compare_configs
from rich.console import Console
from rich.table import Table

# Initialize Typer app and Rich console for CLI and output formatting
app = typer.Typer()
console = Console()

# Dummy command to force Typer to treat it as a multi-command app.
@app.command()
def hello():
    print("Hello from Typer!")

# Register the audit command as a Typer subcommand
@app.command()
def audit(
    token: str = typer.Option(..., help="GitLab Personal Access Token"),
    project_ids: list[str] = typer.Argument(..., help="One or more GitLab project IDs"),
    template_file: Path = typer.Option(..., help="Path to template YAML config file")
  ):
    # Load YAML template file containing sample project settings
    with open(template_file, 'r') as f:
        template = yaml.safe_load(f)

    # Iterate over each provided project ID
    for pid in project_ids:
        # Print a rule/header for the current project audit
        console.rule(f"[bold blue] Auditing Project {pid}", style="blue")
        try:
            # Fetch actual project settings from GitLab
            settings = fetch_project_settings(pid, token)
            # Compare actual settings to the template
            results = compare_configs(settings, template)

            # If all settings match the template, print "All Settings Compliant!"
            if all(info["match"] for info in results.values()):
                console.print()
                console.print("[bold green]:tada: All Settings Compliant! :tada:[/bold green]")
                console.print()
            else:
                # If there are differences, print "Difference(s) Found!"
                console.print()
                console.print("[bold red]:cry: Difference(s) Found! :cry:[/bold red]")
                console.print()

                # Create a table to display audit results
                table = Table(show_header=True, header_style="bold magenta")
                table.add_column("Status", style="bold", justify="center")
                table.add_column("Setting", style="bold cyan")
                table.add_column("Expected", style="green")
                table.add_column("Actual", style="yellow")
                table.add_column("Result", style="bold")

                # Print each setting's comparison result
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
            # Print any errors encountered during the audit
            print(f"[DEBUG] Exception: {e}")
            console.print(f"[bold red]Error: {e}[/bold red]")

if __name__ == "__main__":
    app()
"""Probe: typer behaviour across eras (offline, deterministic)."""
import typer
from typer.testing import CliRunner

app = typer.Typer()

@app.command()
def hello(name: str = "world", count: int = 1):
    for _ in range(count):
        typer.echo(f"Hello {name}!")

runner = CliRunner()
# 1. basic invocation
r = runner.invoke(app, ["--name", "Ada", "--count", "2"])
print("basic exit:", r.exit_code)
print("basic out:", repr(r.output))
# 2. help text
r = runner.invoke(app, ["--help"])
print("help exit:", r.exit_code)
print("help out:", repr(r.output))
# 3. invalid option value error path
r = runner.invoke(app, ["--count", "notanint"])
print("bad value exit:", r.exit_code)
print("bad value out:", repr(r.output))
# 4. unknown option error path
r = runner.invoke(app, ["--nope"])
print("unknown opt exit:", r.exit_code)
print("unknown opt out:", repr(r.output))
# 5. defaults only
r = runner.invoke(app, [])
print("defaults exit:", r.exit_code)
print("defaults out:", repr(r.output))

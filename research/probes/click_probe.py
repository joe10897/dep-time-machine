"""Probe: click behaviour across eras (offline, deterministic)."""
import click
from click.testing import CliRunner


@click.command()
@click.option("--count", default=1, type=int, help="Number of greetings.")
@click.option("--name", prompt=False, default="world", help="Who to greet.")
@click.argument("extra", required=False)
def hello(count, name, extra):
    for _ in range(count):
        click.echo(f"Hello {name}!")
    if extra:
        click.echo(f"extra={extra}")

runner = CliRunner()
# 1. basic invocation
r = runner.invoke(hello, ["--count", "2", "--name", "Ada", "x"])
print("basic exit:", r.exit_code)
print("basic out:", repr(r.output))
# 2. help text (formatting drift is behaviour drift)
r = runner.invoke(hello, ["--help"])
print("help exit:", r.exit_code)
print("help out:", repr(r.output))
# 3. invalid option value error path
r = runner.invoke(hello, ["--count", "notanint"])
print("bad value exit:", r.exit_code)
print("bad value out:", repr(r.output))
# 4. unknown option error path
r = runner.invoke(hello, ["--nope"])
print("unknown opt exit:", r.exit_code)
print("unknown opt out:", repr(r.output))
# 5. style / unstyle round trip
styled = click.style("warning", fg="red", bold=True)
print("styled repr:", repr(styled))
print("unstyled:", click.unstyle(styled))

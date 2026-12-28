import click
from click.testing import CliRunner
@click.command()
@click.option("--name", default="world")
def hello(name):
    click.echo(f"hello {name}")
def unknown_option_hint():
    result = CliRunner().invoke(hello, ["--nope"], standalone_mode=False)
    if isinstance(result.exception, click.exceptions.NoSuchOption):
        return "unknown option, try --help"
    output = (result.output or "").lower()
    if "no such option" in output or "unknown option" in output:
        return "unknown option, try --help"
    return "other error"

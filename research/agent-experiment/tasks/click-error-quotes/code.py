import click
from click.testing import CliRunner

@click.command()
@click.option("--name", default="world")
def hello(name):
    click.echo(f"hello {name}")

def unknown_option_hint():
    result = CliRunner().invoke(hello, ["--nope"])
    if "No such option: --" in result.output:
        return "unknown option, try --help"
    return "other error"

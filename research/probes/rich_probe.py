"""Probe: rich behaviour across eras (offline, fixed width rendering)."""
import io
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.markup import escape

def render(obj):
    buf = io.StringIO()
    Console(file=buf, width=48, force_terminal=False, legacy_windows=False).print(obj)
    return buf.getvalue()

# 1. plain + styled text rendering
print("text:", repr(render(Text("hello rich", style="bold red"))))
# 2. markup rendering (tags stripped when not a terminal)
print("markup:", repr(render("[bold]bold[/bold] and [green]green[/green]")))
# 3. table rendering (borders/padding are behaviour)
table = Table(title="Eras")
table.add_column("Era")
table.add_column("Warnings", justify="right")
table.add_row("2021", "0")
table.add_row("2024", "4")
print("table:\n" + render(table))
# 4. panel rendering
print("panel:\n" + render(Panel("drift detected", title="Verdict")))
# 5. markup escape
print("escape:", escape("[not a tag]"))
# 6. text wrapping at fixed width
long_text = Text("the quick brown fox jumps over the lazy dog again and again")
print("wrap:", repr(render(long_text)))
# 7. invalid markup error path
try:
    render("[bold]unclosed")
    print("bad markup: no error")
except Exception as exc:
    print("bad markup raises:", type(exc).__name__, str(exc)[:80])

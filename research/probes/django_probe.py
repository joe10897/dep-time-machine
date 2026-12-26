"""Probe: django behaviour across eras (offline, deterministic).

No database, no server: settings configured in-process, probes cover
forms/validators error messages, template rendering, URL reversing,
QueryDict parsing and text/date utilities.
"""
import datetime

import django
from django.conf import settings

settings.configure(
    DEBUG=True,
    SECRET_KEY="probe",
    ROOT_URLCONF=__name__,
    INSTALLED_APPS=["django.contrib.contenttypes", "django.contrib.auth"],
    USE_TZ=True,
    TEMPLATES=[{"BACKEND": "django.template.backends.django.DjangoTemplates"}],
)
django.setup()

from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import URLValidator, validate_email
from django.http import JsonResponse, QueryDict
from django.template import engines
from django.urls import Resolver404, path, resolve, reverse
from django.utils import timezone
from django.utils.dateformat import format as date_format
from django.utils.text import Truncator, slugify
from django.utils.timesince import timesince


def item_view(request, item_id):
    pass


urlpatterns = [path("items/<int:item_id>/", item_view, name="item")]

# 1. URL reverse / resolve, plus 404 error path
print("reverse:", reverse("item", args=[42]))
match = resolve("/items/7/")
print("resolve:", match.url_name, match.kwargs)
try:
    resolve("/nope/")
except Resolver404 as exc:
    print("resolver404:", str(exc)[:60])

# 2. form field validation error messages
class SignupForm(forms.Form):
    email = forms.EmailField()
    age = forms.IntegerField(min_value=0, max_value=150)
    code = forms.CharField(min_length=3)


form = SignupForm(data={"email": "not-an-email", "age": "999", "code": "x"})
print("form valid:", form.is_valid())
print("form errors:", sorted((k, [str(e) for e in v]) for k, v in form.errors.items()))

# 3. validators error messages
for label, fn, value in [
    ("url", URLValidator(), "not a url"),
    ("email", validate_email, "missing-at.example.com"),
]:
    try:
        fn(value)
        print(label, "validator: ok")
    except ValidationError as exc:
        print(label, "validator error:", exc.messages)

# 4. template rendering: filters + autoescape
engine = engines["django"]
tpl = engine.from_string(
    "{{ name }}|{{ missing|default:'none' }}|{{ price|floatformat:2 }}|{{ items|join:', ' }}"
)
print("template:", tpl.render({"name": "<Ada>", "price": 3.14159, "items": ["a", "b"]}))

# 5. QueryDict parsing (encoding, repeated keys, blank values)
qd = QueryDict("a=1&a=2&b=hello+world&c=%E4%B8%AD%E6%96%87&d=")
print("querydict:", sorted((k, qd.getlist(k)) for k in qd))

# 6. JsonResponse body + content type
resp = JsonResponse({"b": 1, "a": [1, 2]})
print("jsonresponse:", resp.status_code, resp["Content-Type"], resp.content.decode())

# 7. text utilities
print("slugify:", slugify("Héllo Wörld! 2026"))
print("truncate:", Truncator("one two three four five").words(3))

# 8. date/time utilities with fixed instants
now = datetime.datetime(2026, 1, 15, 12, 0, tzinfo=datetime.timezone.utc)
then = datetime.datetime(2025, 12, 25, 12, 0, tzinfo=datetime.timezone.utc)
print("timesince:", timesince(then, now))
print("dateformat:", date_format(now, "Y-m-d H:i"))
print("parse_datetime:", timezone.datetime.fromisoformat("2026-01-15T12:00:00+00:00").isoformat())

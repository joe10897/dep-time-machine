"""Probe: celery behaviour across eras (offline, deterministic).

App config defaults, task registration, signature serialization, eager
execution. No broker is contacted.
"""
from celery import Celery, chain, group
from celery.schedules import crontab

app = Celery("probe")

# 1. config defaults
print("broker_url:", app.conf.broker_url)
print("result_backend:", app.conf.result_backend)
print("task_serializer:", app.conf.task_serializer)
print("accept_content:", sorted(app.conf.accept_content))
print("task_always_eager:", app.conf.task_always_eager)
print("timezone:", repr(app.conf.timezone))
print("task_track_started:", app.conf.task_track_started)
print("worker_prefetch_multiplier:", app.conf.worker_prefetch_multiplier)


@app.task
def add(x, y):
    return x + y


@app.task(bind=True, max_retries=3)
def flaky(self, value):
    raise ValueError("boom")


# 2. task registration + task attribute defaults
print("add name:", add.name)
print("registered probe tasks:", sorted(n for n in app.tasks if n.startswith("probe") or "add" in n or "flaky" in n))
print("add max_retries:", add.max_retries)
print("add acks_late:", add.acks_late)
print("add rate_limit:", add.rate_limit)
print("add time_limit:", add.time_limit)
print("flaky max_retries:", flaky.max_retries)

# 3. signature serialization shape
sig = add.s(2, 3)
print("sig task:", sig.task)
print("sig args:", sig.args)
print("sig kwargs:", sig.kwargs)
print("sig options:", sorted(sig.options.keys()))
print("sig repr:", repr(sig))

# 4. canvas composition reprs
print("chain repr:", repr(chain(add.s(1, 2), add.s(3))))
print("group repr:", repr(group(add.s(1, 2), add.s(3, 4))))

# 5. eager execution (no broker). Note: celery 5.2 pins setuptools<59.7,
# whose pkg_resources crashes on Python 3.12 (pkgutil.ImpImporter removed)
# when the result backend loads -- recorded as a labelled line.
app.conf.task_always_eager = True
try:
    result = add.delay(2, 3)
    print("eager state:", result.state)
    print("eager result:", result.get())
    print("eager successful:", result.successful())
except Exception as exc:
    print("eager raises:", type(exc).__name__, str(exc)[:140])

# 6. eager failure path
try:
    failed = flaky.delay(1)
    print("failed state:", failed.state)
    print("failed result type:", type(failed.result).__name__)
    print("failed successful:", failed.successful())
except Exception as exc:
    print("failed eager raises:", type(exc).__name__, str(exc)[:140])

# 7. unknown task lookup error
try:
    app.tasks["probe.nope"]
    print("unknown task: no error")
except Exception as exc:
    print("unknown task raises:", type(exc).__name__, str(exc)[:120])

# 8. beat schedule crontab repr
daily = crontab(minute=0, hour=8)
print("crontab minute/hour:", sorted(daily.minute), sorted(daily.hour))
weekly = crontab(minute="*/15", day_of_week="mon-fri")
print("crontab */15 minutes:", sorted(weekly.minute))
print("crontab mon-fri days:", sorted(weekly.day_of_week))

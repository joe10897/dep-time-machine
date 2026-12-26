"""Probe: sqlalchemy behaviour across eras (in-memory sqlite, deterministic)."""
from sqlalchemy import create_engine, text, select, MetaData, Table, Column, Integer, String
from sqlalchemy.exc import IntegrityError, NoSuchTableError

engine = create_engine("sqlite://")
meta = MetaData()
users = Table("users", meta, Column("id", Integer, primary_key=True), Column("name", String, unique=True))
meta.create_all(engine)

# 1. insert + select round trip
with engine.begin() as conn:
    conn.execute(users.insert(), [{"id": 1, "name": "ada"}, {"id": 2, "name": "grace"}])
with engine.connect() as conn:
    rows = conn.execute(select(users.c.id, users.c.name).order_by(users.c.id)).fetchall()
print("rows:", rows)

# 2. compiled SQL string for a query
stmt = select(users.c.name).where(users.c.id > 1)
print("compiled:", str(stmt.compile(compile_kwargs={"literal_binds": True})))

# 3. scalar + count
with engine.connect() as conn:
    print("count:", conn.execute(text("SELECT COUNT(*) FROM users")).scalar())

# 4. unique constraint error path
try:
    with engine.begin() as conn:
        conn.execute(users.insert(), {"id": 3, "name": "ada"})
except IntegrityError as exc:
    print("dup raises:", type(exc).__name__, str(exc.orig)[:70])

# 5. missing table error path
try:
    with engine.connect() as conn:
        conn.execute(text("SELECT * FROM nope")).fetchall()
except Exception as exc:
    print("missing table raises:", type(exc).__name__, str(getattr(exc, "orig", exc))[:70])

# 6. reflection of existing table
meta2 = MetaData()
reflected = Table("users", meta2, autoload_with=engine)
print("reflected cols:", sorted(reflected.columns.keys()))

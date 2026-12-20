---
title: SQLAlchemy
description: Working with SQL databases from Python using SQLAlchemy 2. Typed models, sessions and the unit of work, select() queries, transactions that roll back, atomic updates, and choosing how relationships load.
permalink: /languages/frameworks/python/sqlalchemy/
level: Intermediate
time: 30 min
prereqs:
  - /languages/frameworks/python/fastapi/
next:
  - /languages/frameworks/python/testing-mocking/
requires:
  python: [sqlalchemy]
---

## What it's for

SQLAlchemy is Python's standard toolkit for talking to SQL databases (PostgreSQL, MySQL, SQLite, SQL Server, Oracle). It has two layers you can use together. **Core** builds SQL from Python expressions, so `select(User).where(User.credits >= 50)` becomes a parameterised `SELECT` for whichever database you're on. The **ORM** maps tables to classes, tracks the objects you load and change, and writes the right `INSERT` and `UPDATE` statements when you commit.

It's used by Flask and FastAPI applications, data pipelines, and Alembic (its migration tool). The examples here use the SQLAlchemy 2.0 style, which is the one to learn; much older material online uses the 1.x `session.query(...)` style.

## The mental model

**The engine is the connection pool.** `create_engine("postgresql+psycopg://...")` creates it once per process. It doesn't connect until it needs to.

**Models are typed classes.** `id: Mapped[int] = mapped_column(primary_key=True)` declares a column and its Python type in one line. `Mapped[str]` with no `Optional` means `NOT NULL`. `relationship()` links classes through a foreign key.

**A session is a unit of work.** You load objects through a `Session`, change them like ordinary Python objects, `session.add()` new ones, and `session.commit()` writes everything in one transaction. Until you commit, nothing is permanent; `session.rollback()` throws the changes away. Keep a session short: one per request or one per job.

**Queries are `select()` statements.** `session.scalars(select(User).where(...))` returns model objects; `session.execute(...)` returns rows. `session.get(User, 5)` looks up by primary key and returns `None` if it's missing.

**Relationships load lazily by default.** Touching `user.orders` the first time runs a query. That's convenient for one object and a performance trap in a loop. Loader options such as `selectinload(User.orders)` load them up front.

## A complete example

The same small shop as on the [GORM page](/languages/frameworks/go/gorm/): users with credits and orders that spend them. The program creates the tables, shows what happens on a unique-constraint violation, runs a checkout that commits and one that rolls back, and compares lazy loading with `selectinload`. An event listener counts `SELECT` statements so the difference is visible.

```python
from sqlalchemy import (CheckConstraint, ForeignKey, String, create_engine, event,
                        func, select, update)
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import (DeclarativeBase, Mapped, Session, mapped_column,
                            relationship, selectinload)


class Base(DeclarativeBase):
    pass


# Each class is a table; Mapped[...] gives each column a Python type.
class User(Base):
    __tablename__ = "users"
    __table_args__ = (CheckConstraint("credits >= 0"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(200), unique=True)
    name: Mapped[str]
    credits: Mapped[int] = mapped_column(default=0)
    orders: Mapped[list["Order"]] = relationship(back_populates="user")


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    item: Mapped[str]
    price: Mapped[int]
    user: Mapped[User] = relationship(back_populates="orders")


class NotEnoughCredits(Exception):
    pass


def checkout(session: Session, user_id: int, cart: list[tuple[str, int]]) -> None:
    """Charge for every item and record the orders, all or nothing."""
    with session.begin():  # commits on success, rolls back on any exception
        for item, price in cart:
            # Check and subtract in one UPDATE so concurrent checkouts can't
            # both spend the same credits.
            result = session.execute(
                update(User)
                .where(User.id == user_id, User.credits >= price)
                .values(credits=User.credits - price)
            )
            if result.rowcount == 0:
                raise NotEnoughCredits(item)
            session.add(Order(user_id=user_id, item=item, price=price))


if __name__ == "__main__":
    engine = create_engine("sqlite://")  # in-memory database
    Base.metadata.create_all(engine)

    # Count SELECT statements so we can compare loading strategies.
    selects = 0

    @event.listens_for(engine, "before_cursor_execute")
    def count(conn, cursor, statement, *args):
        global selects
        if statement.lstrip().upper().startswith("SELECT"):
            selects += 1

    with Session(engine) as session:
        session.add_all([
            User(email="ada@example.com", name="Ada", credits=100),
            User(email="grace@example.com", name="Grace", credits=30),
            User(email="linus@example.com", name="Linus", credits=60),
        ])
        session.commit()

        session.add(User(email="ada@example.com", name="Ada again"))
        try:
            session.commit()
        except IntegrityError:
            session.rollback()  # the session is unusable until you roll back
            print("duplicate email rejected")

        # get() returns None; scalars().one() raises if there isn't exactly one.
        print("user 999:", session.get(User, 999))
        rich = session.scalars(
            select(User).where(User.credits >= 50).order_by(User.credits.desc())
        ).all()
        print("credits >= 50:", [(u.name, u.credits) for u in rich])

    with Session(engine) as session:
        for user_id, cart in [(1, [("book", 40), ("lamp", 25)]),
                              (2, [("desk", 20), ("chair", 15)]),
                              (3, [("pen", 5)])]:
            try:
                checkout(session, user_id, cart)
                print(f"user {user_id}: ok")
            except NotEnoughCredits as exc:
                print(f"user {user_id}: not enough credits for {exc}")

    with Session(engine) as session:
        grace = session.get(User, 2)
        n = session.scalar(select(func.count()).select_from(Order).where(Order.user_id == 2))
        print(f"grace has {grace.credits} credits and {n} orders")

    # Lazy loading: touching user.orders runs one query per user.
    with Session(engine) as session:
        selects = 0
        users = session.scalars(select(User).order_by(User.id)).all()
        counts = [len(u.orders) for u in users]
        print("lazy:", selects, "selects", counts)

    # selectinload fetches every user's orders in one extra query.
    with Session(engine) as session:
        selects = 0
        stmt = select(User).options(selectinload(User.orders)).order_by(User.id)
        users = session.scalars(stmt).all()
        print("selectinload:", selects, "selects")
        for u in users:
            print(f"  {u.name}: {u.credits} credits, {[o.item for o in u.orders]}")
# duplicate email rejected
# user 999: None
# credits >= 50: [('Ada', 100), ('Linus', 60)]
# user 1: ok
# user 2: not enough credits for chair
# user 3: ok
# grace has 30 credits and 0 orders
# lazy: 4 selects [2, 0, 1]
# selectinload: 2 selects
#   Ada: 35 credits, ['book', 'lamp']
#   Grace: 30 credits, []
#   Linus: 55 credits, ['pen']
```

Grace's checkout is the one to study. The desk cost 20 and she had 30, so the first `UPDATE` and the desk order went into the transaction. The chair's `UPDATE` matched no row (`rowcount == 0`, because the `WHERE credits >= 15` was false), `NotEnoughCredits` was raised inside `session.begin()`, and SQLAlchemy rolled back the whole block. She still has 30 credits and no orders.

The check itself happens in the database: `WHERE id = ? AND credits >= ?` and `SET credits = credits - ?` in a single statement. Reading the balance into Python, comparing, and writing it back would let two simultaneous checkouts both see 30 credits and both spend them.

## Mistakes that bite

- **Lazy loading in loops (the N+1 problem).** Iterating users and touching `u.orders` sends one query per user. Use `selectinload` (one extra query with `IN`) or `joinedload` (a `JOIN`) when you know you'll need the relation. In async code lazy loading isn't allowed at all, so you must choose.
- **Using objects after the session closes.** After the `with Session(...)` block ends, touching an unloaded attribute raises `DetachedInstanceError`. Load what you need inside the session, or convert to plain data (a Pydantic model or dict) before returning.
- **Not rolling back after an error.** When a flush fails (like the duplicate email), the session refuses further work until you call `rollback()`. The `with session.begin():` block does this for you.
- **Long-lived sessions.** A global session shared by a whole application accumulates objects, holds a transaction open and isn't thread-safe. Create a session per request or per unit of work, from one `sessionmaker`.
- **`expire_on_commit` surprises.** After `commit()`, loaded objects are expired, and reading an attribute queries the database again. In web handlers that return objects after committing, set `sessionmaker(..., expire_on_commit=False)`.
- **`create_all` as your migration tool.** It creates missing tables but never alters existing ones. Use Alembic for schema changes, and review the migrations it generates.
- **Building SQL with f-strings.** `text(f"... WHERE name = '{name}'")` is SQL injection. Use expressions, or `text("... WHERE name = :name")` with parameters.

## When to use it

Use SQLAlchemy when a Python application owns a relational database: web backends, internal services, ETL jobs that load and update rows. The ORM suits CRUD logic with relationships; Core suits reporting queries, bulk updates and anything where you want to see the SQL. You can mix them in the same session, as the example's `update()` call does.

For a quick script against one SQLite file, the standard `sqlite3` module is simpler. For analytics over large tables, the database's own SQL (or DuckDB, or pandas `read_sql`) is often clearer than mapping rows to objects.

## Alternatives

| Option | Choose it when |
| --- | --- |
| Django ORM | You're already in Django; it's integrated with admin, forms and migrations |
| SQLModel | FastAPI apps that want one class to be both the Pydantic model and the table |
| psycopg or asyncpg directly | PostgreSQL only, hand-written SQL, maximum control and speed |
| `sqlite3` (standard library) | Small tools and scripts on a local SQLite file, no dependency |
| Peewee or Pony | A smaller ORM with less to learn for simple applications |

## Check yourself

<details class="check">
<summary>Why does checkout subtract credits with an UPDATE ... WHERE credits >= price instead of reading user.credits and setting a new value?</summary>
<p>Doing the check and the subtraction in one statement is atomic in the database. Read-then-write in Python lets two concurrent checkouts both read the same balance and both spend it.</p>
</details>

<details class="check">
<summary>The lazy version ran 4 SELECTs for 3 users. Where did they come from, and what would 500 users cost?</summary>
<p>One SELECT for the users and one per user when u.orders was first touched. 500 users would be 501 queries; with selectinload it stays at 2.</p>
</details>

<details class="check">
<summary>A handler returns a User after its session block ends, and the caller reads user.orders. What happens?</summary>
<p>DetachedInstanceError: orders was never loaded and the object no longer has a session to load it with. Load the relation inside the session (selectinload) or return plain data.</p>
</details>

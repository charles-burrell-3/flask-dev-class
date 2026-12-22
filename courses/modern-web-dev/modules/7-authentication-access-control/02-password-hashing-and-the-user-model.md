| [← Previous: Lesson 01](01-sessions-and-cookies.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-registration-and-login.md) |
|:----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------:|

# Module 07: Authentication and Access Control
## Lesson 02: Password hashing and the `User` model

## What you'll learn

To log someone in, you need to know who they are, and that means storing something
about them, including a way to check their password. This is where many real
applications have gone badly wrong, and the people hurt were their users.

In this lesson you'll learn how to store passwords **safely**, and what "safely"
actually means. Then you'll add the `User` model, and tie the projects and tags you
already have to their owners with a migration. That migration has a catch, because
the database already has rows in it, and you'll have to decide what to do about them.

By the end of this lesson you'll be able to:

- Explain why a password must never be stored as it was typed
- Explain what hashing, salting and a "slow" hash are, and why each matters
- Hash a password and check a password with Werkzeug
- Add a `User` model with `set_password` and `check_password`
- Add owner columns (`user_id`) to existing tables
- Change a migration by hand to deal with rows that already exist
- Update the seed script to make two sample users

There's nothing new to install, because Werkzeug, the library Flask is built on, already
has what we need. Make sure you're on your `module-07` branch, and that your database
is up to date (`make upgrade`).

## Why not just store the password?

Imagine `users` had a `password` column holding exactly what people typed. Then one
day someone gets a copy of your database. It can happen through a bug, a stolen
laptop, a forgotten backup, or a mistake with `.gitignore` on a public repository.
Now the attacker has **every user's password**. And since most people use the same
password on several sites, they now have the keys to their email, their bank and more.
That's not a hypothetical. It happens, to large companies, every year.

The fix is that **you never store the password at all.** You store something that
lets you *check* a password, without being able to recover it. That something is a
**hash**.

### Hashing

A **hash function** takes any input and turns it into a fixed-size scramble of
characters, called a hash. It has two properties that matter here. The same input
always gives the same hash, and it's practically impossible to **go backwards**
from the hash to the input. So when someone registers, you hash their password and
store the hash. When they log in, you hash what they type, and see if it matches
the stored hash. You never need the real password again, and neither does anyone who
steals your database.

But that's not enough on its own, for two reasons.

**Problem 1: the same password gives the same hash.** If two users choose
`hunter2`, their hashes are identical. An attacker can then build a huge table of
common passwords and their hashes in advance, and look yours up. The fix is a **salt**:
a random string, different for every user, mixed in before hashing. Now two people with
the same password have completely different hashes, and a pre-built table is useless.
The salt isn't secret, and it's stored right next to the hash.

**Problem 2: ordinary hashes are too fast.** Functions like SHA-256 were designed to be
quick, and a computer can try billions of guesses a second. If an attacker steals your
database, they can simply try every common password against every hash. The fix is
to use a hash that's **deliberately slow**, and uses a lot of memory, so each guess costs
real time. A login that takes a tenth of a second isn't noticeable to a user, but it
makes a billion guesses impractical. Algorithms built for this have names such as
**scrypt**, **bcrypt** and **argon2**.

Your recipe is therefore: **a slow, salted hash, from a trusted library.** And the last
part is important. You never write your own, and you never use a plain fast hash for
passwords.

## Step 1: try it

Werkzeug has two functions that do all of this. Open a Python prompt in your project:

```
uv run python
```

```python
>>> from werkzeug.security import generate_password_hash, check_password_hash
>>> h = generate_password_hash("correct horse battery staple")
>>> h
'scrypt:32768:8:1$ZX8vGxoMeV01qQBP$3255dad23cf2...'
```

(Yours will be different. It's a long line, around 160 characters.) It's made of
three parts, separated by `$`:

- **`scrypt:32768:8:1`** is the method, and its settings (how much work it takes).
  Storing it means old hashes keep working, if the default changes later.
- **`ZX8vGxoMeV01qQBP`** is the **salt**, made up at random for this one password.
- The rest is the **hash**.

Now check it:

```python
>>> check_password_hash(h, "correct horse battery staple")
True
>>> check_password_hash(h, "Correct horse battery staple")
False
```

And make another hash of the *same* password:

```python
>>> h2 = generate_password_hash("correct horse battery staple")
>>> h == h2
False
>>> check_password_hash(h2, "correct horse battery staple")
True
```

Two different hashes for one password, and both check out. That's the salt at work.
`check_password_hash` reads the salt and settings from the stored text, repeats the
work on what you typed, and compares the results.

There's no `decrypt` function, and there can't be. That has a consequence for how
sites should behave. A site that can **email you your old password** is storing it
badly. A properly built "forgot password" feature lets you set a *new* one. Leave the
prompt with `exit()`.

## Step 2: the `User` model

Open `src/tasktrail/models.py`. Add these two imports at the top, with the others:

```python
from werkzeug.security import check_password_hash, generate_password_hash
```

Then add this model. Put it just above the `Project` class:

```python
class User(db.Model):
    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint("length(username) BETWEEN 1 AND 30", name="username_length"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True)
    username: Mapped[str] = mapped_column(String(30))
    password_hash: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    projects: Mapped[list["Project"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )
    tags: Mapped[list["Tag"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<User {self.id}: {self.username}>"
```

It's the `users` table you designed in Lesson 5.1, with `created_at` added, and a few
details worth a look:

- The column is called **`password_hash`**, not `password`. The name is a reminder to
  everyone who reads the code that no password is stored here.
- `email` is **`unique=True`**, so two accounts can't share one. We'll use the email to
  log in. The `username` is only for display.
- The column is 255 characters wide, because a Werkzeug hash is about 160, and we
  want room if the method changes.
- **`set_password` and `check_password`** are the *only* two places where the code
  deals with passwords. Everything else calls them. That makes them easy to find,
  and easy to review.
- `cascade="all, delete-orphan"` means that deleting a user deletes their projects and
  tags, the same idea as projects and tasks in Lesson 6.4.

## Step 3: give projects and tags an owner

Now we connect the existing models to their owners. In the **`Project`** model, add
this column below `description`, and the relationship below the `tasks` one:

```python
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
```

```python
    user: Mapped["User"] = relationship(back_populates="projects")
```

In the **`Tag`** model, add the same two things (with `back_populates="tags"` for the
relationship):

```python
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
```

```python
    user: Mapped["User"] = relationship(back_populates="tags")
```

There's one more change to `Tag`, which we promised in Lesson 6.5. A tag name used to
be unique across the whole table. Now each person has their own tags, so one user's
`urgent` mustn't clash with another's. Change the `name` column, and the table's
constraints, like this:

```python
    __table_args__ = (
        CheckConstraint("length(name) BETWEEN 1 AND 30", name="name_length"),
        UniqueConstraint("user_id", "name", name="uq_tags_user_id_name"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
```

The `name` column no longer says `unique=True`. The rule has moved to the new
`UniqueConstraint`, which says "no two rows with the same **pair** of user and name",
the `UNIQUE (user_id, name)` from Lesson 5.5. Add `UniqueConstraint` to your import
from `sqlalchemy`.

Tasks don't need an owner column. A task belongs to a project, and a project belongs
to a user, so a task's owner is reached *through* its project. Storing the owner in
two places would only invite them to disagree.

## Step 4: what about the rows that already exist?

Your database already has projects and tags. We're about to add a `user_id` to each
that **can't be empty**, and the existing rows don't have one. This is the problem you
met in Lesson 6.6 with `colour`, but here a simple default won't do, because the
right default depends on a real row in another table. There are three ways out:

| Option                   | What it does                                                                                 | The catch                                                                                       |
|--------------------------|----------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| Make the column optional | Existing rows get `NULL`                                                                     | Defeats the point. Projects with no owner mean someone's data is visible to no one, or everyone |
| Delete the existing rows | The migration starts clean                                                                   | Fine for sample data. **Destroys real people's data** on a real site                            |
| **Backfill**             | Create a placeholder owner, give every existing row to them, *then* make the column required | A little more work, but it never loses data                                                     |

Real data should never be thrown away by a migration, so we'll do the **backfill**,
in three steps inside one migration: add the column as optional, fill it in, and then
make it required. It also happens to be a nice example of why you read, and sometimes
edit, what Alembic generates.

## Step 5: generate the migration

Ask Alembic for a migration, as in Lesson 6.6:

```
uv run flask --app tasktrail db migrate -m "Add users, and owners for projects and tags"
```

Open the new file in `migrations/versions/`. Alembic will have written something that
creates `users`, adds `user_id` to `projects` and `tags` as **required** columns, and
changes the tag constraint. That last part is right, but the required columns are
exactly what would **fail** on the rows you have. So keep the top of the file (the
revision lines) as it is, and **replace the `upgrade()` and `downgrade()` functions
with these**:

```python
def upgrade():
    op.create_table('users',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('email', sa.String(length=120), nullable=False),
    sa.Column('username', sa.String(length=30), nullable=False),
    sa.Column('password_hash', sa.String(length=255), nullable=False),
    sa.Column('created_at', sa.DateTime(), server_default=sa.text('(CURRENT_TIMESTAMP)'), nullable=False),
    sa.CheckConstraint('length(username) BETWEEN 1 AND 30', name=op.f('ck_users_username_length')),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_users')),
    sa.UniqueConstraint('email', name=op.f('uq_users_email'))
    )

    # A placeholder owner for the rows that already exist. The "!" can never
    # match a real password hash, so nobody can log in as this user.
    op.execute(
        "INSERT INTO users (id, email, username, password_hash) "
        "VALUES (1, 'placeholder@example.com', 'placeholder', '!')"
    )

    # Projects: add the column as optional, fill it in, then make it required.
    with op.batch_alter_table('projects', schema=None) as batch_op:
        batch_op.add_column(sa.Column('user_id', sa.Integer(), nullable=True))
    op.execute("UPDATE projects SET user_id = 1")
    with op.batch_alter_table('projects', schema=None) as batch_op:
        batch_op.alter_column('user_id', existing_type=sa.Integer(), nullable=False)
        batch_op.create_foreign_key(
            op.f('fk_projects_user_id_users'), 'users', ['user_id'], ['id'],
            ondelete='CASCADE',
        )

    # Tags: the same three steps, and a new uniqueness rule.
    with op.batch_alter_table('tags', schema=None) as batch_op:
        batch_op.add_column(sa.Column('user_id', sa.Integer(), nullable=True))
    op.execute("UPDATE tags SET user_id = 1")
    with op.batch_alter_table('tags', schema=None) as batch_op:
        batch_op.alter_column('user_id', existing_type=sa.Integer(), nullable=False)
        batch_op.drop_constraint('uq_tags_name', type_='unique')
        batch_op.create_unique_constraint('uq_tags_user_id_name', ['user_id', 'name'])
        batch_op.create_foreign_key(
            op.f('fk_tags_user_id_users'), 'users', ['user_id'], ['id'],
            ondelete='CASCADE',
        )


def downgrade():
    with op.batch_alter_table('tags', schema=None) as batch_op:
        batch_op.drop_constraint('fk_tags_user_id_users', type_='foreignkey')
        batch_op.drop_constraint('uq_tags_user_id_name', type_='unique')
        batch_op.create_unique_constraint('uq_tags_name', ['name'])
        batch_op.drop_column('user_id')

    with op.batch_alter_table('projects', schema=None) as batch_op:
        batch_op.drop_constraint('fk_projects_user_id_users', type_='foreignkey')
        batch_op.drop_column('user_id')

    op.drop_table('users')
```

Read it through, piece by piece:

- **`create_table('users', ...)`** is the table, just as Alembic wrote it.
- **The `INSERT`** makes the placeholder user, with a password hash of `!`. That
  isn't a valid hash, so `check_password_hash` will never accept anything for this
  account. It exists to *own* the old rows, and no one can log in as it.
- Each table gets the **three-step** treatment. First `add_column(... nullable=True)`
  lets the column exist while the rows are still empty. Then an `UPDATE` gives every
  row the placeholder owner, with `op.execute(...)` running plain SQL. Then
  `alter_column(... nullable=False)` makes it required, now that nothing's empty.
- **`drop_constraint('uq_tags_name')`** removes the old "tag names are unique" rule,
  and `create_unique_constraint(...)` adds the per-user one. The old rule's name came
  from the naming convention we set up in Lesson 6.2. This is the sort of job that
  would have been miserable without names.
- **`downgrade()`** does it all in reverse, with children before parents.

Each `batch_alter_table` block asks SQLite to rebuild the table behind the scenes, as
we saw in Lesson 6.6. Two blocks per table is deliberate: the first has to finish (and
the `UPDATE` run) before the second makes the column required.

## Step 6: apply it

```
make upgrade
```

Then look at what happened, from outside:

```
sqlite3 instance/tasktrail.db "SELECT id, email, username, password_hash FROM users;"
sqlite3 instance/tasktrail.db "SELECT id, name, user_id FROM projects;"
```

You should see one user, the placeholder, with `!` as the password hash, and every
project owned by user `1`. Your rows are all still there. Then ask Alembic whether it's
happy:

```
uv run flask --app tasktrail db migrate -m "check"
```

It should say `No changes in schema detected`, and write no file. That means the
models and the database now agree. If it does write a file, read it, because it
describes a difference you haven't accounted for. Delete that file unless you
understand it and want it.

## Step 7: new seed data

The seed script needs real users now. Replace `src/tasktrail/seed.py` with this. It's
the same idea as before: the sample data comes from `sample_data.py`, but now it
belongs to a user, and there's a second user with a little data of her own, so we can
test one account against the other in later lessons:

```python
from datetime import date

from sqlalchemy import delete

from .models import Project, Tag, Task, User, db
from .sample_data import PROJECTS

# Development accounts only. These passwords are public, so never use anything
# like them on a real site.
SAMPLE_USERS = [
    {"email": "ada@example.com", "username": "ada", "password": "ada-password-1"},
    {"email": "grace@example.com", "username": "grace", "password": "grace-password-1"},
]

# Which tags each of ada's sample tasks gets, by title.
TAGS_BY_TASK = {
    "Finish Module 2": ["learning"],
    "Learn Jinja": ["learning", "urgent"],
    "Try Bootstrap": ["learning"],
    "Buy gifts": ["home", "urgent"],
    "Book travel": ["home"],
}


def _make_user(email, username, password):
    user = User(email=email, username=username)
    user.set_password(password)
    return user


def seed():
    """Empty the tables, and fill them with sample users and data."""
    # Deleting users cascades, in the database, to their projects, tags and tasks.
    db.session.execute(delete(User))

    ada = _make_user(**SAMPLE_USERS[0])
    grace = _make_user(**SAMPLE_USERS[1])
    db.session.add_all([ada, grace])

    # Ada's tags. "someday" isn't used by any task, which is useful for testing.
    ada_tags = {
        name: Tag(name=name, user=ada)
        for name in ("urgent", "home", "learning", "someday")
    }

    for item in PROJECTS:
        db.session.add(
            Project(
                name=item["name"],
                description=item["description"],
                user=ada,
                tasks=[
                    Task(
                        title=t["title"],
                        status=t["status"],
                        priority=t["priority"],
                        due_date=date.fromisoformat(t["due"]) if t.get("due") else None,
                        tags=[ada_tags[n] for n in TAGS_BY_TASK.get(t["title"], [])],
                    )
                    for t in item["tasks"]
                ],
            )
        )

    # Grace has her own project and her own tags, with names that overlap
    # with Ada's ("urgent"). That's allowed, because tags belong to a user.
    grace_garden = Tag(name="garden", user=grace)
    grace_urgent = Tag(name="urgent", user=grace)
    db.session.add(
        Project(
            name="Garden",
            description="Spring planting",
            user=grace,
            tasks=[
                Task(title="Order seeds", priority=1, due_date=date(2026, 12, 5),
                     tags=[grace_garden, grace_urgent]),
                Task(title="Build planter", status="in_progress",
                     due_date=date(2026, 12, 12), tags=[grace_garden]),
                Task(title="Buy gloves", status="done", priority=3,
                     due_date=date(2026, 11, 20), tags=[grace_garden]),
            ],
        )
    )

    db.session.commit()
```

Notice `user=ada` where we used to give nothing: an owner is now part of every project
and tag. Run it:

```
make seed
```

and check the result:

```
sqlite3 -header -column instance/tasktrail.db "SELECT u.username, COUNT(p.id) AS projects FROM users AS u LEFT JOIN projects AS p ON p.user_id = u.id GROUP BY u.id;"
```

You should see `ada` with three projects, and `grace` with one. The placeholder user is
gone, because the seed deleted every user first. The `INSERT` in the migration only
matters for a database that has real data in it, which yours doesn't any more.

## Step 8: a temporary patch

There's one loose end. The "New project" page still calls `add_project(name,
description)`, which doesn't know about owners, so saving a new project would now fail
with `NOT NULL constraint failed: projects.user_id`. We can't fix it properly until
people can log in (Lesson 7.5), so for now make the smallest change that keeps the app
working. In `store.py`, change `add_project`:

```python
def add_project(name, description):
    # TEMPORARY: until login exists (Lesson 7.5), every new project goes to user 1.
    project = Project(name=name, description=description, user_id=1)
    db.session.add(project)
    _save()
    return project
```

User 1 is `ada`, from the seed. The `TEMPORARY` comment is deliberate, and so is the
way it stands out. Code like this is the kind of thing that ends up in production, so
you'll remove it on purpose in Lesson 7.5. Check that you can still create, edit and
delete projects and tasks as before. At this point everyone still sees everything, as
nothing is scoped to a user yet.

## Try it

1. Hash a password in Python. Hash it twice, and compare the results. Check a right
   and a wrong password.
2. Add the `User` model, the owner columns and the new tag constraint.
3. Generate the migration, replace the two functions, and read the result. Can you say
   what each block does?
4. Apply it, and check `users` and `projects` in `sqlite3`.
5. Run `flask db migrate` again, and check that it reports no changes.
6. Update the seed script, run `make seed`, and check the counts per user.
7. Apply the temporary patch to `add_project`, and make sure the app still works.
8. Go back to the first migration to see why we edited this one. Delete the database,
   run `make upgrade` on an empty one, and check that it still works. (It should, as
   there are no rows to fill in.) Then run `make seed` again.
9. In `uv run flask --app tasktrail shell`, load ada with
   `db.session.scalars(select(User).where(User.username == "ada")).one()`, and try
   `ada.check_password("ada-password-1")` and a wrong password. Look at `ada.projects`
   and `ada.tags`.
10. Commit your work, including the new migration:

    ```
    git add .
    git commit -m "Add User model, owners for projects and tags, and sample users"
    ```

## If something goes wrong

| What you see                                                                       | What it probably means                                                  | What to do                                                                                                           |
|------------------------------------------------------------------------------------|-------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| `NameError: name 'generate_password_hash' is not defined`                          | A missing import                                                        | Add `from werkzeug.security import check_password_hash, generate_password_hash`                                      |
| `NameError: name 'UniqueConstraint' is not defined`                                | A missing import                                                        | Add `UniqueConstraint` to the import from `sqlalchemy`                                                               |
| `OperationalError: Cannot add a NOT NULL column with default value NULL`           | You applied the *generated* migration, not the edited one               | Roll it back if it was partly applied, or delete `instance/tasktrail.db`, fix the file, and run `make upgrade` again |
| `IntegrityError: NOT NULL constraint failed: projects.user_id` while using the app | `add_project` doesn't set an owner                                      | Apply the temporary patch to `add_project`                                                                           |
| `ValueError: No constraint named uq_tags_name` (or similar)                        | The name of the old rule is different in your database                  | Run `sqlite3 instance/tasktrail.db ".schema tags"` and use the name you see                                          |
| `ValueError: Constraint must have a name`                                          | A constraint without a name in a batch block                            | Check your models, and name everything, as in Lesson 6.2                                                             |
| `Target database is not up to date`                                                | There are migrations you haven't applied                                | Run `make upgrade`                                                                                                   |
| `db migrate` writes a file after the edited migration                              | A real difference remains, or Alembic is noisy about constraint details | Read it. If it only repeats what's already done, delete the file                                                     |
| `make seed` fails with `UNIQUE constraint failed: users.email`                     | The users weren't cleared                                               | Check `db.session.execute(delete(User))` is the first line of `seed()`                                               |
| `make seed` fails with `FOREIGN KEY constraint failed`                             | A project or tag has no `user=`                                         | Give every `Project` and `Tag` in the seed an owner                                                                  |
| `sqlalchemy.exc.InvalidRequestError: ... back_populates`                           | The `user`, `projects` and `tags` names don't match                     | `User.projects` pairs with `Project.user`, and `User.tags` pairs with `Tag.user`                                     |
| `check_password` returns `False` for the right password                            | You hashed a different string, or changed the hash column               | Re-run `make seed`, and check you're using the exact password from `SAMPLE_USERS`                                    |
| Hashing a password is slow                                                         | That's the idea. scrypt is deliberately slow                            | A tenth of a second per hash is normal. Seeding two users should still be quick                                      |

## Check yourself

- Why must a password never be stored as it was typed?
- What's a hash, and why can't you go backwards from one?
- What does a salt do? What does it protect against?
- Why use a slow hash like scrypt, and not SHA-256?
- Why is there no way to get a user's old password back?
- What do `set_password` and `check_password` do, and why are they the only two places
  that deal with passwords?
- Why doesn't `Task` have a `user_id` column?
- Why can't a new `NOT NULL` owner column simply be added to a table that has rows?
  What are the three ways out, and which did we choose?
- Why does the placeholder user have a password hash of `!`?

## What's next

Users exist, and their passwords are stored safely, but nobody can log in yet. In
Lesson 7.3 you'll build the **registration** and **login** pages, and use the
**Flask-Login** library to put "who's logged in" into the session you inspected in
Lesson 7.1.

| [← Previous: Lesson 01](01-sessions-and-cookies.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-registration-and-login.md) |
|:----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------:|

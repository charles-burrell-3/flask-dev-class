| [← Previous: Lesson 03](03-configuration-and-secrets.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:---------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 08: Application Architecture
## Lesson 04: Review and wrap-up

## What you'll learn

This module changed how TaskTrail is *built* and nothing about what it *does*. That's a
good thing to finish carefully, because a refactor that quietly breaks something is worse than none.
In this lesson you'll:

- Review what the new structure looks like, and why each piece is where it is
- Run a final checklist to prove nothing changed for users
- Open a pull request for `module-08` and merge it into `main`
- Clean up your branches

There's no new code. And there's no checkpoint tag for this module. The structure gets checked
for you at `checkpoint-09`, when the tests have to build apps with `create_app("testing")`.

## Your project now

Open your project folder. It should look roughly like this. (Yours may have extra files, and that's
fine. What matters is that these are all there.)

```
tasktrail/
├── .env                  <- your secrets (ignored by Git)
├── .env.example          <- the same names, no secrets (committed)
├── .gitignore
├── Makefile
├── pyproject.toml
├── uv.lock
├── migrations/
└── src/tasktrail/
    ├── __init__.py       <- the create_app() factory
    ├── config.py         <- Development / Testing / Production settings
    ├── extensions.py     <- csrf, migrate, login_manager
    ├── models.py         <- db and the four models
    ├── forms.py
    ├── store.py          <- the database functions
    ├── security.py       <- safe_next_url
    ├── seed.py
    ├── blueprints/
    │   ├── __init__.py
    │   ├── main.py       <- home, about
    │   ├── auth.py       <- register, login, logout
    │   ├── projects.py   <- /projects...
    │   └── tasks.py      <- /projects/<id>/tasks...
    ├── static/
    └── templates/
```

Notice the pattern. Every file has *one job*, and its name tells you the job. When you want to
change how logging in works, you open `auth.py`. When you want a new setting, you open `config.py`.
Nobody should have to scroll through 300 lines to find something.

## The big ideas, in five lines

1. **Blueprints** group related routes into their own files. A `url_prefix` goes in front of every
   route, and endpoint names become `blueprint.function`.
2. **The application factory**, `create_app()`, builds a new app on demand, so tests and
   deployments can each have their own.
3. **Extensions** are created empty in `extensions.py` (or `models.py` for `db`) and attached with
   `init_app` inside the factory.
4. **Config classes** hold the settings for each situation. The environment decides which one you get.
5. **Secrets live in the environment**, via `.env`, and never in Git. `.env.example` shows the names.

## The final checklist

Go through every item. Each one is quick, and together they prove the refactor worked.

**1. A clean start**

```
git status
```

It should say your working tree is clean, and `.env` should not be listed anywhere.

**2. The routes are the same**

```
uv run flask --app tasktrail routes --sort rule
```

Compare the **Rule** and **Methods** columns with the snapshot you took in Lesson 8.1. They should
match exactly. The only differences should be in the **Endpoint** column.

**3. Nothing private is open**

Run the route audit from Lesson 7.6 again. (In `flask shell`, `app` is already defined.)

```
uv run flask --app tasktrail shell
```

```python
>>> import re
>>> client = app.test_client()
>>> for rule in sorted(app.url_map.iter_rules(), key=lambda r: r.rule):
...     if "GET" in rule.methods and rule.endpoint != "static":
...         path = re.sub(r"<[^>]+>", "1", rule.rule)
...         response = client.get(path)
...         print(response.status_code, path, response.headers.get("Location", ""))
```

You should see `200` for `/`, `/about`, `/login` and `/register`, and a `302` to
`/login?next=...` for everything else.

**4. Users still can't see each other's data**

Log in as `ada`, and try to open one of `grace`'s projects by typing its address. You should get
your 404 page. Then do the same as `grace`, with one of `ada`'s.

**5. The whole app works, by hand**

Log in, then: create a project, edit it, add a task, edit it, complete it, delete the task, delete
the project, and log out. Press **Cancel** on a couple of forms. Visit `/nope` for the 404 page.

**6. The tools still work**

```
make seed
make check
```

**7. The secret is safe**

```
git check-ignore -v .env
git log -p -S"SECRET_KEY=" --oneline
```

The first should print a `.gitignore` match. The second should show only `.env.example`
(with nothing after the `=`), and *never* your real key. If your real key appears, go back to
Lesson 8.3 and follow the steps for rotating it.

If something on the list fails, don't open the PR. Fix it first, using the troubleshooting tables
in 8.1 to 8.3.

## Open the pull request

Your work is on the `module-08` branch. As in earlier modules, `main` is protected, so it
has to go in through a pull request.

First, push the branch:

```
git push -u origin module-08
```

Git prints a link in its output that starts with `https://github.com/` and mentions
"Create a pull request". Open it. (If you missed it, go to your repository on GitHub, and click
the **Compare & pull request** button, which GitHub shows after a push.)

Fill in the form:

- **Title:** `Restructure the app: blueprints, factory and config`
- **Description:** a few lines for your future self, for instance:

  ```
  Moves the routes into four blueprints, wraps setup in create_app(),
  and moves settings into config classes and a .env file.
  No behaviour changes: routes compared before and after, route audit
  and ownership checks re-run.
  ```

Before you click anything else, look at the **Files changed** tab. This is the same check as
`git status`, but on the page that's about to become public. Look for two things: that there are
no `.env` files, and that you recognise every change. Then create the pull request.

## Merge it

`main` has a ruleset, so you can only merge through the pull request. On the PR page, click
**Merge pull request**, and then **Confirm merge**. (You don't need an approval, because the
ruleset asks for zero.) Use the same merge option you used for Module 7, so your history stays
consistent. Then click **Delete branch** when GitHub offers it.

## Tidy up your computer

Your local `main` doesn't have the merge yet. Fetch it, and remove the finished branch:

```
git switch main
git pull
git branch -d module-08
```

If Git says the branch "is not fully merged", and you used GitHub's *squash* merge, that's expected,
because squashing rewrites the commits. Check that the PR is merged on GitHub, and then use
`git branch -D module-08` (capital D) to force it.

Then check that `main` has everything. Run `make run`, and click around once more. A
new clone of your repo wouldn't have your `.env`, so notice what you'd have to do: copy
`.env.example` to `.env` and fill in the `SECRET_KEY`. Anyone who clones TaskTrail, including future
you, follows those same two steps.

## Try it

1. Run the whole checklist, and note anything that surprised you.
2. Open the PR and read the **Files changed** tab before merging.
3. Merge, pull, and delete the branch.
4. Ask yourself: if you had to add an "Archive" feature to projects, which file would you open? Which
   file would you open to add a setting for how many items to show per page?
5. In a scratch folder, clone your public repo, and follow only the steps in your README. Does it
   run? What's missing? (You'll probably find something worth adding to the README.)

## If something goes wrong

| What you see                                       | What it probably means                                      | What to do                                                                                       |
|----------------------------------------------------|-------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| The route table differs from the snapshot          | A URL changed during the move                               | Compare the two line by line; fix the `@bp.route(...)` or `url_prefix` that differs              |
| Audit shows `200` for a private page               | A `@login_required` was lost                                | Put it directly under the `@bp.route` line of that function                                      |
| Audit shows `404` or `500` where there was a `302` | A route needs an id that `1` doesn't match, or a real error | Run the app, visit the path, and read the error page or terminal output                          |
| `git push` is rejected                             | The branch name is wrong, or you're not signed in to GitHub | Check `git branch`, and re-run the sign-in steps from Module 1                                   |
| No "Compare & pull request" button                 | The branch wasn't pushed, or you're on the wrong repo page  | Push it, then use the **Pull requests** tab, **New pull request**                                |
| The PR says there are conflicts                    | `main` changed on GitHub since you branched                 | Ask yourself what changed. Run `git pull origin main` on your branch, resolve it, and push again |
| **Merge pull request** is greyed out               | A ruleset requirement isn't met                             | Read the message on the PR; it names what's missing                                              |
| `.env` appears in **Files changed**                | It was committed                                            | Don't merge. Run `git rm --cached .env`, commit, push, and rotate the key (Lesson 8.3)           |
| `git branch -d` says "not fully merged"            | You used a squash merge                                     | Confirm on GitHub, then use `git branch -D`                                                      |
| `make run` fails on `main` after pulling           | Your `.env` is missing, or a dependency is out of date      | Check `.env` exists; run `uv sync`                                                               |
| A fresh clone won't start                          | No `.env` yet                                               | `cp .env.example .env` (or `Copy-Item .env.example .env`), then fill in `SECRET_KEY`             |

## Live demo

Be ready to walk your instructor through a 3–5 minute live demo of your
Module 8 work:

1. Run `uv run flask --app tasktrail routes` and point out the blueprint-prefixed
   endpoints (`main.*`, `auth.*`, `projects.*`, `tasks.*`).
2. Start TaskTrail with `make run` and click through login, projects, and tasks
   to confirm behavior is unchanged after the refactor.
3. Open `src/tasktrail/__init__.py` (`create_app()`), `config.py`, and
   `.env.example`, and run `git ls-files .env` to prove `.env` and real secrets
   are not tracked in Git.
4. Explain in your own words why an application factory (`create_app()`) is
   necessary before writing automated tests.

## Written review

Create the `docs/` folder if you don't already have one, then copy the template
below into `docs/module-8-review.txt` and write your own answers under each
question:

```text
# Module 8 Review

Lesson 01: Blueprints
- What is a blueprint? Why does a larger app need them?
  Answer:

- What does `url_prefix` do? What happens if you write `"/"` instead of `""` for the list?
  Answer:

- What's an endpoint? How does a blueprint change its name?
  Answer:

- Why did we move `projects` and `tasks` together?
  Answer:

- Which line, outside any `url_for`, also had to change for logins to work?
  Answer:

- Why do the blueprint files use `..forms` and not `.forms`?
  Answer:

- Why must blueprints never import `app`?
  Answer:

- How did you prove the refactor didn't change your URLs?
  Answer:

- Why is moving code a risky moment for `@login_required` and ownership checks?
  Answer:


Lesson 02: The application factory
- What is an application factory? What does `create_app` return?
  Answer:

- Why can't a test comfortably use a single global `app`?
  Answer:

- What's the difference between creating an extension and calling `init_app`?
  Answer:

- Why do extensions live in `extensions.py` and not `__init__.py`?
  Answer:

- What is a circular import? How did the file layout avoid one?
  Answer:

- How does `flask --app tasktrail` find your app without a variable called `app`?
  Answer:

- When do you need `with app.app_context():`?
  Answer:

- How did you prove two apps are independent?
  Answer:


Lesson 03: Configuration and secrets
- Why must secrets never be committed, especially in a public repo?
  Answer:

- What's an environment variable? How does Python read one?
  Answer:

- What does `load_dotenv()` do? Which wins when a variable is in both the file and the environment?
  Answer:

- What's the difference between `.env` and `.env.example`? Which is committed?
  Answer:

- Why does `SECRET_KEY` have no default value?
  Answer:

- What does `from_object` copy into `app.config`?
  Answer:

- What happens to logged-in users when you change `SECRET_KEY`?
  Answer:

- If a real secret reaches your public repo, what's the *first* thing you do, and why isn't deleting it enough?
  Answer:
```

When you've answered every question, commit and push `docs/module-8-review.txt`
to GitHub (include it in your module pull request, or open a short pull request
if you've already merged):

```
git add docs/module-8-review.txt
git commit -m "Add Module 8 written review answers"
git push
```

Once it is on `main`, open `docs/module-8-review.txt` on GitHub (for
example, `https://github.com/<your-username>/tasktrail/blob/main/docs/module-8-review.txt`)
and send that link to your instructor.

## Check yourself

- Why does the PR check include reading the **Files changed** tab?
- What would a new teammate need to do to run TaskTrail after cloning it?

## What's next

TaskTrail now has a shape that's easy to test. In **Module 9** you'll write automated tests with
`pytest`, using `create_app("testing")` to get a fresh app and an in-memory database for every test,
and you'll turn the manual checks from this module (the route audit and the ownership checks) into
tests that run themselves. You'll add `pytest` as a development dependency, and finish with
`checkpoint-09`.

| [← Previous: Lesson 03](03-configuration-and-secrets.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:---------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

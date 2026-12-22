| [← Previous: Lesson 04](04-undoing-mistakes-and-exploring-history.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-review.md) |
|:----------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 01: Git and GitHub
## Lesson 05: Keeping a changelog

### What you'll learn

`git log` records every commit you make, including typos, small fixes, and
work in progress. That's great for debugging, but noisy when someone just
wants to know **"what changed between `checkpoint-01` and `checkpoint-02`?"**

A **changelog** (`CHANGELOG.md`) solves that. It's a short, human-readable
file at the root of your repository that summarizes the meaningful changes for
each **tag** (release or checkpoint). From this lesson onward, every time you
tag a checkpoint, you'll add a summary to `CHANGELOG.md`, push it to GitHub,
and attach a short summary message to the tag itself.

By the end of this lesson you'll be able to:

- Explain the difference between `git log` and a `CHANGELOG.md`
- Create a `CHANGELOG.md` structured by tag and change type
- Use `git log` to review what changed since the previous tag
- Create an **annotated tag** with a summary message (`git tag -a`) and push
  both the changelog and the tag to GitHub

### Why keep a changelog?

Compare two ways of finding out what changed in a release:

| Source         | Audience                | What it contains                                           |
|----------------|-------------------------|------------------------------------------------------------|
| `git log`      | Developers debugging    | Every individual commit, merge, revert, and typo fix       |
| `CHANGELOG.md` | Humans (and future you) | A curated, grouped summary of notable changes for each tag |

A good changelog follows the convention popularised by
[Keep a Changelog](https://keepachangelog.com/):

- **Newest tag at the top**, so the most recent changes are the first thing
  anyone sees.
- **One section per tag**, with the tag name and date (`YYYY-MM-DD`).
- **Changes grouped by kind**, using only the headings that apply:
  - `### Added` — new features, files, or capabilities
  - `### Changed` — changes to existing behaviour or structure
  - `### Fixed` — bug fixes
  - `### Removed` — features or files removed

### Create `CHANGELOG.md`

Start a new branch from an up-to-date `main`:

```
git switch main
git pull
git switch -c add-changelog
```

Create a file named `CHANGELOG.md` at the root of your `tasktrail` folder:

```markdown
# Changelog

All notable changes to TaskTrail are summarized in this file, grouped by tag.

## [Unreleased]

- Initial repository setup, GitHub remote, and `main` branch ruleset
```

The `## [Unreleased]` section is a handy scratchpad for changes on `main`
that haven't been tagged yet. Right before you create a tag, you move those
notes under a heading named after the tag (for example,
`## [checkpoint-01] - 2026-08-01`).

### Review commits before writing a summary

When you're ready to summarize a module's work, ask Git to list every commit
since the previous tag:

```
git log --oneline
```

Once you have a previous tag (from Module 2 onward), narrow the list to only
the commits since that tag:

```
git log checkpoint-01..HEAD --oneline
```

Don't copy every commit line by line. Group related commits into a few clear
bullet points that describe **what the project can do now** (or what was fixed
or changed).

### Commit and merge `CHANGELOG.md`

Because `main` is protected by your ruleset from Lesson 1.3, you always update
`CHANGELOG.md` **on your branch before merging your pull request**, never
directly on `main`:

```
git add CHANGELOG.md
git commit -m "Add CHANGELOG.md for tracking tag summaries"
git push -u origin add-changelog
gh pr create --fill
```

Review the pull request on GitHub, merge it, and bring `main` up to date:

```
git switch main
git pull
git branch -d add-changelog
```

### Lightweight tags vs. annotated tags

Git has two kinds of tags:

- **Lightweight tag** (`git tag checkpoint-01`): just a name pointing at a
  commit.
- **Annotated tag** (`git tag -a checkpoint-01 -m "Summary..."`): stores the
  tagger's name, date, and a summary message right inside Git's history, which
  GitHub also displays on the **Tags** page.

For every checkpoint in this course, use an **annotated tag** so the summary
lives both in `CHANGELOG.md` and on the tag itself:

```
git tag -a <tag-name> -m "<one-line summary of changes>"
git push origin <tag-name>
```

You can inspect any annotated tag's message later with:

```
git show <tag-name> --no-patch
```

(You don't need to create a tag yet — you'll record your first real
`CHANGELOG.md` entry and push `checkpoint-01` in Lesson 1.6.)

### The tagging routine for the rest of the course

Whenever a lesson asks you to tag a checkpoint, follow this same four-step
sequence:

1. **Review your changes** since the previous tag with
   `git log <previous-tag>..HEAD --oneline`.
2. **Update `CHANGELOG.md`** on your working branch with a new
   `## [<tag>] - YYYY-MM-DD` section summarizing the relevant changes, then
   commit and push it (and merge your pull request if you are tagging `main`).
3. **Create an annotated tag** on the merged commit with
   `git tag -a <tag> -m "<summary>"`.
4. **Push the tag** to GitHub with `git push origin <tag>`.

### If something goes wrong

| What you see                                             | What it probably means                                      | What to do                                                                                               |
|----------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| `git push` rejected when trying to update `CHANGELOG.md` | You committed directly on `main`, which is protected        | Move the commit to a branch (`git switch -c update-changelog`), push the branch, and open a pull request |
| `git log <tag>..HEAD` says `unknown revision`            | That tag doesn't exist locally yet, or the name is misspelt | Run `git tag` to list your tags, or `git fetch --tags` to pull tags from GitHub                          |
| `git tag -a` opens a text editor                         | You left off `-m "..."`                                     | Close the editor without saving (in Vim: `Esc`, `:q!`, `Enter`) and rerun with `-m "<summary>"`          |
| Tag doesn't show up on GitHub after `git push`           | `git push` sends commits, not tags                          | Push the tag explicitly with `git push origin <tag-name>`                                                |

### Check yourself

- Why keep a `CHANGELOG.md` when `git log` already exists?
- Why must `CHANGELOG.md` be committed on your branch *before* merging and
  tagging `main`?
- What's the difference between `git tag checkpoint-01` and
  `git tag -a checkpoint-01 -m "..."`?
- Which command pushes a tag to GitHub?

### What's next

You now have the full Git workflow, including how to summarize each milestone
in `CHANGELOG.md` and on the tag itself. In Lesson 1.6 you'll run the Module 1
checks, add your `checkpoint-01` entry to `CHANGELOG.md`, and push your first
tag to GitHub.

| [← Previous: Lesson 04](04-undoing-mistakes-and-exploring-history.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-review.md) |
|:----------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

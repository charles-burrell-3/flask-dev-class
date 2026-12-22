| [← Previous: Lesson 02](02-github-sharing-and-backing-up-your-work.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-undoing-mistakes-and-exploring-history.md) |
|:-----------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------------------:|

# Module 01: Git and GitHub
## Lesson 03: Protecting `main` and working through pull requests

### What you'll learn

Right now, nothing stops you from committing straight to `main` and pushing
it. That's fine when you're starting out, but it's a bad habit, and on real
teams it's usually not allowed. The usual rule is: **`main` only changes
through a pull request that someone has reviewed.** That way, every change
gets a second look before it goes in, there's a record of why it happened,
and no one can break `main` with a rushed push.

In this lesson you'll turn that rule on for your own repository, so GitHub
enforces it for you. Then you'll prove it works.

By the end of this lesson you'll be able to:

- Set up a GitHub **ruleset** that protects `main`
- Explain why direct commits to `main` are blocked
- Make a change through a branch and a pull request, and review it yourself
- Merge it and bring your computer up to date

### Why bother, when it's just you?

It might feel silly to review your own work. But the habit matters:

- Reading your changes in a pull request, away from your editor, is
  surprisingly good at catching leftovers and mistakes.
- Your history becomes a tidy list of finished, explained changes.
- It's exactly how you'll work on a team, so you'll already know how.
- If something does go wrong, `main` is always in a known-good state.

One honest limit: GitHub doesn't let you *approve* your own pull request. On
a team, you'd require at least one teammate's approval. Working alone, we'll
require the pull request itself, and you'll do the review yourself, properly,
by reading the **Files changed** tab and ticking off a checklist. If you ever
work with a friend on a project, you can raise the number of required
approvals to 1 in the settings below.

### Turn on protection

You'll make a **ruleset**. Do this in your browser.

1. Open your repository on GitHub (`gh repo view --web`).
2. Click **Settings** (you may need to open the "..." menu to find it).
3. In the left sidebar, under **Code and automation**, click **Rules**, then
   **Rulesets**.
4. Click **New ruleset**, then **New branch ruleset**.
5. Name it `Protect main`.
6. Set **Enforcement status** to **Active**.
7. Leave the **Bypass list** empty. This is important. It means the rules
   apply to you, too, even though you own the repository.
8. Under **Target branches**, click **Add target**, then choose **Include
   default branch**. That's `main`.
9. Under **Rules**, tick these:
   - **Restrict deletions**, so `main` can't be deleted.
   - **Require a pull request before merging**. When it expands, leave
     **Required approvals** at `0` (see the note above).
   - **Block force pushes**, so history on `main` can't be rewritten.
10. Click **Create**.

(GitHub moves things around now and then. If a label is slightly different,
look for the closest match. The three rules above are what matter.)

While you're in the repository settings, there's one more handy option. Click
**General**, scroll to **Pull Requests**, and tick **Automatically delete
head branches**. After you merge a pull request, GitHub then tidies up the
branch for you.

### Prove it works

A rule you haven't tested is a rule you're only hoping works. Let's try to
break it. On `main`, make a deliberately forbidden commit:

```
git switch main
echo "test" > blocked.txt
git add blocked.txt
git commit -m "Try to commit directly to main"
git push
```

(On Windows PowerShell, `echo "test" > blocked.txt` works too.)

You should see the push **rejected**, with a message mentioning "protected
branch" or "Changes must be made through a pull request." That's the rule
doing its job. Now clean up, so that commit doesn't hang around on your
computer. Undo the last commit, keeping nothing:

```
git reset --hard HEAD~1
```

This is one of the rare moments where `reset --hard` is safe, because the
commit was never pushed and we want it gone. In Lesson 1.4, you'll learn
the safe way to undo commits that *have* been shared. Run `git status` to
check things are clean, and `ls` to check `blocked.txt` is gone.

### The pull request loop, for real

Now do it the right way. This is the loop you'll use for every change from
here on, so it's worth learning carefully.

1. **Start from an up-to-date `main`, and make a branch:**

   ```
   git switch main
   git pull
   git switch -c add-readme
   ```

2. **Make your change.** Create a file named `README.md`:

   ```
   # TaskTrail

   A web app for organizing projects and tasks, built while learning web
   development with Python.
   ```

3. **Commit and push the branch:**

   ```
   git add README.md
   git commit -m "Add a README"
   git push -u origin add-readme
   ```

4. **Open the pull request:**

   ```
   gh pr create --fill
   ```

   `--fill` uses your commit message for the title. It prints the PR's
   address.

5. **Review it.** Open it in your browser (`gh pr view --web`) and click the
   **Files changed** tab. Read every line as if a colleague had sent it to
   you, and go through this short checklist:
   - Does it do what the title says, and nothing more?
   - Is there any leftover test code, debug printing or stray file?
   - Is there anything private in there: a password, a key, a `.env`?
   - Would the commit message make sense in six months?

   If you spot a problem, fix it on your branch, commit, and push again. The
   pull request updates by itself.

6. **Merge it.** When it passes your own review, click **Merge pull
   request**, then **Confirm merge**.

7. **Bring the result back to your computer:**

   ```
   git switch main
   git pull
   ```

   Your README is now on `main`. If you didn't tick the automatic-deletion
   option, tidy up with `git branch -d add-readme`.

That loop (update `main`, branch, commit, push, pull request, review, merge,
pull) is the rhythm for the rest of the course. From now on, whenever the
course says "commit your work", it means on a branch, followed by a pull
request when the module is done.

### If something goes wrong

| What you see                                                                        | What it probably means                                                          | What to do                                                                                                                                                                     |
|-------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| You can't find **Rules** in the settings, or the ruleset page says it's unavailable | Rulesets aren't available for a private repository on a free account            | Make the repository public: **Settings**, scroll to the **Danger Zone**, **Change visibility**. Check that nothing private is in it first                                      |
| The direct push to `main` **wasn't** rejected                                       | The ruleset isn't active, the target isn't `main`, or you're in the bypass list | Open the ruleset and check: Enforcement is **Active**, the target is the default branch, the bypass list is empty, and **Require a pull request** is ticked                    |
| `git push` is rejected and you didn't mean to push to `main`                        | You committed on `main` by accident                                             | Run `git branch my-work` to save your commit on a new branch, push that (`git push -u origin my-work`), and open a pull request from it. Then ask for help getting `main` tidy |
| `gh pr create` says there are no commits to compare                                 | You're on `main`, or the branch has no new commits                              | Run `git branch` to check you're on `add-readme`, and make sure you've committed                                                                                               |
| The merge button is greyed out and says approval is required                        | Required approvals is set above 0                                               | Edit the ruleset and set **Required approvals** to 0                                                                                                                           |
| The PR shows a "conflict" notice                                                    | The branches changed the same lines                                             | Close the PR and ask for help. This shouldn't happen if you followed the steps                                                                                                 |
| `git reset --hard HEAD~1` says "ambiguous argument"                                 | There's only one commit on this branch, or you're not where you think           | Run `git log --oneline` first, and ask for help before resetting anything                                                                                                      |

### Check yourself

- Did your direct push to `main` get rejected, and can you say why?
- Is your bypass list empty, and do you know why that matters?
- Did you review your README pull request on the **Files changed** tab
  before merging?
- Does `main` on your computer match `main` on GitHub after `git pull`?
- Can you explain why we require a pull request even when approvals are set
  to 0?

| [← Previous: Lesson 02](02-github-sharing-and-backing-up-your-work.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-undoing-mistakes-and-exploring-history.md) |
|:-----------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------------------:|

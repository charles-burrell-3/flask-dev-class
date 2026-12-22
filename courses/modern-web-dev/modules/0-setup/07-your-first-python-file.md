| [← Previous: Lesson 06](06-meet-uv.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 08 →](08-simple-shell-scripts.md) |
|:---------------------------------------|:------------------------------:|:------------------------------------------------:|------------------------------------------------:|

# Module 00: Getting Set Up
## Lesson 07: Your first Python file

### What you'll learn

After a lot of setup, it's time to write some code! This lesson should feel
ordinary: you write a file, you save it, you run it. It also gives you a
quick way to check that everything you installed works together, and a
chance to find out how comfortable you are with the Python basics this
course assumes.

By the end you'll be able to:

- Create, save and run a Python file from VS Code
- Keep your notes in your project folder
- Confirm that Python works on your machine

### Write and run a file

1. In VS Code, with your `tasktrail` folder open, create a new file named
   `hello.py`.
2. Type this, using your own name:

```python
def main():
    print("Hello, my name is Ada")


if __name__ == "__main__":
    main()

```

3. Save the file. In the VS Code terminal, run:

   ```
   uv run hello.py
   ```

You should see your greeting printed. That's your first program.

Next, check which Python VS Code is using. Press `Command` + `Shift` + `P`
(macOS) or `Ctrl` + `Shift` + `P` (Windows), type **Python: Select
Interpreter**, and choose the one that's inside `.venv`. This makes sure
the editor and your terminal agree on which Python to use.

### Save your notes

Your notes from earlier lessons are your first real project files. Inside
`tasktrail/notes/`, create:

- `goals.md`, with what you wrote down in lesson 0.1
- `setup-notes.md`, with the versions you recorded in lessons 0.4 to 0.6

Keeping everything for a project in one folder makes it easy to find, move
and, starting in Module 1, track.

### A quick warm-up

Here are four small programs. They confirm that Python works, and they show
you how comfortable you are with the basics. There's no pressure. They're
for you to learn the basics of Python. If you are not familiar with python, try
Googling how to do each one of these tasks and see if you notice any patterns emerging.

1. **Greeter:** ask for a name with `input()`, then print a greeting that
   uses it.
2. **Counter:** use a loop to print the numbers 1 to 10.
3. **Bigger:** write a function that takes two numbers and returns the
   larger one, then print the result of calling it.
4. **Dictionary:** make a small dictionary, for example of a person's name,
   age and city, and print each key with its value.

Put each one in its own file, such as `greeter.py`, and run it with
`uv run <file>`.

**How do I know if I got it right?** Here's what you should see:

- The greeter prints something like `Hello, Ada` after you type a name.
- The counter prints ten lines, `1` through `10`.
- Bigger prints the larger of the two numbers you chose.
- The dictionary program prints one line for each key, such as
  `name: Ada`.

If you got stuck on more than one of these, that's useful information. It
means it's worth reviewing some Python basics before going further. The
rest of the course assumes you're comfortable with functions, loops,
lists and dictionaries, and a short refresher now will save frustration
later.

### If something goes wrong

| What you see                                    | What it probably means                                    | What to do                                                                   |
|-------------------------------------------------|-----------------------------------------------------------|------------------------------------------------------------------------------|
| `can't open file ... No such file or directory` | You're in the wrong folder, or the filename is misspelled | Run `pwd` and `ls`, and make sure `hello.py` is listed                       |
| `SyntaxError`                                   | A typo, often a missing quote or bracket                  | Read the line number in the message and look carefully at that line          |
| `NameError`                                     | You used a name Python doesn't know, often a typo         | Check the spelling against where you created the name                        |
| `IndentationError`                              | The spaces at the start of a line are off                 | Lines inside a loop or function must be indented consistently                |
| VS Code doesn't list the `.venv` interpreter    | The project hasn't created its environment yet            | Run `uv run hello.py` once in the terminal, then reopen the interpreter list |

### Check yourself

- Does `uv run hello.py` print your greeting?
- Are `goals.md` and `setup-notes.md` inside `tasktrail/notes/`?
- Did the four warm-ups run and print what you expected?

| [← Previous: Lesson 06](06-meet-uv.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 08 →](08-simple-shell-scripts.md) |
|:---------------------------------------|:------------------------------:|:------------------------------------------------:|------------------------------------------------:|

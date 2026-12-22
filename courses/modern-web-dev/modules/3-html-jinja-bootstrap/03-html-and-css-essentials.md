| [← Previous: Lesson 02](02-template-inheritance.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-styling-with-bootstrap.md) |
|:----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------:|

# Module 03: Jinja Templates, HTML/CSS and Bootstrap
## Lesson 03: HTML and CSS essentials

### What you'll learn

Jinja builds pages, but the pages themselves are written in HTML and CSS.
This lesson is a quick tour of the parts you need. You don't need to be an
expert. You need to be able to read what's in front of you and change it.

By the end of this lesson you'll be able to:

- Name the common HTML elements and use semantic ones
- Explain the box model
- Use the browser's developer tools to see and change a page
- Write a few CSS rules

### HTML in two minutes

**HTML** describes the *content and structure* of a page using **elements**,
written as tags:

```html
<p class="intro">Hello, <strong>world</strong>!</p>
```

- `<p>` is the opening tag, `</p>` is the closing tag, and everything
  between is the content.
- `class="intro"` is an **attribute**. Attributes add information to an
  element. `class` and `id` are the ones you'll see most.
- Elements nest inside each other, like boxes inside boxes.

Elements you'll use constantly:

| Element                   | Use                                           |
|---------------------------|-----------------------------------------------|
| `h1` to `h6`              | Headings. One `h1` per page                   |
| `p`                       | A paragraph                                   |
| `a href="..."`            | A link                                        |
| `ul`, `ol`, `li`          | Bullet lists, numbered lists, and their items |
| `div`                     | A generic box, for grouping                   |
| `span`                    | A generic piece of text inside a line         |
| `img src="..." alt="..."` | An image (always write the `alt` text)        |
| `table`, `tr`, `th`, `td` | A table                                       |
| `form`, `input`, `button` | Forms (Module 4)                              |

### Semantic HTML

You can build a whole page from `div`s, but it's better to use elements
that say what they *are*:

| Element   | Meaning                            |
|-----------|------------------------------------|
| `header`  | Introductory content at the top    |
| `nav`     | A group of navigation links        |
| `main`    | The main content (once per page)   |
| `section` | A themed section of content        |
| `article` | A self-contained item, like a card |
| `footer`  | Closing content                    |

These help screen readers and search engines understand your page, and they
make your code easier to read. Our `base.html` already uses `nav`, `main`
and `footer`.

### The browser is your best teacher

Open any page of your app, right-click an element, and choose **Inspect**
(or press `F12`). The **Elements** tab shows the page's HTML, and a
**Styles** panel shows its CSS. Try this:

1. Click on the heading in the Elements tab and press `Delete`. It
   vanishes (until you reload).
2. Double-click some text and type something else.
3. In the Styles panel, click next to `color` and change it.

None of that changes your files. It only changes what *you* see. It's a
safe way to experiment, and developers use it all day to find out why
something looks the way it does.

### CSS in two minutes

**CSS** describes how elements *look*. A CSS rule has a **selector** (which
elements) and **declarations** (what to change):

```css
h1 {
  color: darkslateblue;
}

.task-done {
  text-decoration: line-through;
  color: gray;
}
```

- `h1` selects every `h1`.
- `.task-done` selects every element with `class="task-done"`. The dot
  means "class".
- `#main` would select the element with `id="main"`.

Where does CSS live? In a file in your `static` folder. Create
`src/tasktrail/static/style.css` and put that `.task-done` rule in it:

```css
.task-done {
  text-decoration: line-through;
  color: gray;
}
```

Then link it from the `<head>` of `base.html`, just below the `<title>`
line:

```html
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{% block title %}TaskTrail{% endblock %}</title>
  <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
```

Flask serves everything in `static/` for you, and `url_for('static', ...)`
builds the right address.

Now let's use the class. Strike through the finished tasks. The markup for a
single task lives in the `task_item` macro you wrote in the last lesson, so
that's the one place to change. Open `templates/_macros.html` and add the
`class` attribute to the `<p>` tag, so the macro looks like this:

```html
{% macro task_item(task) %}
  <p class="{{ 'task-done' if task.status == 'done' else '' }}">
    {{ task.title }}
    <small>({{ task.status|replace("_", " ") }}, priority {{ task.priority }},
    due {{ task.due }})</small>
  </p>
{% endmacro %}
```

That one-line `if` expression inside `{{ }}` gives the paragraph the class
`task-done` when the task's status is `done`, and no class at all otherwise.
Reload a project page, such as `/projects/1`, and the finished tasks are
struck through and grey. Because every project page uses the macro, you only
had to change it in one place.

### The box model

Here's the idea that unlocks CSS layout: **every element is a box.** Each
box has four layers, from inside out:

1. **Content**: the text or image itself
2. **Padding**: space between the content and the border
3. **Border**: a line around the padding
4. **Margin**: space outside the border, between this box and its neighbors

You can see this in the developer tools. Inspect an element and look at the
coloured diagram in the Styles or Computed panel. It shows its content,
padding, border and margin, with the sizes. When something is too close to,
or too far from, its neighbor, the answer is nearly always padding or
margin. Try adding this to `style.css` and see what changes:

```css
main {
  max-width: 50rem;
  margin: 0 auto;
  padding: 1rem;
}
```

`margin: 0 auto` centers a box horizontally, which is the classic way to
center a page.

### Responsive design in one idea

Your page will be viewed on a wide monitor and a narrow phone. A
**responsive** page rearranges itself to fit. We included this line in the
`<head>`, which tells phones to use their real width:

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

You can test responsiveness without a phone. Open the developer tools and
click the **device toolbar** button (it looks like a phone and tablet), or
simply drag the window narrower. In the next lesson, Bootstrap will do most
of the responsive work for you.

### Try it

1. Create `static/style.css` and link it from `base.html`.
2. Add the `.task-done` rule, and apply it to completed tasks by editing
   the `task_item` macro.
3. Use Inspect to change the heading colour live, then copy a colour you
   like into your CSS file so it sticks.
4. Use the box-model diagram to find a bit of padding or margin on your
   page, and change it in the dev tools. Then change it in your CSS.
5. Narrow your browser window. What happens to your page?
6. Commit:

   ```
   git add src
   git commit -m "Add a stylesheet"
   ```

### If something goes wrong

| What you see                                                   | What it probably means                            | What to do                                                                                                                                       |
|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| Your CSS has no effect                                         | The file isn't linked or isn't found              | In dev tools, open the **Network** tab and reload. If `style.css` shows a 404, check the file is in `src/tasktrail/static/` and the name matches |
| The style shows in the Styles panel but with a line through it | A more specific rule overrides yours              | Make your selector more specific, or check for a typo in the property name                                                                       |
| Your change shows for you but not after reload                 | You edited it in the dev tools, not the file      | Copy the change into `style.css`                                                                                                                 |
| The old style still appears                                    | The browser cached the CSS                        | Hard-reload with `Ctrl` + `Shift` + `R` (or `Command` + `Shift` + `R`)                                                                           |
| A rule has no effect and there's no error                      | CSS ignores mistakes silently                     | Check for a missing semicolon, brace or colon                                                                                                    |
| The link says `/static/style.css` and 404s                     | The static folder is somewhere Flask doesn't look | Keep it at `src/tasktrail/static`, beside `__init__.py`                                                                                          |

### Check yourself

- Can you name the four layers of the box model, from inside to outside?
- What's the difference between a class selector and an element selector?
- Why use `<nav>` and `<main>` instead of just `<div>`?
- Can you change something in the dev tools, and then make the change
  permanent in your CSS file.

| [← Previous: Lesson 02](02-template-inheritance.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-styling-with-bootstrap.md) |
|:----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------:|

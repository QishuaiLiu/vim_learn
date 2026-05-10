# Week 1 — Operator + Motion

## The big idea

Vim's edit commands are **not** "delete this character". They are
**operator + motion**:

```
d  +  w   = delete to next word
c  +  i"  = change inside the next double-quoted string
y  +  ap  = yank around a paragraph
>  +  ip  = indent inside paragraph
gU +  iw  = uppercase the current word
```

Once this clicks, every new motion you learn multiplies with every operator
you already know. That's the whole reason vim is fast.

> Drill mantra: *think the edit, type the operator, then describe the target with a motion.*

---

## Day 1 — operators × motions

### Operators

| Op | Effect |
|---|---|
| `d` | delete (cuts to unnamed register) |
| `c` | change (delete + enter insert) |
| `y` | yank (copy) |
| `>` | indent right |
| `<` | indent left |
| `=` | reformat / auto-indent |
| `gu` / `gU` | lowercase / uppercase |
| `~` | toggle case (one char, no motion needed) |

Doubling an operator acts on the whole line: `dd`, `cc`, `yy`, `>>`, `==`.

### Motions

| Motion | Where it goes |
|---|---|
| `w` / `W` | next word start (`W` = whitespace-separated) |
| `e` / `E` | next word end |
| `b` / `B` | previous word start |
| `0` | first column |
| `^` | first non-whitespace character on line |
| `$` | end of line |
| `gg` / `G` | top / bottom of file |
| `{` / `}` | previous / next blank line (paragraph) |
| `H` / `M` / `L` | top / middle / bottom of screen |
| `Ctrl-d` / `Ctrl-u` | half-page down / up |
| `Ctrl-f` / `Ctrl-b` | full page down / up |

### Counts
A count multiplies a motion or operator+motion:
- `5j` — down 5 lines
- `d3w` — delete 3 words
- `2dd` — delete 2 lines
- `c2e` — change to end of next word

### Capital shortcuts you should know
- `D` = `d$` (delete to end of line)
- `C` = `c$` (change to end of line)
- `Y` = `yy` in most configs (yank line)
- `S` = `cc` (substitute whole line)
- `s` = `cl` (substitute one char)
- `x` = `dl` (delete one char)

→ Open `drills/day1_operators.txt` and work the tasks.

---

## Day 2 — text objects

Text objects are motions that select **structures**, not spans. They take the
form `i{x}` (**i**nner) or `a{x}` (**a**round — includes the delimiters or
trailing whitespace).

| Object | Selects |
|---|---|
| `iw` / `aw` | inner / around word |
| `iW` / `aW` | inner / around WORD |
| `i"` / `a"` | inside / around `"…"` |
| `i'` / `a'` | inside / around `'…'` |
| `` i` `` / `` a` `` | inside / around `` `…` `` |
| `i(` `i)` `ib` | inside parens (all aliases) |
| `a(` `a)` `ab` | around parens |
| `i{` `i}` `iB` | inside braces |
| `a{` `a}` `aB` | around braces |
| `i[` / `a[` | inside / around brackets |
| `i<` / `a<` | inside / around angle brackets |
| `it` / `at` | inside / around HTML/XML tag |
| `ip` / `ap` | inside / around paragraph |
| `is` / `as` | inside / around sentence |

The killer feature: cursor anywhere inside the structure works.

```
foo("hello world")     cursor on 'h'   →  ci"   →  foo("|")
foo("hello world")     cursor on '('   →  di(   →  foo()
items[1, 2, 3, 4]      cursor on ','   →  ci[   →  items[|]
```

→ Open `drills/day2_text_objects.py`.

---

## Day 3 — character search and `;` / `,`

In-line jumps:

| Key | Effect |
|---|---|
| `f{c}` | jump to **next** occurrence of char `c` on this line |
| `F{c}` | jump to **previous** occurrence |
| `t{c}` | jump to **just before** next occurrence (till) |
| `T{c}` | jump to **just after** previous occurrence |
| `;` | repeat last `f`/`F`/`t`/`T` forward |
| `,` | repeat last `f`/`F`/`t`/`T` backward |

These compose with operators and counts:
- `dt,` — delete up to next comma
- `cf)` — change up to **and including** next `)`
- `df.` — delete to next period
- `2f"` — jump to second `"` ahead
- `yt;` — yank up to next `;`

→ Open `drills/day3_find_chars.txt`.

---

## Day 4 — `.`, undo, redo, register preview

### `.` — repeat last change
The dot command replays the **last edit** (insert text, delete, change — not
movement). It's the second-most powerful key in vim after `Esc`.

The classic pattern: make a small targeted edit, move, `.` to repeat.

```
Replace every "foo" with "bar":
  /foo<CR>      ← search
  cgn bar <Esc> ← change next match (cgn = change next /search/ match)
  n .           ← jump to next, repeat the change
  n .           ← and so on
```

(`cgn` is a stretch goal for this week — works great with `.`.)

### Undo / redo
- `u` — undo
- `Ctrl-r` — redo
- `U` — undo all changes on current line (rarely useful, good to know)

### Register preview (real coverage in week 3)
- `""` — unnamed register (last delete or yank)
- `"0` — last *yank* only (survives subsequent deletes)
- `"+` — system clipboard (if vim has clipboard support — `vim --version | grep clipboard`)
- `"%` — current filename (read-only)

So: `yy` then `"0p` always pastes your last yank, even if you've deleted
things in between.

→ Open `drills/day4_dot_repeat.md`.

---

## Day 5 — mini-project

See `mini_project/INSTRUCTIONS.md`. Refactor `messy_code.js` using only the
operators, motions, text objects, counts, and `.` from this week.

## Day 6 — review drill

Re-run days 1–4 from scratch. Aim to use the *most efficient* sequence each
time. If you find yourself pressing a motion N times in a row, that's a
signal — there's a count or a bigger motion that does it in one.

---

## Tips for this week
- Whenever you're in insert mode for >2 seconds *not typing*, escape out. Vim
  is for editing; insert is for inserting.
- Build the habit: text objects over manual selection. Prefer `ci"` over
  `vi"c`, `daw` over `vawd`.
- After each session, jot one new thing you learned in `../cheatsheet.md`.
- Keep `:help text-objects` and `:help motion.txt` open in another buffer.

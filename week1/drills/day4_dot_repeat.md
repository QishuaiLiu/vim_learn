# Day 4 drill — `.`, undo, redo, register preview

The dot command repeats your **last edit**. Mastering it changes how you think
about editing. The pattern is: *make a small composable edit, then move and
press `.` to apply it again.*

---

## Task 1 — replace `foo` with `bar` everywhere using `*` + `cgn`

`*` searches forward for the word under the cursor. `cgn` changes the next
**g**lobal **n**ext-search-match. Combined with `.` it's hand-rolled
search-and-replace.

```
The foo function calls foo with a foo argument, then returns foo.
```

Steps:
1. Cursor on the first `foo`.
2. Press `*` — searches for `foo`, jumps to next match, leaves the cursor on it.
3. Press `N` to jump back to the first match (so you start at the top).
4. `cgn` — type `bar`, Esc. First replacement done.
5. `.` — replace next match.
6. `.` — replace next match.
7. `.` — and so on.

**Target:** every `foo` becomes `bar`.

---

## Task 2 — append a semicolon to every line in a block

```
let a = 1
let b = 2
let c = 3
```

Steps:
1. Cursor on first line, press `A` (append at end of line), type `;`, Esc.
2. Move to next line with `j`, press `.`.
3. `j` `.` again.

**Target:**
```
let a = 1;
let b = 2;
let c = 3;
```

---

## Task 3 — comment out three lines with `//`

```
do_something()
do_another()
do_third()
```

Steps:
1. Cursor on first line, `I` (insert at start), type `// `, Esc.
2. `j` then `.`. Repeat.

**Target:**
```
// do_something()
// do_another()
// do_third()
```

---

## Task 4 — undo, redo, branch

1. Make a few small edits to this paragraph: change words, delete a line.
2. Press `u` repeatedly. Watch the line bounce back.
3. Press `Ctrl-r` to redo.
4. Get the file back to its current state.

This paragraph is a willing victim. Mangle it, then put it back.

---

## Task 5 — register preview

The unnamed register `""` holds your last delete OR yank. The `"0` register
holds **only the last yank**. This matters when you yank something, then need
to delete other things, then want to paste your yank.

Try this:

1. Yank this line:        `yy` on  →  `keep this`
2. Delete the next line:  `dd` on  →  `garbage to delete`
3. Move somewhere and `p` — you'll get the garbage (last delete won the unnamed register).
4. Now `"0p` — you'll get `keep this`.

```
keep this
garbage to delete
paste here ↓
```

---

## Task 6 — what does `.` *not* repeat?

The dot command repeats the last **change**, not the last **motion**. Try:

1. Press `j` (move down). Press `.` — does nothing (j is a motion).
2. Press `dd` (delete a line). Press `.` — deletes the next line.
3. Press `*` (search). Press `.` — does **not** repeat the search; it
   repeats whatever your last *edit* was. Use `n` to repeat searches.

This distinction is the whole reason `.` is so useful for editing flows.

---

End of Day 4. Tomorrow is the mini-project. Tick day 4 in `progress.md`.

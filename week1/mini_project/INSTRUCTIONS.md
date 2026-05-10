# Week 1 Mini-Project — Refactor `messy_code.js`

You're going to clean up a small, deliberately messy JS file. This is the
real-world payoff of week 1: **you should do this whole task without arrow
keys, without the mouse, and without find-and-replace** (search/substitute
come in week 2).

Work entirely with operators, motions, text objects, counts, and `.`.

---

## Tasks

1. **Rename `xx` → `total`.** It appears in several places. Strategy: cursor
   on `xx`, press `*` to search, then `cgn` `total` `<Esc>`, then `n` `.`,
   `n` `.`, etc. (You learned this on Day 4.)

2. **Replace the magic number `0.07`.** Inside `calculatePrice`, the `0.07`
   should become the constant `TAX_RATE`. Use `f0` or `cf7` style motions.

3. **Uncomment a block.** The body of `printAll` has three lines starting
   with `// `. Remove that prefix from each. Use `I` or `^` + `dw` on the
   first, then `j` + `.` for the rest.

4. **Change all three `"DEBUG"` strings to `"INFO"`.** Use `ci"` plus
   `*` / `n` / `.` chaining. The `ci"` change is repeatable with `.` as long
   as you land the cursor inside a `"…"` first.

5. **Reformat the `userData` object.** The indentation is broken. With cursor
   on the line `let userData = {`, use `=i{` or `=a{` to auto-indent the
   block. (`=` is the reformat operator; `i{` is "inside braces".)

6. **Delete the `deprecated` function entirely.** It's separated by blank
   lines, so `dap` (delete around paragraph) handles it cleanly. You can
   also try `V` + `}` + `d` for a visual approach.

7. **Bonus — rename the `name` field of `userData` to `username`.** Cursor on
   the `n` of `name`, `ciw`, type `username`, Esc.

---

## Self-grading checklist

After you finish, look at the diff in your head:

- [ ] Did you avoid arrow keys?
- [ ] Did you ever do `dlllllll`? (You shouldn't have — that's a `dw`/`d$`/`dt{c}`.)
- [ ] Did you reach for the mouse to position the cursor?
- [ ] Did you use `.` at least 3 times?
- [ ] Did you use a text object at least 3 times?
- [ ] Could you do it again 30% faster?

If you want a fresh attempt, copy the original from git or just
re-`Write` the file by asking me. Doing the same task twice is not
wasted — it's where the muscle memory lives.

---

## Stretch goals (do if you have time before week 2)

- Try the same edits without using `c` at all — use `d` + insert. Notice why `c` is better.
- Combine `cgn` and `.` to do a manual rename across the whole file.
- Open `vimtutor` from a shell and skim chapters 4–6 for things you might have missed.

# ============================================================
#  Day 2 drill — text objects
# ============================================================
#  Use:  ci"  ca"  ci'  ca'
#        ci(  ca(  ci{  ca{  ci[  ca[
#        ciw  caw  ciW  caW
#        cip  cap  cit  cat
#        and the same with d/y in place of c
#
#  The whole point: cursor can be ANYWHERE inside the
#  structure — text objects find the boundaries for you.
# ============================================================


# ─── Task 1: change inside double quotes ────────────────────
# Cursor anywhere in the string. Use  ci"  → type new text.
greeting = "old text here"
# TARGET ► greeting = "hello world"


# ─── Task 2: delete around quotes (string + the quotes) ─────
# Use  da"
log("delete this entire arg, quotes too")
# TARGET ► log()


# ─── Task 3: change inside parens ───────────────────────────
# Use  ci(   (or  ci)  — same thing)
result = compute(remove these arguments)
# TARGET ► result = compute(x, y)


# ─── Task 4: delete a whole word from anywhere on it ────────
# Use  daw  with cursor anywhere on "junk".
real real junk real real
# TARGET ► real real real real
# (note: daw eats the trailing space too — that's the "around" part)


# ─── Task 5: delete a paragraph ─────────────────────────────
# Use  dap  with cursor in the middle paragraph.

keep paragraph one
keep paragraph one

delete this paragraph
delete this paragraph
delete this paragraph

keep paragraph three
keep paragraph three
# TARGET ► only paragraphs one and three remain.


# ─── Task 6: yank inside braces, paste below ────────────────
# Use  yi{  to yank, move down, then  p
def_block = {
    a: 1,
    b: 2,
    c: 3,
}
# TARGET ► after the closing }, you should be able to paste
#          the contents (    a: 1\n    b: 2\n    c: 3,)


# ─── Task 7: change inside brackets ─────────────────────────
# Use  ci[
arr = [1, 2, 3, 4, 5]
# TARGET ► arr = []


# ─── Task 8: change inside angle brackets ───────────────────
# Use  ci<
generic_type = Map<String, Integer>
# TARGET ► generic_type = Map<K, V>


# ─── Task 9: change INSIDE an HTML tag ──────────────────────
# Use  cit  (cursor inside the tag content)
html_snippet = "<p>old paragraph text</p>"
# TARGET ► html_snippet = "<p>new text</p>"


# ─── Task 10: change AROUND an HTML tag (kill the tag too) ──
# Use  cat
wrapped = "<span>just the words please</span>"
# TARGET ► wrapped = "just the words please"
# (you'll re-type "just the words please" — that's fine,
#  the lesson is feeling the boundary that "at" selects)


# ─── Task 11: chain a count with a text object ──────────────
# d2aw  deletes two whole words including their spaces.
quick brown fox jumps over the lazy dog
# TARGET (cursor on "quick", d2aw) ► fox jumps over the lazy dog


# ─── Task 12: yank + paste a function call's args ───────────
# yi(  on the args, navigate, P or p to paste.
def transform(x, y, z, scale, offset):
    return x * scale + offset

call = transform(REPLACE_ME)
# TARGET ► call = transform(x, y, z, scale, offset)


# ─── End of Day 2 ─── Save, then tick day 2 in progress.md.

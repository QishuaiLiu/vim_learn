# Vim Mastery — 6-Week Project

A 15–20 min/day curriculum to take you from "comfortable basics" to power-user
in pure terminal vim/neovim. Mix of drills (muscle memory) and mini-projects
(real-world application).

## How to use this project

Each week lives in its own folder with:
- `lesson.md` — the concepts and commands for the week
- `drills/` — short text/code files to edit; each file states a goal at the top
- `mini_project/` — a realistic edit task using the week's skills

After each session, tick the day off in `progress.md`. Add new commands you
discover to `cheatsheet.md` in your own words.

## Roadmap

### Week 1 — The operator + motion mental model
The breakthrough week. Stop thinking "delete this character" and start thinking
"delete word", "change inside parens".
- Operators: `d`, `c`, `y`, `>`, `<`, `=`, `gu`, `gU`
- Motions: `w/W`, `e/E`, `b/B`, `0`, `^`, `$`, `gg`, `G`, `{`, `}`, `H/M/L`
- Counts: `5w`, `d3w`, `2dd`
- Text objects: `iw`, `aw`, `i"`, `a"`, `i(`, `a(`, `i{`, `a{`, `it`, `at`, `ip`, `ap`
- Character search: `f`, `F`, `t`, `T`, `;`, `,`
- The dot command `.`, undo `u`, redo `Ctrl-r`

### Week 2 — Search, substitution, structured navigation
- `/`, `?`, `n`, `N`, `*`, `#`
- Marks: `m{a-z}`, `` `a ``, `'a`
- Jumps: `Ctrl-o`, `Ctrl-i`, `''`, `%`, `gd`
- `:substitute`, flags `g`/`c`/`i`, very-magic `\v`
- Global commands: `:g/pat/cmd`, `:v/pat/cmd`

### Week 3 — Visual mode, registers, macros
- `v`, `V`, `Ctrl-v` (visual block)
- Block insert/append (`I`, `A` in visual block)
- Named registers `"ay`, `"ap`; clipboard `"+`; last-yank `"0`
- Macros: `qa…q`, `@a`, `@@`, `5@a`

### Week 4 — Multi-file workflow
- Buffers: `:e`, `:b`, `:bn`, `:bp`, `:bd`, `:ls`
- Windows: `:split`, `:vsplit`, `Ctrl-w` family
- Tabs: `:tabnew`, `gt`, `gT`
- Quickfix: `:grep`, `:cn`, `:cp`, `:copen`
- File explorer: `netrw` (`:Ex`)

### Week 5 — Real-world editing patterns
- Refactor drills: rename across file, extract function, swap arguments
- Reformatting: `gq`, `=`, indenting blocks
- Code navigation: `%`, `[{`, `]}`, `gd`, `gf`
- Folding basics, spell

### Week 6 — Configuration and a tiny plugin set
- `.vimrc` essentials: leader key, sensible defaults
- High-value plugins: `vim-surround`, `vim-commentary`, `fzf.vim`, `vim-fugitive`
- Plugin manager (`vim-plug`)
- Final project: edit a real codebase using your new setup

## Daily session structure (15–20 min)
1. **2 min** — review yesterday's commands from `cheatsheet.md`
2. **8–10 min** — work the day's lesson section + drill files
3. **5–8 min** — mini-project work, or free-edit any text file using only the week's commands

## Rules of the project
1. **No arrow keys.** No mouse. Force the muscle memory.
2. **Don't navigate in insert mode.** Esc out, move, re-enter insert.
3. **Suspect every keystroke.** If you used >5 keys for a small edit, there's likely a better way — note it and look it up.
4. **Edit `cheatsheet.md` as you go.** The act of writing it down is half the value.

## How to launch vim for this project

**Always use the included `./practice` launcher.** It runs nvim with
`practice.vimrc` only — no plugins, no LSP, no completion. That way every
keystroke is real vim and you actually build the muscle memory.

```bash
cd ~/Documents/workspace/vim_learn

./practice                                          # opens README.md
./practice week1/drills/day1_operators.txt          # one file
./practice -O week1/lesson.md week1/drills/day1_operators.txt   # split panes
```

Equivalent raw command if you'd rather not use the script:
```bash
nvim -u practice.vimrc -i NONE --noplugin <file>
```

Once `hjkl` feels automatic (usually around Day 2–3), open `practice.vimrc`
and uncomment the arrow-key blocks at the bottom to disable them entirely.
That single change accelerates the rest of the curriculum a lot.

## Built-in resources
- `:help <topic>` — vim's help system. Try `:help text-objects`, `:help motion.txt`, `:help :substitute`.
- `vimtutor` — run from a shell. 30-min interactive tour. Worth doing once before Week 1 even if you've done it before.

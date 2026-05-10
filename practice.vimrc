" practice.vimrc — minimal config for vim_learn drills.
" The point: no plugins, no LSP, no completion, no custom keymaps.
" Just vanilla vim with a few sensible defaults so we can see what's
" happening. Every keystroke you press is real vim — no plugin magic.
"
" Launch with:   nvim -u practice.vimrc -i NONE <file>
" Or use the included ./practice script:   ./practice <file>

set nocompatible

" --- Display ---
syntax on
filetype plugin indent on
set number
" set relativenumber
set ruler
set showcmd
set laststatus=2
set wildmenu
set scrolloff=4

" --- Editing defaults ---
set tabstop=4
set shiftwidth=4
set expandtab
set autoindent
set backspace=indent,eol,start
set hidden

" --- Search ---
set incsearch
set hlsearch
set ignorecase
set smartcase

" --- No persistent state (keep practice runs isolated) ---
set noswapfile
set nobackup
set noundofile

" -------------------------------------------------------------------
" Optional training wheels: uncomment to disable arrow keys entirely.
" Recommended once hjkl feels natural — usually after Day 2 or 3.
" -------------------------------------------------------------------
" nnoremap <Up>    <Nop>
" nnoremap <Down>  <Nop>
" nnoremap <Left>  <Nop>
" nnoremap <Right> <Nop>
" inoremap <Up>    <Nop>
" inoremap <Down>  <Nop>
" inoremap <Left>  <Nop>
" inoremap <Right> <Nop>
" vnoremap <Up>    <Nop>
" vnoremap <Down>  <Nop>
" vnoremap <Left>  <Nop>
" vnoremap <Right> <Nop>

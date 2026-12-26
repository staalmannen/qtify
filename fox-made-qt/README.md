[fox-made-qt](https://github.com/staalmannen/fox-made-qt): the genuine FOX
1.6.57 toolkit, unmodified, built on motif-on-qt's Xlib, so FOX programs
build unmodified and run as Qt applications without libX11. A static
library (like motif-on-qt): everything is in the development package
(`fox-made-qt-dev`, `fox-made-qt-devel`), which programs need only at build
time.

Notes on the recipes:

- Built from a snapshot of the repository (the Arch PKGBUILD follows git
  master), against the installed motif-on-qt (`-DMOTIF_ON_QT_PREFIX=/usr`).
  It needs motif-on-qt with Xft (fontconfig and FreeType at build time),
  which xfe requires of FOX.
- Programs build with `fox-made-qt-env` (fox-config first on PATH, the
  flags for FOX and motif-on-qt), as with motif-on-qt-env:
  `eval "$(fox-made-qt-env)"; ./configure`.
- FOX's own demo programs (adie, calculator, PathFinder, shutterbug) are
  installed in the library's private `bin/` directory; FOX's HTML
  documentation is left out.
- The check runs fox-made-qt's own tests: a drawing check and FOX's demo
  and test programs started headless. FOX programs need at least one font
  (fontconfig finding nothing makes FOX throw, as on X11), so the recipes
  pull in DejaVu for the check: clean build roots (cbuild, mock) have no
  fonts.
- Chimera: FOX 1.6 is built as C++14 (clang's default C++17 rejects its
  `register`), by fox-made-qt itself.

xwatch 2.11, a log file watcher, an XForms program, built from its unmodified source against the
XForms library of motif-on-qt (the genuine XForms 1.2.4 library running
on motif-on-qt's Xlib on Qt): it runs as a Qt application without
libforms or libX11.

Notes on the recipes:

- The source is Debian's copy of the release (upstream's site is gone),
  with Debian's patches: `debian/patches` here, and Debian's
  `.debian.tar.xz` downloaded and its `series` applied in the other
  recipes.
- Debian's `rgb.txt` (the colour names for `-colorstring` and friends) is installed in `/usr/share/xwatch`, where Debian's patches make xwatch look.
- The man page is upstream's `doc/xwatch.man` (Debian regenerates it with yodl).
- The check starts the program headless (`QT_QPA_PLATFORM=offscreen`);
  where it has a Quit button, a `MOTIFQT_SCRIPT` clicks it.

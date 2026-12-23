Kali 3.1, which draws patterns with the symmetries of the wallpaper and frieze groups (and kaliprint, which prints them), an XForms program, built from its unmodified source against the
XForms library of motif-on-qt (the genuine XForms 1.2.4 library running
on motif-on-qt's Xlib on Qt): it runs as a Qt application without
libforms or libX11.

Notes on the recipes:

- The source is Debian's copy of the release (upstream's site is gone),
  with Debian's patches: `debian/patches` here, and Debian's
  `.debian.tar.xz` downloaded and its `series` applied in the other
  recipes.
- The man page is Debian's (`debian/kali.1`).
- The check starts the program headless (`QT_QPA_PLATFORM=offscreen`);
  where it has a Quit button, a `MOTIFQT_SCRIPT` clicks it.

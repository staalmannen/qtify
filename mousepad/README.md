Mousepad 0.5.10, the Xfce text editor (GTK 3), built from its unmodified
source against gtk-made-qt, with GtkSourceView 4.8.4 (the source editing
widget it is built on) compiled in: it runs as a Qt application without
GTK.

Notes on the recipes:

- Mousepad's source is Debian's copy of the release; GtkSourceView's comes
  from GNOME (the same file as Debian's `gtksourceview4_4.8.4.orig`).
- GtkSourceView is built only for this program. Its meson build always
  makes a shared library, which would carry the name of the system's own
  (built on GTK), so it is not installed; Mousepad links the static
  archives the same build makes on the way (`libgtksourceview-4core.a`,
  `libgtksourceview-4completionwords.a`), from the build tree, through a
  generated `gtksourceview-4.pc`.
- Those archives are thin (they name the objects in the build tree), so
  they are linked where they are, not copied.
- Mousepad is configured `--disable-shared`, and its static libmousepad is
  linked whole (`mousepad_LDADD` with `-Wl,--whole-archive,...` as one
  argument, which libtool keeps in place): the menus are a GResource
  registered from a constructor that nothing references, so a normal
  static link drops it and the window opens without menus.
- GtkSourceView's language definitions and colour schemes are installed in
  `/usr/share/mousepad-qtify/gtksourceview-4`. GtkSourceView finds them
  only through the XDG data directories, so `/usr/bin/mousepad` is a small
  wrapper that adds that directory after the system's ones (a system
  GtkSourceView 4's files, where installed, come first) and starts
  `/usr/lib/mousepad-qtify/mousepad`.
- The gspell (spell checking) and shortcuts editor plugins are disabled;
  the program looks for plugins in a directory that stays empty and says
  so once at start-up.
- The check starts the editor headless with the build tree's settings
  schema and quits.
- Needs gtk-made-qt c894976 or newer (menus from GMenuModel, the text view
  pieces GtkSourceView uses, GTK 3's box expansion, file filters by MIME
  type, detachable notebook tabs; c894976 for GCC 15).

Built and checked: Ubuntu 24.04 (.deb, installed and run), RPM (rpmbuild
on the same machine), Arch (the PKGBUILD's functions as makepkg runs
them), Alpine 3.25 and Chimera (cports of 2026-12-22): packages installed
and the editor started headless with syntax highlighting.

Tested (GTK made Qt, compared with the same program on real GTK 3 under
Xvfb): the main window (line numbers, current line, right margin, syntax
colours, tabs, statusbar), the preferences dialog, the menus (Open Recent
included), Open and Save As with the encoding row and file type filters,
the font dialog, the print dialog with Mousepad's own page, printing to
PDF, Find and Replace, the save-changes prompt, detaching tabs and
dragging a tab out of the window into a new one.

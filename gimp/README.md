KIMP: GIMP 3.2.8 (GTK 3) built from its unmodified source against
gtk-made-qt. GIMP, its plug-ins and its Python plug-ins run as Qt
applications, without GTK; the package conflicts with and replaces the
distribution's `gimp`.

Notes on the recipes:

- The source is Debian's copy of the release (`gimp_3.2.8.orig.tar.xz`,
  the same file as download.gimp.org's).
- `gexiv2-0.16.patch` is GIMP's own fix for gexiv2 0.16 (upstream commit
  5cbed9bf, as Chimera carries it), changed so that the GObject
  introspection names follow the gexiv2 found (`GExiv2-0.16` or
  `GExiv2-0.10`): the distributions with gexiv2 0.14 build unpatched
  behaviour. Chimera also gets its own `atol.patch`.
- Built with `gtk-made-qt-env --shared`: GIMP's plug-ins are programs of
  their own that link GTK (through libgimpui), so GIMP and its plug-ins
  share one GTK made Qt library. gtk-made-qt-env also points GObject
  introspection at GTK made Qt's GIR files, so libgimpui's typelib names
  GTK made Qt.
- `/usr/bin/gimp-3.2` is a wrapper: GIMP's Python plug-ins import GTK 3
  through PyGObject, and the wrapper puts GTK made Qt's typelibs
  (`/usr/lib/gtk-made-qt-girepository-1.0`, in libgtk-made-qt) first in
  `GI_TYPELIB_PATH`, so they get the GTK GIMP runs on. The program itself
  is `/usr/lib/gimp-qtify/gimp-3.2`.
- No development files (headers, pkg-config files, gimptool): building
  plug-ins against them would need GTK made Qt's headers in place of
  GTK's.
- JavaScript, Lua and Vala plug-in support are off; the update check is
  off; bug reports go to qtify's issues.
- The check starts GIMP headless from a temporary install, on a fresh
  profile, and waits for the welcome dialog and the main window (all
  plug-ins are queried on the way). babl and GEGL would look for their
  modules next to that install's program, so `BABL_PATH` and `GEGL_PATH`
  point at the system's.
- The language list is generated at build time and needs a locale other
  than C: Debian builds with `locales-all` installed.
- Needs gtk-made-qt 5763619 or newer (typelibs for PyGObject, GTK 3 vfunc
  types for GCC 15, test variables not passed on to plug-ins).
- Targets Ubuntu 26.04 / Debian forky and newer: GIMP 3.2 needs babl 0.1.114
  and GEGL 0.4.62, which Ubuntu 24.04 does not have. Alpine needs
  `mypaint-brushes2` (GIMP 3.2 wants brushes 2.0).
- GIMP's icons are SVG: the package depends on Qt's SVG image plugin
  (`qt6-svg-plugins`, `qt6-svg`, `qt6-qtsvg`).

Built and checked: Ubuntu 26.04 (.deb, installed and run on a system
without any GTK; RPM with rpmbuild in the same system; the PKGBUILD's
functions as makepkg runs them), Alpine 3.25 and Chimera (cports of
2026-12-24): packages installed, GIMP started headless, a new image made
and the Python Fog filter run on it through the action search (its dialog
in the plug-in's own process). Fedora and openSUSE themselves untested.
Chimera builds with `-Ddefault_library=shared` and needs glib-networking at
build time (its own GIMP gets it through gjs and webkit).

Tested on GTK made Qt, compared with the same GIMP built against real GTK 3
under Xvfb: the welcome dialog, the main window and docks, painting and
selections, layers, filters (Gaussian Blur, the Python Fog filter through
the action search), Preferences, Canvas Size, File > Open and Export, the
Python console, detaching and moving dock tabs.

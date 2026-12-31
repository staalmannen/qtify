# qtify
## (pronounced cute-ify)
A repository of package management files (for example PKGBUILD for Arch, APKBUILD for Alpine, cports templates for Chimera, ...) for rebuilding legacy GTK and Motif applications with Qt. FOX and FLTK applications are supported too; other graphical toolkits (EFL, ...) might follow.

## Core dependencies
**GTK applications** are built using [gtk-made-qt](https://github.com/staalmannen/gtk-made-qt), which require GLib and Cairo in addition to the normal Qt dependencies.
**Motif and Athena (Xaw) applications** are built with [motif-on-qt](https://github.com/staalmannen/motif-on-qt), where all X11 dependencies have been replaced with an API built on top of Qt (the Athena widgets, Xmu and Xpm included). A Motif application should thus be more portable (to Wayland, OSX, Windows, ...) when being rebuilt using Qt.
**FOX applications** are built with [fox-made-qt](https://github.com/staalmannen/fox-made-qt): the genuine FOX 1.6 toolkit, unmodified, running on motif-on-qt's Xlib, so FOX programs need neither libFOX nor libX11 at run time.
**FLTK applications** are built with [fltk-made-qt](https://github.com/staalmannen/fltk-made-qt): the genuine FLTK 1.3 toolkit, unmodified, running on motif-on-qt's Xlib, with Qt's dialogs, menus, tooltips and widget look, so FLTK programs need neither libfltk nor libX11 at run time.

## Packages and formats

| Package | Built from | Arch | Alpine | Chimera | Fedora / openSUSE | Debian / Ubuntu |
| --- | --- | --- | --- | --- | --- | --- |
| [gtk-made-qt](gtk-made-qt) | git master (Arch), snapshot 492bec3 (others) | `PKGBUILD` | `APKBUILD` | `chimera/` | `gtk-made-qt.spec` | `debian/` |
| [motif-on-qt](motif-on-qt) | git master (Arch), snapshot bd070ef (others) | `PKGBUILD` | `APKBUILD` | `chimera/` | `motif-on-qt.spec` | `debian/` |
| [xview-clients-qtify](motif-on-qt#xview-clients) (XView) | split from motif-on-qt | `PKGBUILD` | `APKBUILD` | `chimera/` (motif-on-qt-xview-clients) | `motif-on-qt.spec` | `debian/` |
| [fox-made-qt](fox-made-qt) (FOX 1.6.57) | git master (Arch), snapshot 0ce8cc9 (others) | `PKGBUILD` | `APKBUILD` | `chimera/` | `fox-made-qt.spec` | `debian/` |
| [fltk-made-qt](fltk-made-qt) (FLTK 1.3.11) | git master (Arch), snapshot 9e4b88d (others) | `PKGBUILD` | `APKBUILD` | `chimera/` | `fltk-made-qt.spec` | `debian/` |
| [leafpad](leafpad) (GTK 2) | 0.8.19 | `PKGBUILD` | `APKBUILD` | `chimera/` | `leafpad-qtify.spec` | `debian/` |
| [xmms](xmms) (GTK 1.2) | 1.2.11 | `PKGBUILD` | `APKBUILD` | `chimera/` | `xmms-qtify.spec` | `debian/` |
| [xpdf3](xpdf3) (Motif) | 3.04+git20260802 | `PKGBUILD` | `APKBUILD` | `chimera/` | `xpdf-qtify.spec` | `debian/` |
| [asunder](asunder) (GTK 2) | 3.0.1 | `PKGBUILD` | `APKBUILD` | `chimera/` | `asunder-qtify.spec` | `debian/` |
| [nedit](nedit) (Motif) | 5.7 | `PKGBUILD` | `APKBUILD` | `chimera/` | `nedit-qtify.spec` | `debian/` |
| [galculator](galculator) (GTK 3) | 2.1.4 | `PKGBUILD` | `APKBUILD` | `chimera/` | `galculator-qtify.spec` | `debian/` |
| [ddd](ddd) (Motif + Athena) | 3.4.1 | `PKGBUILD` | `APKBUILD` | `chimera/` | `ddd-qtify.spec` | `debian/` |
| [sylpheed](sylpheed) (GTK 2) | 3.7.0 | `PKGBUILD` | `APKBUILD` | `chimera/` | `sylpheed-qtify.spec` | `debian/` |
| [xournal](xournal) (GTK 2) | 0.4.8.2016 | `PKGBUILD` | `APKBUILD` | `chimera/` | `xournal-qtify.spec` | `debian/` |
| [transmission](transmission) (GTK 3) | 3.00 | `PKGBUILD` | `APKBUILD` | `chimera/` | `transmission-gtk-qtify.spec` | `debian/` |
| [mousepad](mousepad) (GTK 3) | 0.5.10 | `PKGBUILD` | `APKBUILD` | `chimera/` | `mousepad-qtify.spec` | `debian/` |
| [gimp](gimp) (GTK 3, "KIMP") | 3.2.8 | `PKGBUILD` | `APKBUILD` | `chimera/` | `gimp-qtify.spec` | `debian/` |
| [xcolmix](xcolmix) (XForms) | 1.07 | `PKGBUILD` | `APKBUILD` | `chimera/` | `xcolmix-qtify.spec` | `debian/` |
| [mancala](mancala) (XForms) | 1.0.3 | `PKGBUILD` | `APKBUILD` | `chimera/` | `mancala-qtify.spec` | `debian/` |
| [xwatch](xwatch) (XForms) | 2.11 | `PKGBUILD` | `APKBUILD` | `chimera/` | `xwatch-qtify.spec` | `debian/` |
| [xplot](xplot) (XForms) | 1.19 | `PKGBUILD` | `APKBUILD` | `chimera/` | `xplot-qtify.spec` | `debian/` |
| [kali](kali) (XForms) | 3.1 | `PKGBUILD` | `APKBUILD` | `chimera/` | `kali-qtify.spec` | `debian/` |
| [xfe](xfe) (FOX) | 2.2.0 | `PKGBUILD` | `APKBUILD` | `chimera/` | `xfe-qtify.spec` | `debian/` |
| [dillo](dillo) (FLTK) | 3.3.0 | `PKGBUILD` | `APKBUILD` | `chimera/` | `dillo-qtify.spec` | `debian/` |
| [grace](grace) (Motif + Xbae) | 5.1.25 | `PKGBUILD` | none (musl, see its README) | none | `grace-qtify.spec` | `debian/` |

Applications are named `<program>-qtify` and provide / conflict with the
original package. The libraries come in two parts where the distribution
splits them: the shared library (`libgtk-made-qt.so.0`, only used by programs
with plugins such as XMMS and Sylpheed) and the development package with headers, the
static library and the `gtk-made-qt-env` / `motif-on-qt-env` / `fox-made-qt-env`
build wrappers.

### What was tested

- **Debian / Ubuntu**: every package built with `tools/build-deb.sh` on
  Ubuntu 24.04, installed, and run (XMMS plays through its disk writer
  plugin, finds its plugins in the system directory).
- **Fedora / openSUSE**: every spec built with `rpmbuild` (lib64 layout) on
  Ubuntu; not yet inside Fedora or openSUSE, so the dependency names
  (`cmake(Qt6Widgets)`, `pkgconfig(...)`, which both distributions provide)
  are unchecked.
- **Arch**: the PKGBUILDs' functions run as makepkg does, with Arch's
  default flags and GCC 14; not yet with makepkg on Arch itself.
- **Alpine**: every package built with `abuild -r` in an Alpine 3.24 root
  (musl, GCC 15, Qt 6.11, poppler 25), installed there, and each program
  started headless. This found real problems the glibc runs had hidden
  (glibc-only calls and missing headers in motif-on-qt, Qt 6.11's
  Q_OBJECT checks, XMMS's getopt.c on musl, xpdf against poppler 25); all
  fixed. APKBUILDs name the maintainer with an e-mail address, as abuild requires.
- **Chimera**: every package built with cbuild (cports of 2026-11-14) in a
  Chimera root (clang, LLVM libc++, musl), installed there, and each
  program started headless. Found and fixed: the libraries' link scripts
  named libstdc++, Motif's headers had `register` parameters clang rejects
  in C++17, cbuild's template lint and layout rules, BSD `sed`/`touch`,
  glib-gettext's `/usr/lib/locale` on musl. (The build machine allows no
  user namespaces, so cbuild's sandbox ran without one; the recipes do
  not depend on that.)
  Rebuilt on 2026-12-23 with cports of 2026-12-22 (the Chimera root entered
  with pivot_root rather than chroot, so cbuild's sandbox runs as meant):
  every package builds and passes its check. That needed the subpackage
  decorator `@split`, `openssl4-devel` (OpenSSL 4) for Sylpheed and
  Transmission, and `<algorithm>` for DDD with the new libc++.
- **Mousepad** (GTK 3, GtkSourceView built in): built with every recipe
  here (.deb and RPM on Ubuntu 24.04, abuild in Alpine 3.25, cbuild, the
  PKGBUILD's functions as makepkg runs them), installed on Ubuntu, Alpine
  and Chimera and started headless; compared with the same version on
  real GTK 3 (see mousepad/README.md). The Alpine 3.25 build (GCC 15)
  found GtkTextView and GtkTextBuffer class members declared with the
  wrong types in gtk-made-qt; fixed in c894976.
- **XForms programs** (xcolmix, mancala, xwatch, xplot, kali; built
  against the genuine XForms 1.2.4 library that motif-on-qt now carries,
  with XForms' fdesign, which mancala's build runs): built with every
  recipe here (.deb and RPM on Ubuntu 24.04, abuild in Alpine 3.25,
  cbuild with cports of 2026-12-22, the PKGBUILDs' functions as makepkg
  runs them), each check run headless, installed on Ubuntu,
  Alpine and Chimera and started there; compared with the same programs on
  real XForms under Xvfb (screenshots in motif-on-qt's README). The musl
  runs found two motif-on-qt bugs, both fixed: a Qt 6.10 Q_OBJECT check,
  and windows deleted by Qt's exit-time cleanup after the platform plugin
  (XForms programs call exit() from a callback).
- **XView's clients** (clock, textedit, cmdtool/shelltool, props, split
  from motif-on-qt, which now carries the genuine XView 3.2): built with
  every recipe here (.deb and RPM on Ubuntu 24.04, abuild in Alpine 3.25,
  cbuild with cports of 2026-12-22, the PKGBUILD's functions as makepkg
  runs them), installed on Ubuntu, Alpine and Chimera and started there
  (cmdtool with a shell in its terminal); compared with real XView under
  Xvfb (screenshots in motif-on-qt's README). The musl and clang builds
  found XView needing `va_copy`, `sigisemptyset`, POSIX regex, `getwd`,
  `sys_errlist` and no fortify (it declares C library functions itself),
  and an error message printed into itself; all fixed in motif-on-qt.
- **KIMP** (GIMP 3.2.8, its plug-ins and Python plug-ins on GTK made Qt):
  built with every recipe here (.deb on Ubuntu 26.04, RPM and the
  PKGBUILD's functions in the same system, abuild in Alpine 3.25, cbuild
  with cports of 2026-12-24), installed on Ubuntu, Alpine and Chimera and
  run headless there: a new image, then the Python Fog filter from the
  action search. Needs Ubuntu 26.04 / Debian forky or newer (babl, GEGL).
  The builds found GCC 15 rejecting GTK 3 class members declared with
  other types, and test variables reaching GIMP's plug-ins; both fixed in
  gtk-made-qt. See gimp/README.md.
- **Xfe** (2.2.0 on fox-made-qt, the genuine FOX 1.6.57 on motif-on-qt's
  Xlib, whose new Xft draws FOX's anti-aliased text with Qt): built with
  every recipe here (.deb, RPM and the PKGBUILDs' functions on Ubuntu
  26.04, abuild in Alpine 3.25, cbuild with cports of 2026-12-22),
  fox-made-qt's 28 tests and xfe's check run in each, installed on Ubuntu,
  Alpine and Chimera and all five programs (xfe, xfw, xfi, xfp, xfa)
  started there; compared side by side with the same xfe on real FOX under
  Xvfb. The builds found a glibc-only macro in motif-on-qt (musl), FOX's
  `register` rejected by clang's C++17 and a missing Ninja byproduct in
  fox-made-qt (all fixed); that FOX programs need a font, which clean build
  roots lack (the recipes pull one in for the checks); and a signed
  overflow in xfe that Chimera's hardening traps (see xfe/README.md).
- **Qt dialogs, menus and tooltips for FOX** (motif-on-qt c70f825,
  fox-made-qt d682f69, gtk-made-qt 1103f03): rebuilt with every recipe
  here (.deb, RPM, abuild, cbuild); fox-made-qt's 32 tests, which answer
  FOX's file, message, input, colour and font dialogs, menus and tooltips
  in Qt's, pass in each build that runs them (Alpine, Chimera, Debian,
  RPM). The installed xfe on Ubuntu opens its menus as Qt menus with its
  icons; Leafpad rebuilt against the new gtk-made-qt runs. xfe's own
  dialogs (its FileDialog and MessageBox classes) stay FOX-drawn; xfw's
  font dialog is Qt's.
- **Qt's look for FOX** (motif-on-qt ca91682, fox-made-qt 578ccd8): FOX's
  colours from Qt's palette and its buttons, fields, check and radio
  boxes, scroll bars, sliders, tabs, headers, group frames and progress
  bars drawn with Qt's style. Rebuilt with every recipe here (.deb, RPM,
  abuild, cbuild, the PKGBUILDs' functions); fox-made-qt's 34 tests,
  which now also check the look both ways, pass in each. xfe keeps its
  own look: it replaces FOX's widget drawing with its own theme.
- **fltk-made-qt and Dillo** (fltk-made-qt 3841086, Dillo 3.3.0): built
  with every recipe here (.deb, RPM, abuild, cbuild, the PKGBUILDs'
  functions); fltk-made-qt's 75 tests pass in each, and Dillo's check
  starts it headless. The installed Dillo, which links neither libfltk
  nor libX11, was run on Ubuntu, Alpine and Chimera on a local page
  (text, PNG, form controls, a table); on Alpine and Chimera its File
  menu opened as a Qt menu and "Exit Dillo" from it quit Dillo. Links
  and Back were followed in the same build run from its install
  directory. Dillo's site is not reachable from the build machines here,
  so its tarball came from Debian (`dillo_3.3.0.orig.tar.gz`, which
  Debian checks against upstream's signature); the checksum is the same.
- **More of Qt's look for FOX and FLTK** (motif-on-qt 5990c4f, fox-made-qt
  b5810db, fltk-made-qt b3b5073): menu bars with Qt's open title, Qt's
  focus frame, tool bar grips, resize corner, separators, tree arrows,
  dials and menu button arrows. Built with every recipe here (.deb, RPM,
  abuild, cbuild, the PKGBUILDs' functions, now including motif-on-qt's
  two split package functions, which earlier checks had skipped);
  fox-made-qt's 34 and fltk-made-qt's 75 tests pass in each. xfe and
  Dillo rebuilt against them on Ubuntu, Alpine and Chimera; the
  installed Dillo on Ubuntu shows Qt's fields, buttons and choice box,
  and its link now also follows there.
- **GIMP 2.10 fixes in gtk-made-qt** (gtk-made-qt 39b6ef0): text tool,
  tree columns, dock tabs, tear-off menus, colour scales, file dialog.
  gtk-made-qt built with every recipe here (.deb, RPM, abuild, cbuild, the
  PKGBUILD's functions); Leafpad, Mousepad, Galculator, Asunder, Sylpheed,
  Transmission, XMMS, Xournal and KIMP rebuilt against it on Ubuntu and
  run there against the old and the new library side by side. The only
  regression, XMMS's disabled check boxes, is fixed; KIMP's spin scale
  labels and status bar now show in full, as on real GTK.
- **Qt only: the toolkits' own fallbacks removed** (motif-on-qt f90df72,
  fox-made-qt 41cf9d9, fltk-made-qt 435218d): the `MOTIFQT_TOOLKIT_*` and
  `MOTIFQT_XAW_CLASSIC` switches, and the toolkit drawing, menus, tooltips
  and dialogs only they reached, are gone (about 3,800 lines). Built with
  every recipe here; xfe, Dillo and xcolmix rebuilt against them on
  Ubuntu, Alpine and Chimera, and the installed xfe, Dillo and xcolmix run
  on Ubuntu as before.
- XMMS and both libraries also build with GCC 14 and clang 18 (C code of
  2007 meets their new default errors; see the notes in the recipes).
- NEdit: built with every recipe here (and with clang 18 and GCC 14 in C23
  mode, which is why the recipes pass `-std=gnu17`), edited, saved, tabs
  and dialogs used in scripted headless runs.
- Galculator: built with every recipe here (real abuild and cbuild
  included), installed on Ubuntu, Alpine and Chimera and used there
  headless (typed and clicked calculations, scientific mode).
- Sylpheed: built with every recipe here (real abuild and cbuild
  included; the RPM spec with rpmbuild, the PKGBUILD's functions as makepkg
  runs them), installed on Ubuntu, Alpine and Chimera and used there
  headless on an MH mailbox (folder tree, message list and view, compose
  window); compared with the same version on real GTK 2. Mail was not sent
  or fetched over the network.
- Asunder: built with every recipe here, installed from the .deb (its
  dependencies are Qt, GLib, cairo, Pango, libcddb and cdparanoia), main
  window and preferences used in scripted headless runs; no CD ripped yet.

## Building

### Arch
```sh
cd xmms && makepkg -si
```
Build `gtk-made-qt` / `motif-on-qt` (and `fox-made-qt` for xfe, `fltk-made-qt` for dillo) first (they are `-git` packages that
follow the default branch). To publish to the AUR (each package is its own
AUR git repository):
```sh
tools/aur-prepare.sh xmms ~/aur      # clones, copies, writes .SRCINFO, stages
```
then review, commit and push in `~/aur/xmms-qtify`.

### Alpine
```sh
cd xmms && abuild -r
```

### Chimera (cports)
Each package's `chimera/` directory holds its template directory (named
after the package) and the links of its subpackages. cbuild only builds
templates that really are in `user/` or `main/`, so copy them (`-a` keeps
the subpackage links):
```sh
cp -a ~/qtify/gtk-made-qt/chimera/* ~/cports/user/
cp -a ~/qtify/xmms/chimera/* ~/cports/user/
cd ~/cports && ./cbuild pkg user/xmms-qtify
```
(`motif-on-qt`, `leafpad`, `xpdf3`, `nedit`, `asunder`, `galculator`,
`ddd`, `sylpheed`, `xournal`, `transmission` and `mousepad` the same way.)

### Fedora / openSUSE
```sh
cd xmms
rpmbuild -ba --define "_sourcedir $PWD" --undefine=_disable_source_fetch xmms-qtify.spec
```
`--undefine=_disable_source_fetch` lets rpmbuild download Source0 (or use
`spectool -g`). Install the build dependencies first: on Fedora
`sudo dnf builddep xmms-qtify.spec`, on openSUSE
`sudo zypper install $(rpmspec -q --buildrequires xmms-qtify.spec)`.

### Debian / Ubuntu
```sh
sudo apt build-dep ./gtk-made-qt      # or mk-build-deps -i gtk-made-qt/debian/control
tools/build-deb.sh gtk-made-qt
sudo apt install ./build-deb/libgtk-made-qt0_*.deb ./build-deb/gtk-made-qt-dev_*.deb
tools/build-deb.sh xmms
```
`tools/build-deb.sh` downloads the source named in `debian/qtify-source`,
checks its SHA-256, adds `debian/` and runs `dpkg-buildpackage` (it also
leaves a source package for a PPA or OBS). Extra sources (Xournal's libart
and libgnomecanvas) are listed there as `SOURCE_COMPONENTS` and become
component tarballs, `<source>_<version>.orig-<name>.tar.*`.

## Updating a snapshot

The library recipes outside Arch pin a commit. `tools/repin.py` moves them
to another one:
```sh
tools/repin.py gtk-made-qt ~/src/gtk-made-qt <commit> "what changed"
```
The snapshot stamp is the commit time (`YYYYMMDDHHMM`), so two snapshots
of one day still sort in order. By hand, change the commit, version and
checksum in each file:
`APKBUILD` (`_commit`, `pkgver`, `sha512sums`), `chimera/<pkgname>/template.py`
(`_commit`, `pkgver`, `sha256`), the `.spec` (`commit`, `snapdate`),
`debian/changelog` and `debian/qtify-source`. GitHub's archive of a commit is
reproducible: `git archive --format=tar --prefix=<repo>-<commit>/ <commit> |
gzip -n` gives the same bytes, so checksums can be computed from a clone.

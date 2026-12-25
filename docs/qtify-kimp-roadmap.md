# Qtify Packaging Roadmap: From Legacy Motif/GTK2 to Modern "KIMP" (GIMP)

This roadmap outlines a phased strategy for populating the `qtify` repository using **`gtk-made-qt`** and **`motif-on-qt`**. By progressing from self-contained legacy tools to complex modern applications, each phase validates specific shim layers while delivering immediate value to distributions trying to drop legacy toolkits (such as GTK 2 and Motif/X11).

---

## Priority Overview Matrix

| Phase | Target Tier | Representative Apps | Toolkit Layer | Primary Value Proposition | Key Technical Hurdles |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Phase 1** | Quick Legacy Wins | **Asunder**, **Leafpad**, **Galculator**, **NEdit** | GTK 2 / Motif | Immediate proof-of-concept; zero-patch builds | Minimal; custom Xlib text drawing in NEdit |
| **Phase 2** | High-Value Legacy Desktop | **Sylpheed**, **Xournal**, **DDD**, **XmGrace** | GTK 2 / Motif | Eliminates distro GTK 2 & X11 holdouts | Bundled widgets (`Xbae`), Cairo canvas, `GtkSpell` |
| **Phase 3** | Modern GTK 3/4 Stepping Stones | **Mousepad**, **Transmission**, **Audacious (GTK)** | GTK 3 / GTK 4 | Stresses `GApplication`, `GMenu`, & subclassing | `GtkSourceView`, CSS styling approximations |
| **Phase 4** | Legacy GIMP ("KIMP 2.10") | **GIMP 2.10** | GTK 2 + GEGL/Babl | Major milestone: full creative suite on Qt 6 | Heavy `GdkPixbuf`, custom docks, tablet/XInput |
| **Phase 5** | Modern "KIMP 3.0" | **GIMP 3.0** | GTK 3 + GEGL/Babl | Ultimate showcase: modern GIMP unmodified on Qt 6 | Done: GIMP 3.2.8 packaged (`gimp-qtify`) |
| **Phase 6** | Other Legacy X Toolkits | **xcolmix**, **mancala**, **xwatch**, **xplot**, **kali** (XForms); XView's own clients | XForms / XView (in `motif-on-qt`) | Lets distributions drop `libforms` (and gives XView programs a home again) | XForms done (the genuine library, with `fdesign`); XView done (the genuine library; its clients packaged) |

---

## Phase 1: Quick Legacy Wins (Immediate Proof-of-Concept)
**Goal:** Establish working `PKGBUILD` templates and automated headless screenshot tests (`GTKQT_SCRIPT` / `MOTIFQT_SCRIPT`) for simple, single-window C applications.

* **Asunder (GTK 2):** Uses standard `GtkDialog`, `GtkTreeView`, `GtkProgressBar`, and `GtkEntry`. Zero third-party GTK wrapper dependencies.
* **Galculator (GTK 2):** Tests `GtkTable` / `GtkGrid` button layouts, `GtkMenuBar`, and basic widget styling.
* **NEdit / XNEdit (Motif):** Validates `XmText`, `XmRowColumn` menus, `XmFileSelectionBox`, and `XmDrawingArea` custom text rendering.
* **DDD — Data Display Debugger (Motif):** High practical appeal for C/C++ developers on Wayland who want to avoid XWayland scaling artifacts.

---

## Phase 2: High-Value Legacy Desktop Holdouts
**Goal:** Target larger, multi-pane applications that are the primary reason distributions like Arch, KaOS, Fedora, and Debian still maintain legacy `gtk2` or `openmotif` packages.

* **Sylpheed (GTK 2):** A full-featured C email client. Exercises complex `GtkTreeStore` folder hierarchies, multi-pane `GtkPaned` layouts, and `GtkTextView`. *(Tip: Build with `--disable-gtkspell` first).*
* **Xournal (GTK 2):** Classic PDF annotator. Stress-tests `GtkDrawingArea` with Cairo rendering, custom toolbars, and pointer event translation.
* **XmGrace (Motif):** Ubiquitous scientific plotting tool. Tests `XmForm` constraint geometry and requires checking compatibility with its internal `XbaeMatrix` spreadsheet widget.

---

## Phase 3: Modern GTK 3 & GTK 4 Stepping Stones
**Goal:** Validate modern GLib/GIO integration (`GtkApplication`, `GMenuModel`, `GActionMap`, and `GtkBuilder` XML) before tackling GIMP's massive codebase.

* **Transmission GTK (GTK 3 & GTK 4):** Clean, idiomatic C codebase. Ideal for testing `GtkHeaderBar`, `GtkStack`, `GtkApplicationWindow`, and `GMenu` integration with Qt's native menu bars.
* **Mousepad (GTK 3):** Tests `GtkSourceView` (a complex third-party `GtkTextView` subclass) and modern dialog conventions. *Done (0.5.10, with GtkSourceView 4.8.4 built in): packaged for every distribution here; see mousepad/README.md.*
* **Audacious — GTK UI (GTK 2/3):** Since Audacious also ships a native Qt 6 interface, compiling its GTK interface via `gtk-made-qt` provides an exact side-by-side visual and functional benchmark. *Done (4.6.1): a comparison only, not packaged (distributions already ship the Qt interface). Screenshots and numbers in gtk-made-qt's README.*

---

## Phase 4: The "KIMP 2.10" Milestone (GIMP 2.10 on GTK 2)
**Goal:** Recompile GIMP 2.10 against Qt 6 without modifying GIMP's upstream C source code. Targeting 2.10 first avoids GTK 3 CSS engine dependencies while exercising the core `libgimpwidgets` stack.
Historical KIMP from 1998: https://krita.org/en/posts/2009/the-history-of-kimageshop-krayon-krita/

### Critical Subsystem Checklist for GIMP 2.10
1. **`GdkPixbuf` Completeness:** GIMP relies heavily on `GdkPixbuf` for tool icons, brushes, patterns, cursors, and splash screens (scaling, compositing, subpixbufs, and PNG/XPM loaders).
2. **Custom Widget Subclassing (`G_DEFINE_TYPE`):** `libgimpwidgets` defines dozens of custom subclasses (`GimpColorButton`, `GimpScaleEntry`, `GimpRuler`, `GimpPreviewArea`).
3. **Dockable Dialogs & Panes:** GIMP's multi-window and single-window dockable tab system (`GimpDockbook`, `GimpPanedBox`) relies on drag-and-drop (`gtk_drag_source_set` / `gtk_drag_dest_set`) and `GtkNotebook` tab reordering.
4. **Canvas & Input Devices (`GimpDisplayShell`):** Uses Cairo inside `GtkDrawingArea` alongside `GdkDevice` queries for stylus pressure and extended input devices.

---

## Phase 5: Modern "KIMP 3.0" (GIMP 3.0 on GTK 3)
**Goal:** Build GIMP 3.0 unmodified against Qt 6.

*Done (GIMP 3.2.8, package `gimp-qtify`): built for every distribution here
and compared with GIMP on real GTK 3 (painting, docks, dialogs, Open and
Export, Python plug-ins); see gimp/README.md. Ubuntu 26.04 / Debian forky
or newer.*

### Additional Requirements Beyond GIMP 2.10
* **GTK 3 CSS Styling & Layout:** GIMP 3 relies heavily on `GtkCssProvider` for dark-theme toolbars, compact dock spacing, and custom widget states. Expanding `gtk-made-qt`'s CSS parser to map basic padding, border, and background properties to Qt Style Sheets (QSS) or `QProxyStyle` will be essential for usability.
* **Modern GDK APIs:** `GdkDisplay`, `GdkMonitor`, and `GdkSeat` queries used for multi-monitor color management and high-DPI canvas scaling.
* **Multi-Item Selection & Modern Dialogs:** `GtkFileChooserNative`, `GtkPopover`, and updated `GtkTreeView` multi-selection behaviors.

---

## Phase 6: Other Legacy X Toolkits (XForms and XView on `motif-on-qt`)
**Goal:** Run unmodified XForms and XView programs on `motif-on-qt` (link
names `forms`, `xview`, `olgx`), so that distributions can retire one more
X11-only library. Athena (libXaw) is already covered. Both toolkits turned
out to run best as their genuine libraries on motif-on-qt's Xlib, as
libXaw does, rather than as shims over Qt widgets.

**Why it matters:** Debian still ships XForms 1.2.4 (source package
`libforms`) only for a handful of small programs. If those build unmodified
against `motif-on-qt`, `libforms` has no reason left to stay. XView was
dropped from Debian years ago; its programs have no toolkit to build
against at all, so motif-on-qt gives them one.

### XForms targets (all in Debian sid, `Build-Depends: libforms-dev`)
Every Debian package that builds against XForms today:

| Program (Debian version) | What it is | What it exercises |
| --- | --- | --- |
| **xcolmix** 1.07 | Colour mixer | Sliders, buttons, colour objects; smallest, first target |
| **mancala** 1.0.3 | Board game | Forms generated by `fdesign` (C code from `.fd` files) |
| **xwatch** 2.11 | Log-file watcher | Text browser, timers, file I/O callbacks |
| **xplot** 1.19 | 2-D plot viewer (TCP traces) | Canvas/free objects, zoom and mouse interaction |
| **kali** 3.1 | Symmetry-pattern drawing tool | Drawing on a canvas, menus, buttons |

Order: xcolmix → mancala → xwatch → xplot → kali. Sources come from
deb.debian.org like the other recipes.

*Done: all five are packaged for every distribution here (see their
READMEs). Rather than growing the thin shim, motif-on-qt now builds the
genuine XForms 1.2.4 library, unmodified, on its Xlib (the way it runs
libXaw), so XForms programs get the whole API and look as on X11;
side-by-side screenshots with real XForms are in motif-on-qt's README.*

**Stretch goal:** `fdesign`, XForms' own form designer (from the toolkit's
source, Debian's `libforms-bin`): running the toolkit's own designer
unmodified on Qt is the XForms counterpart of building GIMP. *Done: it
comes with motif-on-qt (`/usr/lib/motif-on-qt/bin/fdesign`); mancala's
build runs its `-convert`, and the designer itself runs on Qt.*

### XView targets
No current distribution package builds against XView, so start from what
ships with the toolkit: the clients in the xview 3.2p1.4 source (`clock`,
`textedit`, ...) and the examples of O'Reilly's *XView Programming
Manual*. *Done: motif-on-qt carries the genuine XView 3.2p1.4 (Cojot's
fork); `clock`, `textedit`, `cmdtool`/`shelltool` and `props` are packaged
as `xview-clients-qtify`, and the 95 programs of its `contrib/examples` build
and run.* Classic XView applications worth looking for (source availability
not yet checked): **ftptool**, **workman**, **xvgr** (the XView ancestor
of Grace, a nice pair with XmGrace) and **calentool**.

### Hurdles
* XView needed Xlib work too (the event queue length it reads directly,
  window attributes, passive grabs, X window borders, bitmap fonts for the
  OPEN LOOK glyph font) and a guard: its notifier replaces `read`,
  `select` and `fcntl` for the whole process, which Qt's threads must not
  run into.
* XForms needed only Xlib work (windows programs create themselves, an X
  event queue, the connection fd XForms waits on with `select()`, window
  manager hints): the library itself is XForms' own.
* XView builds on musl and with clang only with small fixes (three
  patches in motif-on-qt's `src/xview/patches/`).

### Later: CDE
The CDE applications (dtpad, dtcalc, dtfile, dtterm ...) are Motif
programs and fit `motif-on-qt` too; see `motif-on-qt`'s
`docs/target-applications.md` for notes. The desktop shell (dtwm, the
Front Panel) does not, on X11 or Wayland.

---

## Recommended Execution Order for `qtify`
1. **Commit `asunder-qt` and `nedit-qt` `PKGBUILD`s** as clean reference templates in `qtify`.
2. **Add CI screenshot verification** using `GTKQT_SCREENSHOT` and `MOTIFQT_SCREENSHOT` to automatically generate visual proof for the repository README.
3. **Tackle `sylpheed-qt` and `transmission-qt-shim`** to harden GTK 2 and GTK 3/4 coverage respectively.
4. **Attempt a headless build of `gimp-2.10`** (`--without-webkit` / minimal plugins) to generate a concrete list of missing `GdkPixbuf` and `GtkWidget` symbols to implement next.

5. **After the GTK phases: Phase 6**, XForms first (xcolmix, then the rest of Debian's `libforms` users), then XView; FLTK and FOX after that.

---

## XView applications beyond its own clients

XView runs as the genuine library, so programs need no shim work, only
whatever Xlib they use beyond what XView does. Candidates, source
availability not yet checked:

* **WorkMan** (CD player), **ftptool**, **calentool**, **xvgr** (the XView
  ancestor of Grace, a nice pair with XmGrace).
* The examples of O'Reilly's *XView Programming Manual*.

### Not targets

* **`olwm` / `olvwm`**. Window managers: they need a real X server.
* **`mailtool` / `filemgr`**. OpenWindows DeskSet programs, not part of
  XView's source.

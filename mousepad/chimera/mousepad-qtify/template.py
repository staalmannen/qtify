pkgname = "mousepad-qtify"
pkgver = "0.5.10"
pkgrel = 0
_gsvver = "4.8.4"
build_style = "gnu_configure"
configure_args = [
    "--disable-shared",
    "--enable-gtksourceview4",
    "--disable-plugin-gspell",
    "--disable-plugin-shortcuts",
]
# the release has a configure
configure_gen = []
# libmousepad is linked whole: its resources (the menus) register from a
# constructor that nothing else references
make_build_args = [
    "mousepad_LDADD=-Wl,--whole-archive,.libs/libmousepad.a,--no-whole-archive $(GLIB_LIBS) $(GMODULE_LIBS) $(GTK_LIBS)"
]
hostmakedepends = [
    "gettext-devel",
    "glib-devel",
    "intltool",
    "meson",
    "ninja",
    "pkgconf",
]
makedepends = ["fribidi-devel", "gtk-made-qt-devel", "libxml2-devel"]
provides = ["mousepad=0.5.10"]
pkgdesc = "Mousepad, the Xfce text editor (GTK 3), on Qt"
license = "GPL-2.0-or-later AND LGPL-2.1-or-later"
url = "https://docs.xfce.org/apps/mousepad/start"
# Debian's copy of the Mousepad release; GtkSourceView 4 from GNOME, built
# into the program
source = [
    f"https://deb.debian.org/debian/pool/main/m/mousepad/mousepad_{pkgver}.orig.tar.bz2",
    f"https://download.gnome.org/sources/gtksourceview/4.8/gtksourceview-{_gsvver}.tar.xz",
]
source_paths = [".", "gtksourceview"]
sha256 = [
    "6ebaf38d52bee5560d9650c52a693f8a6ed0a67d88cc938d73f7d5ce13552bad",
    "7ec9d18fb283d1f84a3a3eff3b7a72b09a10c9c006597b3fbabbb5958420a87d",
]
# what gtk-made-qt-env sets: GTK from GTK made Qt, linked statically
tool_flags = {"LDFLAGS": ["-L/usr/lib/gtk-made-qt"]}
env = {"PKG_CONFIG_PATH": "/usr/lib/gtk-made-qt/pkgconfig"}
# the static libraries are not LTO
options = ["!lto"]


# GtkSourceView: its build makes a shared library, which would take the
# name of the system's (built on GTK); Mousepad links the static archives
# it makes on the way, from the build tree
def pre_configure(self):
    gsv = self.chroot_cwd / "gtksourceview"
    b = self.chroot_cwd / "gsv-build"
    self.do(
        "meson",
        "setup",
        "gsv-build",
        "gtksourceview",
        "--prefix=/usr",
        "-Dgir=false",
        "-Dvapi=false",
        "-Dinstall_tests=false",
        "-Dgtk_doc=false",
    )
    self.do("ninja", "-C", "gsv-build", f"-j{self.make_jobs}")
    self.mkdir("gsv-pc")
    (self.cwd / "gsv-pc/gtksourceview-4.pc").write_text(
        "Name: gtksourceview-4\n"
        "Description: GtkSourceView from its build tree, for Mousepad only\n"
        f"Version: {_gsvver}\n"
        "Requires: glib-2.0 gobject-2.0 gio-2.0 gtk+-3.0 libxml-2.0 fribidi\n"
        f"Libs: -L{b}/gtksourceview -L{b}/gtksourceview/completion-providers/words"
        " -Wl,--whole-archive,-lgtksourceview-4core,-lgtksourceview-4completionwords,--no-whole-archive\n"
        f"Cflags: -I{gsv} -I{b}\n"
    )
    self.configure_env = {
        "PKG_CONFIG_PATH": f"/usr/lib/gtk-made-qt/pkgconfig:{self.chroot_cwd}/gsv-pc",
    }


# the main window, headless, with the schema from the build tree
def check(self):
    self.mkdir("check-home/schemas", parents=True)
    self.cp("mousepad/org.xfce.mousepad.gschema.xml", "check-home/schemas")
    home = self.chroot_cwd / "check-home"
    self.do("glib-compile-schemas", str(home / "schemas"))
    self.do(
        f"./{self.make_dir}/mousepad/mousepad",
        env={
            "GSETTINGS_SCHEMA_DIR": str(home / "schemas"),
            "GSETTINGS_BACKEND": "memory",
            "XDG_CONFIG_HOME": str(home),
            "QT_QPA_PLATFORM": "offscreen",
            "GTKQT_AUTOQUIT": "1500",
        },
    )


# GtkSourceView's language and style files, where only this program looks:
# the wrapper adds them after the system's data directories
def post_install(self):
    self.uninstall("usr/lib/libmousepad.a")
    self.uninstall("usr/lib/libmousepad.la")
    self.rename(
        "usr/bin/mousepad", "usr/lib/mousepad-qtify/mousepad", relative=False
    )
    self.do(
        "meson",
        "install",
        "-C",
        "gsv-build",
        "--no-rebuild",
        env={"DESTDIR": str(self.chroot_cwd / "gsv-root")},
    )
    self.install_files(
        "gsv-root/usr/share/gtksourceview-4", "usr/share/mousepad-qtify"
    )
    self.install_file(self.files_path / "mousepad", "usr/bin", mode=0o755)

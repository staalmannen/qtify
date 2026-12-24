pkgname = "gimp-qtify"
pkgver = "3.2.8"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Dcheck-update=no",
    "-Dbug-report-url=https://github.com/staalmannen/qtify/issues",
    "-Dlibbacktrace=false",
    "-Ddefault_library=shared",
    "-Dappdata-test=disabled",
    "-Dheadless-tests=disabled",
    "-Dgi-docgen=disabled",
    "-Djavascript=disabled",
    "-Dvala=disabled",
    "-Dlua=false",
]
hostmakedepends = [
    "bison",
    "flex",
    "gettext-devel",
    "glib-devel",
    "glib-networking",
    "gobject-introspection",
    "iso-codes",
    "libxslt-progs",
    "meson",
    "perl",
    "pkgconf",
    "python-gobject",
    "shared-mime-info",
]
makedepends = [
    "alsa-lib-devel",
    "appstream-devel",
    "at-spi2-core-devel",
    "babl-devel",
    "cairo-devel",
    "fontconfig-devel",
    "freetype-devel",
    "gegl-devel",
    "gexiv2-devel",
    "ghostscript-devel",
    "glib-devel",
    "gtk-made-qt-devel",
    "harfbuzz-devel",
    "json-glib-devel",
    "lcms2-devel",
    "libarchive-devel",
    "libgudev-devel",
    "libheif-devel",
    "libjpeg-turbo-devel",
    "libjxl-devel",
    "libmypaint-devel",
    "libomp-devel",
    "libpng-devel",
    "librsvg-devel",
    "libtiff-devel",
    "libwebp-devel",
    "libxcursor-devel",
    "libxmu-devel",
    "libxpm-devel",
    "linux-headers",
    "mypaint-brushes",
    "openjpeg-devel",
    "pango-devel",
    "poppler-data",
    "poppler-devel",
    "xz-devel",
    "zlib-ng-compat-devel",
]
# Python plug-ins: PyGObject; GIMP checks for glib-networking
depends = [
    "glib-networking",
    "iso-codes",
    "mypaint-brushes",
    "python-gobject",
    "qt6-qtsvg",
]
provides = ["gimp=3.2.8"]
pkgdesc = "KIMP: GIMP 3, the GNU Image Manipulation Program, on Qt"
license = "GPL-3.0-or-later AND LGPL-3.0-or-later"
url = "https://www.gimp.org"
# Debian's copy of the release (the same file as download.gimp.org's)
source = (
    f"https://deb.debian.org/debian/pool/main/g/gimp/gimp_{pkgver}.orig.tar.xz"
)
sha256 = "16a2696cadc9e03a2ef97ccb895e062f654cb2b8211fb57074db85f26646c847"
# --shared, as gtk-made-qt-env sets it: GIMP's plug-ins are programs of
# their own that call GTK, and libgimpui links it; GObject introspection
# finds GTK made Qt's GIR files for libgimpui's typelib
tool_flags = {"LDFLAGS": ["-L/usr/lib/gtk-made-qt/shared"]}
env = {
    "PKG_CONFIG_PATH": "/usr/lib/gtk-made-qt/shared/pkgconfig",
    "GI_GIR_PATH": "/usr/share/gtk-made-qt/gir-1.0",
    "GI_TYPELIB_PATH": "/usr/lib/gtk-made-qt-girepository-1.0",
}
# Chimera's own GIMP: it crashes with integer overflow traps
hardening = ["!int"]
options = ["etcfiles", "!lto"]


# upstream's tests need X and mutter; instead GIMP is started headless from
# a temporary install, on a fresh profile, until the welcome dialog and the
# main window are up (babl and GEGL would look for their modules next to
# that install's program: they are pointed at the system's)
def check(self):
    root = self.chroot_cwd / "check-root"
    home = self.chroot_cwd / "check-home"
    self.rm("check-root", recursive=True, force=True)
    self.rm("check-home", recursive=True, force=True)
    self.do(
        "meson",
        "install",
        "-C",
        self.make_dir,
        "--no-rebuild",
        "--quiet",
        "--destdir",
        str(root),
    )
    self.mkdir("check-home")
    self.do(
        str(root / "usr/bin/gimp-3.2"),
        "--no-splash",
        "--no-fonts",
        env={
            "LD_LIBRARY_PATH": str(root / "usr/lib"),
            "BABL_PATH": "/usr/lib/babl-0.1",
            "GEGL_PATH": "/usr/lib/gegl-0.4",
            "GI_TYPELIB_PATH": f"/usr/lib/gtk-made-qt-girepository-1.0:{root}/usr/lib/girepository-1.0",
            "GIMP3_DATADIR": str(root / "usr/share/gimp/3.0"),
            "GIMP3_SYSCONFDIR": str(root / "etc/gimp/3.0"),
            "GIMP3_PLUGINDIR": str(root / "usr/lib/gimp/3.0"),
            "GIMP3_DIRECTORY": str(home / "cfg"),
            "XDG_CACHE_HOME": str(home / "cache"),
            "QT_QPA_PLATFORM": "offscreen",
            "GTKQT_SCRIPT": f"wait 20000; shot {home}/check.png; quit",
        },
    )
    self.do("test", "-s", str(home / "check-1.png"))


# no headers, pkg-config files or gimptool: the development files would
# need GTK made Qt's headers to be of use; GIMP itself is started through a
# wrapper that puts GTK made Qt's typelibs first (its Python plug-ins
# import GTK 3 through them)
def post_install(self):
    self.uninstall("usr/include")
    self.uninstall("usr/lib/pkgconfig")
    self.uninstall("usr/share/gir-1.0")
    for f in (self.destdir / "usr/lib").glob("*.so"):
        self.uninstall(f"usr/lib/{f.name}")
    for f in (self.destdir / "usr/bin").glob("gimptool*"):
        self.uninstall(f"usr/bin/{f.name}")
    for f in (self.destdir / "usr/share/man/man1").glob("gimptool*"):
        self.uninstall(f"usr/share/man/man1/{f.name}")
    self.rename(
        "usr/bin/gimp-3.2", "usr/lib/gimp-qtify/gimp-3.2", relative=False
    )
    self.install_file(self.files_path / "gimp-3.2", "usr/bin", mode=0o755)

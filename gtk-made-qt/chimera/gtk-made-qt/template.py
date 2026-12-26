pkgname = "gtk-made-qt"
pkgver = "0.2.0_git202612251935"
pkgrel = 0
_commit = "1103f03a8103b093e92336fa40266fae0ff7371a"
build_style = "cmake"
configure_args = ["-DGTKQT_BUILD_EXAMPLES=OFF", "-DGTKQT_BUILD_TESTS=OFF"]
# gobject-introspection: g-ir-compiler makes the typelibs (PyGObject plug-ins)
hostmakedepends = ["cmake", "gobject-introspection", "ninja", "pkgconf"]
# libucontext: musl has no swapcontext (used by gdk_threads_enter)
# at-spi2-core-devel has ATK: libgailutil and gail.pc are built with it
makedepends = [
    "at-spi2-core-devel",
    "cairo-devel",
    "glib-devel",
    "libucontext-devel",
    "pango-devel",
    "qt6-qtbase-devel",
]
pkgdesc = "GTK 1.2/2/3/4 C API on Qt 6"
license = "LGPL-2.1-or-later"
url = "https://github.com/staalmannen/gtk-made-qt"
source = f"{url}/archive/{_commit}.tar.gz"
sha256 = "5402c7b53f8f4f2eaaa8774a34c51e434e0b319a3641636ebb67f7317ae3d1e5"
# the static archive must not hold LTO bitcode; the tests need the examples
options = ["!lto", "!check"]


def post_install(self):
    self.uninstall("usr/share/doc")


@split("devel")
def _(self):
    self.depends += [
        "at-spi2-core-devel",
        "cairo-devel",
        "glib-devel",
        "libucontext-devel",
        "pango-devel",
        "pkgconf",
        "qt6-qtbase-devel",
    ]
    # the library is only static: the archive stays in -devel
    self.options = ["!splitstatic"]
    # the static library, linker scripts, pkg-config files and gtk-config
    return self.default_devel(
        extra=[
            "usr/bin/gtk-made-qt-env",
            "usr/lib/gtk-made-qt",
            "usr/share/gtk-made-qt",
        ]
    )

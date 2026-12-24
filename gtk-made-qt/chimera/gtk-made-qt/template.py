pkgname = "gtk-made-qt"
pkgver = "0.2.0_git202612241931"
pkgrel = 0
_commit = "6a3600bcdcbccbc300b804d1bce568ed5a40d00f"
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
sha256 = "ea561d930cadb5c6e9efefbd4a55c32c6be4ea01fef63bf4a60b963a6554c1c7"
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

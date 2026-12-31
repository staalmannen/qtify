pkgname = "fltk-made-qt"
pkgver = "1.3.11_git202612311311"
pkgrel = 0
_commit = "9e4b88dd487f81b88b7ff3f35366c43978d990d5"
build_style = "cmake"
configure_args = ["-DMOTIF_ON_QT_PREFIX=/usr"]
hostmakedepends = ["cmake", "gmake", "ninja", "pkgconf"]
makedepends = [
    "libjpeg-turbo-devel",
    "libpng-devel",
    "motif-on-qt",
    "zlib-ng-compat-devel",
]
# the checks start FLTK programs, which need a font
checkdepends = ["fonts-dejavu-otf"]
# only static libraries, headers and tools, so one package: build against
# it with makedepends = ["fltk-made-qt"]
depends = [
    "libjpeg-turbo-devel",
    "libpng-devel",
    "motif-on-qt",
    "zlib-ng-compat-devel",
]
pkgdesc = "FLTK 1.3 toolkit on Qt 6, through Motif on Qt's Xlib"
license = "LGPL-2.0-only WITH FLTK-exception"
url = "https://github.com/staalmannen/fltk-made-qt"
source = f"{url}/archive/{_commit}.tar.gz"
sha256 = "07dab24b18fdfb9d70c7bc40b81a7ed26f11f8b103ce3df1c983377055ddd42f"
# the static archives must not hold LTO bitcode
options = ["!lto"]


def post_install(self):
    self.uninstall("usr/share/fltk-made-qt/doc")
    self.install_license("fltk/COPYING")

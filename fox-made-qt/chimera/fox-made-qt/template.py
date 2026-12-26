pkgname = "fox-made-qt"
pkgver = "1.6.57_git202612261204"
pkgrel = 0
_commit = "d682f6923d65f9e46cfb3c0c024036d2c9f011dc"
build_style = "cmake"
configure_args = ["-DMOTIF_ON_QT_PREFIX=/usr"]
hostmakedepends = ["cmake", "gmake", "ninja", "pkgconf"]
makedepends = [
    "bzip2-devel",
    "libjpeg-turbo-devel",
    "libpng-devel",
    "libtiff-devel",
    "motif-on-qt",
    "zlib-ng-compat-devel",
]
# the checks start FOX programs, which need a font
checkdepends = ["fonts-dejavu-otf"]
# only a static library, headers and tools, so one package: build against
# it with makedepends = ["fox-made-qt"]
depends = [
    "bzip2-devel",
    "libjpeg-turbo-devel",
    "libpng-devel",
    "libtiff-devel",
    "motif-on-qt",
    "zlib-ng-compat-devel",
]
pkgdesc = "FOX 1.6 toolkit on Qt 6, through Motif on Qt's Xlib"
license = "LGPL-2.1-or-later AND custom:fox-addendum"
url = "https://github.com/staalmannen/fox-made-qt"
source = f"{url}/archive/{_commit}.tar.gz"
sha256 = "faa88f7fc00a18de111fe3e4e95a3be8e1f00c1c9b8cac55cec50caa262a5f2d"
# the static archive must not hold LTO bitcode
options = ["!lto"]


def post_install(self):
    self.uninstall("usr/share/fox-made-qt/doc")
    self.install_license("fox/LICENSE_ADDENDUM")

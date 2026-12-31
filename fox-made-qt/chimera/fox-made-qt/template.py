pkgname = "fox-made-qt"
pkgver = "1.6.57_git202612311415"
pkgrel = 0
_commit = "d1c89b6e097c4ae95893ff4df49d338a03cc7775"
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
sha256 = "7b124e8be54e7ab2082c1ef6b12f6e37b034e96b0a923e40b2f31b55974551dc"
# the static archive must not hold LTO bitcode
options = ["!lto"]


def post_install(self):
    self.uninstall("usr/share/fox-made-qt/doc")
    self.install_license("fox/LICENSE_ADDENDUM")

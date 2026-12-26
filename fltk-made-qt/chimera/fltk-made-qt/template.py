pkgname = "fltk-made-qt"
pkgver = "1.3.11_git202612261751"
pkgrel = 0
_commit = "38410867db4ec8ec929a9500aff3635ff14fdd1b"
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
sha256 = "13ecfbadbcd495aef9e48c1c4989498158f794b77dc49475c7ff6050054c3036"
# the static archives must not hold LTO bitcode
options = ["!lto"]


def post_install(self):
    self.uninstall("usr/share/fltk-made-qt/doc")
    self.install_license("fltk/COPYING")

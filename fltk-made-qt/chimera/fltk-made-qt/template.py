pkgname = "fltk-made-qt"
pkgver = "1.3.11_git202612261843"
pkgrel = 0
_commit = "b3b5073d66a17d8a192fff5fb6c0588ba12f6862"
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
sha256 = "95bc368d72de6184d17ca4c30857c33698d453855c5223e18eab3a2226ebdd39"
# the static archives must not hold LTO bitcode
options = ["!lto"]


def post_install(self):
    self.uninstall("usr/share/fltk-made-qt/doc")
    self.install_license("fltk/COPYING")

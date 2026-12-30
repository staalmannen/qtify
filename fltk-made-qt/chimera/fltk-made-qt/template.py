pkgname = "fltk-made-qt"
pkgver = "1.3.11_git202612300425"
pkgrel = 0
_commit = "33187135ad753b301727b1fc37826bb971508da1"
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
sha256 = "9360fa62a93b2a12ec6dba132c30f7020e66bc9f7e8898e8b907d7afaab8f250"
# the static archives must not hold LTO bitcode
options = ["!lto"]


def post_install(self):
    self.uninstall("usr/share/fltk-made-qt/doc")
    self.install_license("fltk/COPYING")

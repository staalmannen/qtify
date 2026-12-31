# RPM spec for Fedora and openSUSE.
# Build: rpmbuild -ba --undefine=_disable_source_fetch fltk-made-qt.spec
%global commit 1303dcf2abe6cbc37444e12e206c5f9b1dc528a4
%global shortcommit %(echo %{commit} | cut -c1-7)
%global snapdate 202612311845
# The static archives must not hold LTO objects: programs link them with
# whatever compiler they use.
%global _lto_cflags %{nil}
%global debug_package %{nil}

Name:           fltk-made-qt
Version:        1.3.11+git%{snapdate}.%{shortcommit}
Release:        1%{?dist}
Summary:        The FLTK 1.3 toolkit on Qt 6, through Motif on Qt's Xlib
License:        LGPL-2.0-only WITH FLTK-exception
URL:            https://github.com/staalmannen/fltk-made-qt
Source0:        %{url}/archive/%{commit}/fltk-made-qt-%{commit}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  motif-on-qt-devel
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(zlib)
# the checks start FLTK programs, which need a font (a clean build root has none)
%if 0%{?suse_version}
BuildRequires:  dejavu-fonts
%else
BuildRequires:  dejavu-sans-fonts
%endif

%description
The genuine FLTK 1.3 toolkit, unmodified, built on Motif on Qt's Xlib:
FLTK programs compile unmodified and run as Qt applications (X11 or
Wayland), without libX11.

%package devel
Summary:        The FLTK 1.3 toolkit on Qt 6 - development files
Requires:       motif-on-qt-devel
Requires:       pkgconfig(libjpeg)
Requires:       pkgconfig(libpng)
Requires:       pkgconfig(zlib)
Provides:       fltk-made-qt = %{version}-%{release}

%description devel
Headers, the static libraries (-lfltk, -lfltk_images, -lfltk_forms),
fltk-config, FLTK's interface designer fluid and the fltk-made-qt-env
wrapper: run an FLTK program's build under fltk-made-qt-env to build it
against FLTK on Qt.

%prep
%autosetup -n fltk-made-qt-%{commit}

%build
cmake -B build -S . \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DMOTIF_ON_QT_PREFIX=%{_prefix} \
    -DFMQ_LIBDIR=%{_libdir}/fltk-made-qt
cmake --build build %{?_smp_mflags}

%check
ctest --test-dir build --output-on-failure

%install
DESTDIR=%{buildroot} cmake --install build
rm -rf %{buildroot}%{_datadir}/fltk-made-qt/doc

%files devel
%license LICENSE.LGPL fltk/COPYING
%doc README.md
%{_bindir}/fltk-made-qt-env
%{_includedir}/fltk-made-qt/
%{_libdir}/fltk-made-qt/
%{_datadir}/fltk-made-qt/

%changelog
* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 1.3.11+git202612311845.1303dcf-1
- Snapshot of fltk-made-qt at 1303dcf (Fl_Tree as a Qt tree view)

* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 1.3.11+git202612311530.2669cf1-1
- Snapshot of fltk-made-qt at 2669cf1 (Fl_Browser as a Qt list view)

* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 1.3.11+git202612311414.eb0959a-1
- Snapshot of fltk-made-qt at eb0959a (No dynamic_cast on program widgets (dillo, built with -fno-rtti, crashed))

* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 1.3.11+git202612311311.9e4b88d-1
- Snapshot of fltk-made-qt at 9e4b88d (Multi-line inputs and unstyled text editors are Qt plain text edits)

* Wed Dec 30 2026 staalmannen <staal1978@gmail.com> - 1.3.11+git202612302024.435218d-1
- Snapshot of fltk-made-qt at 435218d (Qt's look, menus, tooltips and dialogs only (the toolkit switches went))

* Wed Dec 30 2026 staalmannen <staal1978@gmail.com> - 1.3.11+git202612300425.3318713-1
- Snapshot of fltk-made-qt at 3318713 (Qt spinner arrows, check browser boxes, default button and tree focus)

* Sat Dec 26 2026 staalmannen <staal1978@gmail.com> - 1.3.11+git202612261843.b3b5073-1
- Snapshot of fltk-made-qt at b3b5073 (Qt menu bar, focus frame, menu button and counter arrows, dials and tree arrows)

* Sat Dec 26 2026 staalmannen <staal1978@gmail.com> - 1.3.11+git202612261751.3841086-1
- Snapshot of fltk-made-qt at 3841086 (test check fits Nimbus Sans)

* Sat Dec 26 2026 staalmannen <staal1978@gmail.com> - 1.3.11+git202612261738.33ffa38-1
- Snapshot of fltk-made-qt at 33ffa38 (FLTK 1.3.11 on motif-on-qt, with Qt's dialogs, menus, tooltips and look)

# RPM spec for Fedora and openSUSE.
# Build: rpmbuild -ba --undefine=_disable_source_fetch fox-made-qt.spec
%global commit 131c98599aa653b2c1720317db56cdbe5adab7e2
%global shortcommit %(echo %{commit} | cut -c1-7)
%global snapdate 202612312035
# The static archive must not hold LTO objects: programs link it with
# whatever compiler they use.
%global _lto_cflags %{nil}
%global debug_package %{nil}

Name:           fox-made-qt
Version:        1.6.57+git%{snapdate}.%{shortcommit}
Release:        1%{?dist}
Summary:        The FOX 1.6 toolkit on Qt 6, through Motif on Qt's Xlib
License:        LGPL-2.1-or-later
URL:            https://github.com/staalmannen/fox-made-qt
Source0:        %{url}/archive/%{commit}/fox-made-qt-%{commit}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  motif-on-qt-devel
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  bzip2-devel
# the checks start FOX programs, which need a font (a clean build root has none)
%if 0%{?suse_version}
BuildRequires:  dejavu-fonts
%else
BuildRequires:  dejavu-sans-fonts
BuildRequires:  dejavu-sans-mono-fonts
%endif

%description
The genuine FOX 1.6 toolkit, unmodified, built on Motif on Qt's Xlib:
FOX programs compile unmodified and run as Qt applications (X11 or
Wayland), without libX11.

%package devel
Summary:        The FOX 1.6 toolkit on Qt 6 - development files
Requires:       motif-on-qt-devel
Requires:       pkgconfig(libjpeg)
Requires:       pkgconfig(libpng)
Requires:       pkgconfig(libtiff-4)
Requires:       pkgconfig(zlib)
Requires:       bzip2-devel
Provides:       fox-made-qt = %{version}-%{release}

%description devel
Headers, the static library (-lFOX-1.6, -lCHART-1.6), fox-config,
reswrap, pkg-config files, FOX's demo programs (adie, calculator,
PathFinder, shutterbug) and the fox-made-qt-env wrapper: run a FOX
program's build under fox-made-qt-env to build it against FOX on Qt.

%prep
%autosetup -n fox-made-qt-%{commit}

%build
cmake -B build -S . \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DMOTIF_ON_QT_PREFIX=%{_prefix} \
    -DFMQ_LIBDIR=%{_libdir}/fox-made-qt
cmake --build build %{?_smp_mflags}

%check
ctest --test-dir build --output-on-failure

%install
DESTDIR=%{buildroot} cmake --install build
rm -rf %{buildroot}%{_datadir}/fox-made-qt/doc

%files devel
%license LICENSE.LGPL fox/LICENSE_ADDENDUM
%doc README.md
%{_bindir}/fox-made-qt-env
%{_includedir}/fox-made-qt/
%{_libdir}/fox-made-qt/
%{_datadir}/fox-made-qt/

%changelog
* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 1.6.57+git202612312035.131c985-1
- Snapshot of fox-made-qt at 131c985 (libFOX-1.6-qtlook.a: Qt's painting wins over programs' FOX redefinitions)

* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 1.6.57+git202612311537.db9b629-1
- Snapshot of fox-made-qt at db9b629 (FXList as a Qt list view)

* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 1.6.57+git202612311415.d1c89b6-1
- Snapshot of fox-made-qt at d1c89b6 (FXTextField without dynamic_cast)

* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 1.6.57+git202612311253.0ce8cc9-1
- Snapshot of fox-made-qt at 0ce8cc9 (FXTextField and unstyled FXText are Qt editors)

* Wed Dec 30 2026 staalmannen <staal1978@gmail.com> - 1.6.57+git202612302027.41cf9d9-1
- Snapshot of fox-made-qt at 41cf9d9 (Qt's look, menus, tooltips and dialogs only (the toolkit switches went))

* Wed Dec 30 2026 staalmannen <staal1978@gmail.com> - 1.6.57+git202612300628.eb3a563-1
- Snapshot of fox-made-qt at eb3a563 (Qt MDI frames and title bars, dock titles, focus frames, knob, real slider and option menu)

* Sat Dec 26 2026 staalmannen <staal1978@gmail.com> - 1.6.57+git202612261843.b5810db-1
- Snapshot of fox-made-qt at b5810db (Qt menu bar, tool bar grips, resize corner, separators and tree arrows)

* Sat Dec 26 2026 staalmannen <staal1978@gmail.com> - 1.6.57+git202612261654.578ccd8-1
- Snapshot of fox-made-qt at 578ccd8 (FOX drawn with Qt's palette and style (buttons, fields, check and radio boxes, scroll bars, sliders, tabs, headers, progress bars))

* Sat Dec 26 2026 staalmannen <staal1978@gmail.com> - 1.6.57+git202612261204.d682f69-1
- Snapshot of fox-made-qt at d682f69 (FOX's dialogs, menus and tooltips as Qt's)

* Sat Dec 26 2026 staalmannen <staal1978@gmail.com> - 1.6.57+git202612260622.d20ee12-1
- Snapshot of fox-made-qt at d20ee12 (FOX 1.6.57 on motif-on-qt, with Xft)


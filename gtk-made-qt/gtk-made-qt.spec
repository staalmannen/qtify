# RPM spec for Fedora and openSUSE.
# Build: rpmbuild -ba --undefine=_disable_source_fetch gtk-made-qt.spec
%global commit 492bec34ab16c6c841abb906e99bf5b821c83c84
%global shortcommit %(echo %{commit} | cut -c1-7)
%global snapdate 202612310850
# The static archive must not hold LTO objects: programs link it with
# whatever compiler they use.
%global _lto_cflags %{nil}

Name:           gtk-made-qt
Version:        0.2.0+git%{snapdate}.%{shortcommit}
Release:        1%{?dist}
Summary:        The GTK 1.2/2/3/4 C API on Qt 6
License:        LGPL-2.1-or-later WITH static-linking-exception AND MIT
URL:            https://github.com/staalmannen/gtk-made-qt
Source0:        %{url}/archive/%{commit}/%{name}-%{commit}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6PrintSupport)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(pango)
BuildRequires:  pkgconfig(pangocairo)
# libgailutil and gail.pc are built with ATK
BuildRequires:  pkgconfig(atk)
# g-ir-compiler makes the typelibs (PyGObject plug-ins)
BuildRequires:  gobject-introspection-devel

%description
GTK made Qt implements the GTK C API on Qt, so GTK programs compile
unmodified as plain C and run as Qt applications, without GTK.

This package has the shared library, used by programs whose plugins call
GTK themselves (XMMS, for example). Most programs link the static library
from %{name}-devel and do not need it.

%package devel
Summary:        Development files for GTK made Qt (headers, static library, gtk-config)
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       cmake(Qt6Widgets)
Requires:       cmake(Qt6PrintSupport)
Requires:       pkgconfig(glib-2.0)
Requires:       pkgconfig(cairo)
Requires:       pkgconfig(pango)
Requires:       pkgconfig(pangocairo)
Requires:       pkgconfig(atk)
Requires:       pkgconfig

%description devel
Headers, the static library, pkg-config files for gtk+-2.0, gtk+-3.0, gtk4
and gtk+ (1.2), gtk-config and the gtk-made-qt-env wrapper: run a
program's build under gtk-made-qt-env to build it against GTK made Qt.

%prep
%autosetup -n %{name}-%{commit}

%build
cmake -B build -S . \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_FLAGS_RELEASE="%{optflags}" \
    -DCMAKE_CXX_FLAGS_RELEASE="%{optflags}" \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DCMAKE_INSTALL_LIBDIR=%{_lib} \
    -DGTKQT_BUILD_EXAMPLES=OFF \
    -DGTKQT_BUILD_TESTS=OFF
cmake --build build %{?_smp_mflags}

%install
DESTDIR=%{buildroot} cmake --install build
rm -rf %{buildroot}%{_datadir}/doc/%{name}

%files
%license COPYING
%{_libdir}/libgtk-made-qt.so.0*
%{_libdir}/gtk-made-qt-girepository-1.0/

%files devel
%doc README.md
%{_bindir}/gtk-made-qt-env
%{_includedir}/gtk-made-qt/
%{_libdir}/gtk-made-qt/
%{_libdir}/pkgconfig/*.pc
%{_datadir}/gtk-made-qt/

%changelog
* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git202612310850.492bec3-1
- Snapshot of gtk-made-qt at 492bec3 (GIMP 2.10 look: tag entry hint and arrow, colour dialog radio buttons, toggles and scales)

* Wed Dec 30 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git202612301906.39b6ef0-1
- Snapshot of gtk-made-qt at 39b6ef0 (GIMP 2.10 fixes: text tool, tree columns, dock tabs, tear-off menus, colour scales, file dialog; XMMS disabled check boxes)

* Fri Dec 25 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git202612251935.1103f03-1
- Snapshot of gtk-made-qt at 1103f03 (GTK 4 list models, CSS states (focus, backdrop, positions), CSS padding/borders/margins, GIMP 2.10 fixes)

* Thu Dec 24 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git202612242132.5763619-1
- Snapshot of gtk-made-qt at 5763619 (test variables (GTKQT_SCRIPT ...) are not passed on to programs it starts, such as GIMP's plug-ins)

* Thu Dec 24 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git202612241931.6a3600b-1
- Snapshot of gtk-made-qt at 6a3600b (GIMP 3: GObject introspection typelibs for PyGObject plug-ins, recent chooser, toggle/radio actions, GTK's vfunc types (GCC 15))

* Wed Dec 23 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git202612230506.c894976-1
- Snapshot of gtk-made-qt at c894976 (Mousepad: menus from GMenuModel as GtkMenuItems, GtkSourceView support, GTK 3 box expansion, file filters by mime type, print dialog tabs, detachable notebook tabs)

* Thu Nov 26 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git202611261644.39b63c3-1
- Snapshot of gtk-made-qt at 39b63c3 (tree models through the interface, filter and sort models, cell renderer classes, GTK 3 pieces for Transmission; gtkrc and CSS)

* Thu Nov 19 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git202611191754.edaf628-1
- Snapshot of gtk-made-qt at edaf628 (Xournal: GtkLayout, GtkTextLayout, devices, clipboard targets, libgailutil)

* Wed Nov 18 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git202611181809.d7f2d73-1
- Snapshot of gtk-made-qt at d7f2d73 (Sylpheed: GTK 2 tree view, text anchors, pixbuf, bindings, accel map, status icon)

* Sat Nov 14 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git202611140923.5ebef1c-1
- Snapshot of gtk-made-qt at 5ebef1c (Galculator: builder accelerators, toggle button order, all keysyms)

* Sat Nov 14 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git202611140541.aeac975-1
- Snapshot of gtk-made-qt at aeac975 (links with libc++ where that is the system's C++ library)

* Sat Nov 14 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git20261114.ee24bf3-1
- Snapshot of gtk-made-qt at ee24bf3 (builds with Qt 6.11)

* Fri Nov 13 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git20261113.9d43612-1
- Snapshot of gtk-made-qt at 9d43612 (Asunder support)

* Thu Nov 12 2026 staalmannen <staal1978@gmail.com> - 0.2.0+git20261112.ff8aba1-1
- Snapshot of gtk-made-qt at ff8aba1

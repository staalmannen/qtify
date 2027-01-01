# RPM spec for Fedora and openSUSE.
# Build: rpmbuild -ba --undefine=_disable_source_fetch motif-on-qt.spec
%global commit 5e6f37e75b22ceb6819a9e87a1ece4d443060eee
%global shortcommit %(echo %{commit} | cut -c1-7)
%global snapdate 202701011138
# The static archive must not hold LTO objects: programs link it with
# whatever compiler they use.
%global _lto_cflags %{nil}
# only a static library: nothing to extract debug info from
%global debug_package %{nil}

Name:           motif-on-qt
Version:        0.1+git%{snapdate}.%{shortcommit}
Release:        1%{?dist}
Summary:        The Motif, Athena, Xt and Xlib C APIs on Qt 6
License:        LGPL-2.1-or-later AND MIT AND LicenseRef-XView
URL:            https://github.com/staalmannen/motif-on-qt
Source0:        %{url}/archive/%{commit}/motif-on-qt-%{commit}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  pkgconfig(libtirpc)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)

%description
Motif on Qt implements the Xt/Motif C API, and the part of Xlib Motif
programs use, on Qt 6: Motif programs compile unmodified and run as Qt
applications, without X11 or libXm. The Athena widgets (libXaw), Xmu and
the Xpm API are included, so Athena programs and programs that mix Motif
with Athena widgets build too, and so are the XForms 1.2.4 library with
its form designer, fdesign, and Sun's XView 3.2 (OPEN LOOK).

%package devel
Summary:        Headers, static library and build wrapper for Motif on Qt
Requires:       cmake(Qt6Widgets)
Requires:       pkgconfig
Requires:       pkgconfig(libtirpc)
Requires:       pkgconfig(fontconfig)
Requires:       pkgconfig(freetype2)

%description devel
Headers, the static library, linker scripts and pkg-config files for
-lXm -lXt -lX11, and the motif-on-qt-env wrapper: run a program's build
under motif-on-qt-env to build it against Motif on Qt. XForms (-lforms)
and XView (-lxview -lolgx) link the same way.

%package -n xview-clients-qtify
Summary:        XView's OPEN LOOK clients (clock, textedit, cmdtool, props) on Qt 6
License:        LicenseRef-XView
Provides:       xview-clients = 3.2

%description -n xview-clients-qtify
The programs that came with Sun's XView toolkit - clock, the textedit
editor, the cmdtool and shelltool terminals and the props workspace
properties - built against Motif on Qt: OPEN LOOK programs that run as Qt
applications, without X11.

%prep
%autosetup -n motif-on-qt-%{commit}

%build
cmake -B build -S . \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_FLAGS_RELEASE="%{optflags}" \
    -DCMAKE_CXX_FLAGS_RELEASE="%{optflags}" \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DCMAKE_INSTALL_LIBDIR=%{_lib} \
    -DMQ_BUILD_EXAMPLES=OFF \
    -DMQ_BUILD_XVIEW_CLIENTS=ON
cmake --build build %{?_smp_mflags}

%install
DESTDIR=%{buildroot} cmake --install build
rm -rf %{buildroot}%{_datadir}/doc/%{name}

%files devel
%license LICENSE.LGPL
%doc README.md
%{_bindir}/motif-on-qt-env
%{_includedir}/motif-on-qt/
%{_libdir}/motif-on-qt/
%{_libdir}/pkgconfig/motif-on-qt.pc
%{_mandir}/man1/fdesign-motif-on-qt.1*

%files -n xview-clients-qtify
%license src/xview/LEGAL_NOTICE
%{_bindir}/clock
%{_bindir}/textedit
%{_bindir}/cmdtool
%{_bindir}/shelltool
%{_bindir}/props
%{_mandir}/man1/clock.1*
%{_mandir}/man1/textedit.1*
%{_mandir}/man1/cmdtool.1*
%{_mandir}/man1/shelltool.1*
%{_mandir}/man1/props.1*
%{_datadir}/openwin/
%dir %{_sysconfdir}/X11/xview
%config(noreplace) %{_sysconfdir}/X11/xview/text_extras_menu
%config(noreplace) %{_sysconfdir}/X11/xview/ttyswrc

%changelog
* Fri Jan 01 2027 staalmannen <staal1978@gmail.com> - 0.1+git202701011138.5e6f37e-1
- Snapshot of motif-on-qt at 5e6f37e (XView: notices, lists, text items, buttons, choices, sliders, arrows and gauges as Qt widgets, in every view of a split panel; numeric field crash and focus fixes)

* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612312025.d2e831e-1
- Snapshot of motif-on-qt at d2e831e (Athena and XView menus as Qt menus; XView menu drawing removed)

* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612311844.5878114-1
- Snapshot of motif-on-qt at 5878114 (XView text subwindows and scrolling lists as Qt widgets; a Qt tree view for toolkits' trees)

* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612311550.e90caf9-1
- Snapshot of motif-on-qt at e90caf9 (XView notices and file chooser as Qt dialogs; XForms browsers and Athena List as Qt list views; XReparentWindow)

* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612311409.e77c18b-1
- Snapshot of motif-on-qt at e77c18b (Athena Text is a Qt plain text edit; Xt geometry fixes for Athena (xmessage))

* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612311253.bd070ef-1
- Snapshot of motif-on-qt at bd070ef (XForms inputs (single and multi-line) and XView text items are Qt fields; WM_TAKE_FOCUS for XView; cursor reports)

* Thu Dec 31 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612310801.500ed07-1
- Snapshot of motif-on-qt at 500ed07 (XForms popups and XView's sliders, scroll bars, menus, pushpins, drop targets and resize corners all Qt; no OPEN LOOK drawing left)

* Wed Dec 30 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612302029.f90df72-1
- Snapshot of motif-on-qt at f90df72 (Qt's look, menus, tooltips and dialogs only (the toolkit switches went))

* Wed Dec 30 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612300726.de1a5f5-1
- Snapshot of motif-on-qt at de1a5f5 (Qt's style for XForms and XView controls; Athena Paned grips)

* Wed Dec 30 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612300428.49b96b2-1
- Snapshot of motif-on-qt at 49b96b2 (Qt title bars, sub-window frames, MDI controls, dock titles and dial notches for toolkits on its Xlib)

* Sat Dec 26 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612261843.5990c4f-1
- Snapshot of motif-on-qt at 5990c4f (Qt menu bars, focus frame, tool bar grips, size grip, separators, tree arrows and dials for toolkits on its Xlib)

* Sat Dec 26 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612261653.ca91682-1
- Snapshot of motif-on-qt at ca91682 (Qt's style for toolkits on its Xlib: buttons, fields, frames, indicators, scroll bars, sliders, tabs, headers, progress bars (mq_style.h))

* Sat Dec 26 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612261202.c70f825-1
- Snapshot of motif-on-qt at c70f825 (Qt dialogs, menus and tooltips for toolkits on its Xlib (mq_dialogs.h, mq_menus.h, mq_tooltips.h))

* Sat Dec 26 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612260549.8cdb3ae-1
- Snapshot of motif-on-qt at 8cdb3ae (Xft (fontconfig, FreeType) and XKB, for FOX and xfe)

* Wed Dec 23 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612231426.0b24d22-1
- Snapshot of motif-on-qt at 0b24d22 (the genuine XView 3.2 (-lxview -lolgx), and its clients in xview-clients-qtify)

* Wed Dec 23 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612231012.b68e39d-1
- Snapshot of motif-on-qt at b68e39d (the genuine XForms 1.2.4 library and fdesign)

* Wed Nov 25 2026 staalmannen <staal1978@gmail.com> - 0.1+git202612231012.5704888-1
- Snapshot of motif-on-qt at 5704888 (Grace: bitmap clip masks, realized dialogs, Manager GCs, Xt converters)

* Wed Nov 18 2026 staalmannen <staal1978@gmail.com> - 0.1+git202611180246.24c2cc2-1
- Snapshot of motif-on-qt at 24c2cc2 (Athena widgets painted with the Qt style)

* Sat Nov 14 2026 staalmannen <staal1978@gmail.com> - 0.1+git202611142017.4b231cb-1
- Snapshot of motif-on-qt at 4b231cb (keys beyond Latin-1, input methods, desktop colours, HiDPI)

* Sat Nov 14 2026 staalmannen <staal1978@gmail.com> - 0.1+git202611141549.80f6839-1
- Snapshot of motif-on-qt at 80f6839 (XmText cursor rules)

* Sat Nov 14 2026 staalmannen <staal1978@gmail.com> - 0.1+git202611141521.54dacc6-1
- Snapshot of motif-on-qt at 54dacc6 (Athena widgets, Xmu and Xpm; DDD support)

* Sat Nov 14 2026 staalmannen <staal1978@gmail.com> - 0.1+git202611140924.cfff583-1
- Snapshot of motif-on-qt at cfff583 (the repository is now motif-on-qt)

* Sat Nov 14 2026 staalmannen <staal1978@gmail.com> - 0.1+git202611140548.421a648-1
- Snapshot of motif-on-qt at 421a648 (headers compile as C++17 with clang; links with libc++)

* Sat Nov 14 2026 staalmannen <staal1978@gmail.com> - 0.1+git20261114.491b66c-1
- Snapshot of motif-on-qt at 491b66c (builds on musl and Qt 6.11; no build directory in the tree)

* Fri Nov 13 2026 staalmannen <staal1978@gmail.com> - 0.1+git20261113.249a95f-1
- Snapshot of motif-on-qt at 249a95f

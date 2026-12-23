# RPM spec for Fedora and openSUSE.
# Build: rpmbuild -ba --define "_sourcedir $PWD" --undefine=_disable_source_fetch xplot-qtify.spec

Name:           xplot-qtify
Version:        1.19
Release:        1%{?dist}
Summary:        xplot, a simple data plotter, an XForms program built on Qt
License:        GPL-2.0-or-later
URL:            https://packages.debian.org/sid/xplot
# Debian's copy of the release (upstream is gone), and Debian's patches
Source0:        https://deb.debian.org/debian/pool/main/x/xplot/xplot_1.19.orig.tar.gz
Source1:        https://deb.debian.org/debian/pool/main/x/xplot/xplot_1.19-11.debian.tar.xz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  patch
BuildRequires:  motif-on-qt-devel
Provides:       xplot = %{version}-%{release}
Conflicts:      xplot

%description
xplot plots one- or two-dimensional data sets from files or a pipe,
with zooming, line types and blow-ups.

Built from the unmodified source (with Debian's patches) against
the XForms library of Motif on Qt: it runs as a Qt application (X11 or
Wayland) without libforms or libX11.

%prep
%setup -q -n xplot-1.19 -a 1
for p in $(grep -v '^#' debian/patches/series); do patch -p1 -i debian/patches/$p; done

%build
export CFLAGS="%{optflags}" LDFLAGS="%{?build_ldflags}"
# Motif on Qt's -lforms, -lX11 and fdesign
eval "$(motif-on-qt-env)"
printf "CC='%s'\nCFLAGS='%s'\nLIBNAME=fli\nINSTALL1=\nINSTALL2=\n" "${CC:-cc}" "-c -I.. -I. $CPPFLAGS $CFLAGS" > libfli/lib/cbuild.def && make -C src xplot CC="${CC:-cc}" PREFIX=/usr

%check
printf "0 0\n1 1\n2 4\n3 9\n" | QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=1500 ./src/xplot

%install
install -Dm755 src/xplot %{buildroot}%{_bindir}/xplot
install -Dm644 src/xplot.1 %{buildroot}%{_mandir}/man1/xplot.1
install -Dm644 xplot.help %{buildroot}/usr/share/xplot/xplot.help

%files
%license GPL
%doc xplot.README
%{_bindir}/xplot
%{_mandir}/man1/xplot.1*
/usr/share/xplot/

%changelog
* Wed Dec 23 2026 staalmannen <staal1978@gmail.com> - 1.19-1
- xplot 1.19 built against the XForms library of Motif on Qt

# RPM spec for Fedora and openSUSE.
# Build: rpmbuild -ba --define "_sourcedir $PWD" --undefine=_disable_source_fetch mancala-qtify.spec

Name:           mancala-qtify
Version:        1.0.3
Release:        1%{?dist}
Summary:        Mancala, the count-and-capture board game, an XForms program built on Qt
License:        Artistic-1.0
URL:            https://packages.debian.org/sid/mancala
# Debian's copy of the release (upstream is gone)
Source0:        https://deb.debian.org/debian/pool/main/m/mancala/mancala_1.0.3.orig.tar.gz
Source1:        mancala.desktop

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  patch
BuildRequires:  motif-on-qt-devel
Provides:       mancala = %{version}-%{release}
Conflicts:      mancala

%description
The ancient count-and-capture board game, played against a minimax
opponent: xmancala (XForms) and mancala (text).

Built from the unmodified source against
the XForms library of Motif on Qt: it runs as a Qt application (X11 or
Wayland) without libforms or libX11.

%prep
%setup -q -n mancala-1.0.3

%build
export CFLAGS="%{optflags}" LDFLAGS="%{?build_ldflags}"
# Motif on Qt's -lforms, -lX11 and fdesign
eval "$(motif-on-qt-env)"
rm -f xform.c xform.h && make mancala xmancala CC="${CC:-cc}" OPTIM="$CFLAGS $CPPFLAGS" LDOPT="$LDFLAGS" XINCDIR= XLIBDIR= XLIBS="-lforms -lX11"

%check
QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=10000 MOTIFQT_SCRIPT="wait 500; click Rules; wait 300; click Quit" ./xmancala

%install
install -Dm755 xmancala %{buildroot}%{_bindir}/xmancala
install -Dm755 mancala %{buildroot}%{_bindir}/mancala
install -Dm755 mancala-text %{buildroot}%{_bindir}/mancala-text
install -Dm644 mancala.6 %{buildroot}%{_mandir}/man6/mancala.6
ln -s mancala.6 %{buildroot}%{_mandir}/man6/xmancala.6
ln -s mancala.6 %{buildroot}%{_mandir}/man6/mancala-text.6
install -Dm644 %{SOURCE1} %{buildroot}%{_datadir}/applications/mancala.desktop

%files
%license README
%doc README RULES NEWS
%{_bindir}/xmancala
%{_bindir}/mancala
%{_bindir}/mancala-text
%{_mandir}/man6/mancala.6*
%{_mandir}/man6/xmancala.6*
%{_mandir}/man6/mancala-text.6*
%{_datadir}/applications/mancala.desktop

%changelog
* Wed Dec 23 2026 staalmannen <staal1978@gmail.com> - 1.0.3-1
- mancala 1.0.3 built against the XForms library of Motif on Qt

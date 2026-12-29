%define major 0
%define enc_major 4
%define libpackage %mklibname svt-av1 %{major}
%define devpackage %mklibname -d svt-av1

%define oname   SVT-AV1
#define snapshot 20220112

Name:           svt-av1
Version:        4.3.1
Release:        1
Summary:        Scalable Video Technology for AV1 Encoder
Group:          System/Libraries
License:        BSD 3-clause
URL:            https://github.com/AOMediaCodec/SVT-AV1
Source0:        https://github.com/AOMediaCodec/SVT-AV1/archive/refs/tags/v%{version}.tar.gz#/%{oname}-%{version}.tar.gz

BuildSystem: cmake

BuildOption(conf): -DREPRODUCIBLE_BUILDS=1
BuildOption(conf): -DSVT_AV1_LTO=ON
# Creates RunPGO; the default build does not run it or download video.
BuildOption(conf): -DSVT_AV1_PGO=ON
BuildOption(conf): -DCMAKE_BUILD_TYPE=Release

BuildRequires:  cmake
BuildRequires:  yasm
BuildRequires:  help2man
# Clang refuses to configure with SVT_AV1_PGO unless llvm-profdata exists.
# The path provide is invisible to dnf builddep.
BuildRequires:  llvm

Requires:	%{libpackage} = %{EVRD}
Obsoletes: gstreamer1.0-%{name}

%description
The Scalable Video Technology for AV1 Encoder (SVT-AV1 Encoder) is an
AV1-compliant encoder library core. The SVT-AV1 development is a
work-in-progress targeting performance levels applicable to both VOD and Live
encoding / transcoding video applications.

%package -n %{libpackage}
Summary:    SVT-AV1 libraries
Group:		System/Libraries

%description -n %{libpackage}
This package contains SVT-AV1 libraries.

%package -n %{devpackage}
Summary:    Development files for SVT-AV1
Requires:	%{name} = %{EVRD}
Requires:	%{libpackage} = %{EVRD}
Recommends: %{name}-devel-docs = %{EVRD}

%description -n %{devpackage}
This package contains the development files for SVT-AV1.

%package devel-docs
Summary:    Development documentation for SVT-AV1
BuildArch:  noarch

%description devel-docs
This package contains the documentation for development of SVT-AV1.

%prep
%autosetup -p1 -n %{oname}-%{version}

%install -a
rm -f %{buildroot}%{_libdir}/*.{a,la}

install -d -m0755 %{buildroot}/%{_mandir}/man1
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:%{buildroot}%{_libdir}
#help2man -N --help-option=-help --version-string=%{version} %{buildroot}%{_bindir}/SvtAv1DecApp > %{buildroot}%{_mandir}/man1/SvtAv1DecApp.1
help2man -N --help-option=--help --no-discard-stderr --version-string=%{version} %{buildroot}%{_bindir}/SvtAv1EncApp > %{buildroot}%{_mandir}/man1/SvtAv1EncApp.1

%files
%{_bindir}/SvtAv1EncApp
%{_mandir}/man1/SvtAv1EncApp.1*

%files -n %{libpackage}
%license LICENSE.md PATENTS.md
%doc CHANGELOG.md CONTRIBUTING.md README.md
%{_libdir}/libSvtAv1Enc.so.%{enc_major}*

%files -n %{devpackage}
%{_includedir}/%{name}
%{_libdir}/libSvtAv1Enc.so
%{_libdir}/pkgconfig/SvtAv1Enc.pc
%{_libdir}/cmake/%{oname}/*.cmake

%files devel-docs
%license LICENSE.md PATENTS.md
%doc Docs

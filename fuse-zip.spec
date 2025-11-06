%define		commit	9b01842a149d

Summary:	FUSE filesystem to mount ZIP archives with write support
Name:		fuse-zip
Version:	0.7.2
Release:	1
License:	GPL v3+
Group:		Applications/System
#Source0Download: https://bitbucket.org/agalanin/fuse-zip/downloads/?tab=tags
Source0:	https://bitbucket.org/agalanin/fuse-zip/get/9b01842a149d.tar.bz2?/%{name}-%{version}.tar.bz2
# Source0-md5:	8a6a14df10da931724bc4ee9c68ce4ae
URL:		https://bitbucket.org/agalanin/fuse-zip
BuildRequires:	libfuse-devel >= 2.7
BuildRequires:	libstdc++-devel >= 6:4.8.1
BuildRequires:	libzip-devel >= 1.0
BuildRequires:	pkgconfig
Requires:	libfuse >= 2.7
Requires:	libfuse-tools >= 2.7
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
fuse-zip is a FUSE file system to navigate, extract, create and modify
ZIP and ZIP64 archives based on libzip implemented in C++.

%prep
%setup -q -n agalanin-fuse-zip-%{commit}

%build
%{__make} \
	CXX="%{__cxx}" \
	CXXFLAGS="%{rpmcxxflags} -std=c++11" \
	LDFLAGS="%{rpmldflags}"

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT \
	bindir="%{_bindir}" \
	datarootdir="%{_datadir}" \
	mandir="%{_mandir}"

%{__rm} -r $RPM_BUILD_ROOT%{_datadir}/doc/fuse-zip

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md changelog
%attr(755,root,root) %{_bindir}/fuse-zip
%{_mandir}/man1/fuse-zip.1*

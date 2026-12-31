Summary: Implementation of ubutils
Name: ubutils
Version: 1.0.2
Release: 10%{?dist}
License: MIT
URL: https://atomgit.com/openeuler/ubutils
Source0: %{name}-%{version}.tar.gz
Patch1:  0001-ubutils-update-diagnostics-and-ID-matching.patch
Patch2:  0002-ubutils-add-new-device-IDs.patch
Patch3:  0003-ubutils-fix-slice-and-register-handling.patch

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: make

BuildRoot:      %{name}-%{version}-%{release}

%description
This implementation provides ubutils sending and reception.

%package devel
Summary:  Implementation of ubutils(UB) - Tools and header files for developers
Group:    Development/Libraries/C
BuildRequires: pkgconfig
Requires: ubutils = %{version}-%{release}

%description devel
This package is required to develop alternate clients for ubutils.

Ubutils is the basic debug tool of ubus, including setub and lsub.

%prep
%autosetup -p1 -n ubutils-%{version}

%build
rm -rf build
cmake -S . -B build \
      -DCMAKE_INSTALL_PREFIX=%{_prefix} \
      -DCMAKE_BUILD_TYPE=RelWithDebInfo
cmake --build build --config Release -- -j$(nproc)

%install
rm -rf %{buildroot}
cmake --install build --prefix=%{buildroot}%{_prefix}
install -Dpm 0644 ub.ids %{buildroot}%{_datadir}/hwdata/ub.ids
install -Dpm 0644 include/ubutils.h %{buildroot}%{_includedir}/ubutils.h
install -Dpm 0644 include/lsub-regs.h %{buildroot}%{_includedir}/lsub-regs.h

man_date=$(LC_ALL=C date -u -r setub.man '+%%B %%d, %%Y')
for man_page in setub lsub; do
    sed -e "s/@TODAY@/${man_date}/" \
        -e "s/@VERSION@/%{name}-%{version}/" \
        -e "s#@IDSDIR@#%{_datadir}/hwdata#" \
        "${man_page}.man" > "${man_page}.8"
done
install -Dpm 0644 lsub.8 %{buildroot}%{_mandir}/man8/lsub.8
install -Dpm 0644 setub.8 %{buildroot}%{_mandir}/man8/setub.8

%files
%{_bindir}/lsub
%{_bindir}/setub
%config %{_prefix}/share/hwdata/ub.ids
%{_mandir}/man8/*

%files devel
%{_includedir}/lsub-regs.h
%{_includedir}/ubutils.h

%clean
rm -rf %{buildroot}

%changelog
* Wed Dec 30 2026 qiushengming <qiushengming1@huawei.com> - 1.0.2-10
- Backport SP5 diagnostics, device IDs and reliability fixes as patches.

* Tue Oct 13 2026 zhangxinghao <zhangxinghao@kunlunit.com> - 1.0.2-1
- Init module.

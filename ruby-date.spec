%define	pkgname	date
Summary:	Ruby library for date and time handling
Name:		ruby-%{pkgname}
Version:	3.4.1
Release:	1
License:	Ruby or BSD-2-Clause
Group:		Development/Languages
Source0:	https://rubygems.org/downloads/%{pkgname}-%{version}.gem
# Source0-md5:	4ca353b3bfdf436a528ad444fc158f74
URL:		https://github.com/ruby/date
BuildRequires:	rpm-rubyprov
BuildRequires:	rpmbuild(macros) >= 1.665
BuildRequires:	ruby-devel
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Ruby library for date and time handling.

%package rdoc
Summary:	HTML documentation for Ruby %{pkgname} module
Group:		Documentation
BuildArch:	noarch

%description rdoc
HTML documentation for Ruby %{pkgname} module.

%package ri
Summary:	ri documentation for Ruby %{pkgname} module
Group:		Documentation
BuildArch:	noarch

%description ri
ri documentation for Ruby %{pkgname} module.

%prep
%setup -q -n %{pkgname}-%{version}

%build
%__gem_helper spec

cd ext/date
%{__ruby} extconf.rb
%{__make} \
	CC="%{__cc}" \
	CFLAGS="%{rpmcflags} -fPIC"

cd ../..
rdoc --ri --op ri lib ext/date
rdoc --op rdoc lib ext/date
rm -f ri/created.rid ri/cache.ri

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{ruby_vendorlibdir},%{ruby_vendorarchdir},%{ruby_specdir},%{ruby_ridir},%{ruby_rdocdir}}

cp -p lib/date.rb $RPM_BUILD_ROOT%{ruby_vendorlibdir}
install -p ext/date/date_core.so $RPM_BUILD_ROOT%{ruby_vendorarchdir}
cp -p %{pkgname}-%{version}.gemspec $RPM_BUILD_ROOT%{ruby_specdir}

cp -a ri/* $RPM_BUILD_ROOT%{ruby_ridir}
cp -a rdoc $RPM_BUILD_ROOT%{ruby_rdocdir}/%{name}-%{version}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md
%attr(755,root,root) %{ruby_vendorarchdir}/date_core.so
%{ruby_vendorlibdir}/date.rb
%{ruby_specdir}/%{pkgname}-%{version}.gemspec

%files rdoc
%defattr(644,root,root,755)
%{ruby_rdocdir}/%{name}-%{version}

%files ri
%defattr(644,root,root,755)
%{ruby_ridir}/Date
%{ruby_ridir}/DateTime
%{ruby_ridir}/Time

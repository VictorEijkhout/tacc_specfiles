# KOKKOS specfile


Summary: Kokkos, piggybacking on the PETSc install

# Give the package a base name
%define pkg_base_name kokkos
%define MODULE_VAR    KOKKOS

# Create some macros (spec file variables)
%define major_version 5
%define minor_version 3
%define micro_version 0

%define pkg_version %{major_version}.%{minor_version}.%{micro_version}

### Toggle On/Off ###
%include rpm-dir.inc                  
%include compiler-defines.inc
# include mpi-defines.inc
########################################
### Construct name based on includes ###
########################################
# include name-defines.inc
%include name-defines-noreloc-home1.inc

########################################
############ Do Not Remove #############
########################################

############ Do Not Change #############
Name:      %{pkg_name}-cuda
Version:   %{pkg_version}
BuildRoot: /var/tmp/%{pkg_name}-%{pkg_version}-buildroot
########################################

Release:   12
License:   BSD-like
Group:     Development/Numerical-Libraries
URL:       https://github.com/kokkos/kokkos
Packager:  TACC - eijkhout@tacc.utexas.edu
Source:    %{pkg_base_name}-%{pkg_version}.tgz

# Turn off debug package mode
%define debug_package %{nil}
%define _build_id_links none
%define dbg           %{nil}

# new horizon settings
%global __brp_check_rpaths %{nil}
%define __brp_mangle_shebangs %{nil}
%undefine _annotated_build
%global build_cflags   -O2
%global build_cxxflags -O2
%global build_fflags   -O2
%global build_ldflags  %{nil}


%package %{PACKAGE}
Summary: The package RPM
Group: Development/Tools
%description package
This is the long description for the package RPM...

%package %{MODULEFILE}
Summary: Kokkos local binary install
Group: System Environment/Base
%description modulefile
This is the long description for the modulefile RPM...

%description
Kokkos is a portal CPU/GPU programming model

#---------------------------------------
%prep
#---------------------------------------

%setup -n %{pkg_base_name}-%{pkg_version}

#---------------------------
%if %{?BUILD_MODULEFILE}
#---------------------------
  #Delete the module installation directory.
  rm -rf $RPM_BUILD_ROOT/%{MODULE_DIR}
#--------------------------
  %endif
  # BUILD_MODULEFILE |
#--------------------------

#---------------------------------------
%build
#---------------------------------------


#---------------------------------------
%install
#---------------------------------------

# Setup modules
%include system-load.inc
module purge

%include compiler-load.inc

echo "Building the package?:    %{BUILD_PACKAGE}"
echo "Building the modulefile?: %{BUILD_MODULEFILE}"

#------------------------
%if %{?BUILD_PACKAGE}
#------------------------

  rm -rf $RPM_BUILD_ROOT/%{INSTALL_DIR}
  mkdir -p $RPM_BUILD_ROOT/%{INSTALL_DIR}
  mkdir -p $RPM_BUILD_ROOT/%{MODULE_DIR}
  
  #######################################
  ##### Create TACC Canary Files ########
  #######################################
  touch $RPM_BUILD_ROOT/%{INSTALL_DIR}/.tacc_install_canary
  #######################################
  ########### Do Not Remove #############
  #######################################

  #========================================
  # Insert Build/Install Instructions Here
  #========================================
  
mkdir -p %{INSTALL_DIR}
rm -rf %{INSTALL_DIR}/*
mount -t tmpfs tmpfs %{INSTALL_DIR}

## no prereqs
module -t list | sort | tr '\n' ' '
# let's try default cuda
module load cuda
module -t list | sort | tr '\n' ' '

################ new stuff

export SRCPATH=`pwd`
export VICTOR=/admin/build/admin/rpms/frontera/SPECS/RPMtheNextGeneration
export VICTOR=/admin/build/admin/rpms/frontera/SPECS/RPMtheNextGeneration
export MAKEINCLUDES=${VICTOR}/make-support-files

# Find MrPackMod
export PATH=/admin/build/admin/rpms/frontera/SPECS/RPMtheNextGeneration/MrPackMod:${PATH}
export PYTHONPATH=/admin/build/admin/rpms/frontera/SPECS/RPMtheNextGeneration:${PYTHONPATH}

pushd ${VICTOR}/makefiles/%{pkg_base_name}

HOMEDIR=/admin/build/admin/rpms/frontera/SOURCES \
    PACKAGEVERSION=%{pkg_version} \
    PACKAGEROOT=/tmp \
    BUILDDIRROOT=/tmp \
    SRCPATH=${SRCPATH} \
    INSTALLPATH=%{INSTALL_DIR} \
    MODULEDIR=$RPM_BUILD_ROOT/%{MODULE_DIR} \
mpm.py -j 20 -c Configuration.cuda install

popd

################ end of new stuff

chmod -R g+rX,o+rX %{INSTALL_DIR}
# Copy installation from tmpfs to RPM directory
ls %{INSTALL_DIR}
cp -r %{INSTALL_DIR}/* $RPM_BUILD_ROOT/%{INSTALL_DIR}/

rm -rf /tmp/build-${pkg_version}*

umount %{INSTALL_DIR}
  
ls $RPM_BUILD_ROOT/%{INSTALL_DIR}/

#-----------------------  
%endif
# BUILD_PACKAGE |
#-----------------------


#---------------------------
%if %{?BUILD_MODULEFILE}
#---------------------------

  mkdir -p $RPM_BUILD_ROOT/%{MODULE_DIR}
  
  #######################################
  ##### Create TACC Canary Files ########
  #######################################
  touch $RPM_BUILD_ROOT/%{MODULE_DIR}/.tacc_module_canary
  #######################################
  ########### Do Not Remove #############
  #######################################
  
#--------------------------
  %endif
  # BUILD_MODULEFILE |
#--------------------------


%files %{PACKAGE}
  %defattr(-,root,install,-)
  %{INSTALL_DIR}

%files %{MODULEFILE}
  %defattr(-,root,install,-)
  %{MODULE_DIR}

#---------------------------------------
%clean
#---------------------------------------
rm -rf $RPM_BUILD_ROOT

%changelog
* Thu Nov 19 2026 eijkhout <eijkhout@tacc.utexas.edu>
- release 12: file system fix
* Thu Nov 12 2026 eijkhout <eijkhout@tacc.utexas.edu>
- release 11: 5.3.0
* Thu Aug 20 2026 eijkhout <eijkhout@tacc.utexas.edu>
- release 10: 5.2.1
* Mon Jun 17 2025 eijkhout <eijkhout@tacc.utexas.edu>
- release 8: s3 conflict
* Thu Jun 12 2025 eijkhout <eijkhout@tacc.utexas.edu>
- release 7: split off omp, more env variables.
* Sun May 18 2025 eijkhout <eijkhout@tacc.utexas.edu>
- release 6:4.6
* Thu Mar 13 2025 eijkhout <eijkhout@tacc.utexas.edu>
- release 5: adding sycl
* Mon Jan 29 2024 eijkhout <eijkhout@tacc.utexas.edu>
- release 3 : omp & cuda versions
* Tue Oct 03 2023 eijkhout <eijkhout@tacc.utexas.edu>
- release 2: version 4, new spec make structure
* Fri Apr 01 2022 eijkhout <eijkhout@tacc.utexas.edu>
- release 1: initial release

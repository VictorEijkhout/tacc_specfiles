#!/bin/bash

mkdir -p ls6_specfiles
##
## Customize based specfile (based on frontera)
## to a machine-specific specfile
##
for s in *.spec ; do
    ## restore CUDAFLAG -c
    cat $s \
	| sed \
	    -e 's/frontera/ls6/' \
	    -e 's/PETSCCUDAFLAG//' \
	    -e '/noreloc/s/name-defines.*$/name-defines-noreloc-scratch.inc/' \
	    -e '/FRONTERA/d' \
	    -e '/HORIZON/d' \
	    -e '/LS6/s/LS6 //' \
	    -e '/^STAMPEDE3/d' \
	    -e '/^VISTA/d' \
	    -e '/cuda-defines/d' \
	    -e 's/GCCDEF/13/' \
	    -e 's/GCCMIN/9/' \
	    -e 's/CMAKEMIN/3.21/' \
	> ls6_specfiles/$s
done

##
## Declare known compiler/mpi/cuda versions
## Example g11,j21_5,k128 = gcc/11, intel/21.5, cuda/12.8
##
## Compiler names:
## g : gcc
## i : intel
## n : nvidia
## MPI names:
## j : intel mpi
## o : openmpi
##
## For the numerical designations, see the
## compiler-defines.inc and mpi-defines.inc files on each system
##
## NOTE
# there is a gcc 15.2 but it has not impi
# gcc 16 is uninstallable
cat install.sh \
    | sed -e 's/frontera/ls6/' -e 's/COMPILERS/i19,j19_0 i241,j21_12 i253,j21_17 i261,j21_18 g112,j19_0 g132,j21_12/' \
    > ls6_specfiles/install.sh

cd ls6_specfiles
chmod +x install.sh

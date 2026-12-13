---
title: Installing runko on HILE
---

[Back to Main Page: Joonas Nättilä](/)

# Installing runko on HILE

This note covers installing [runko](https://github.com/hel-astro-lab/runko) on the University of Helsinki's `hile` cluster and running it with SLURM. It assumes you can already connect with `ssh hile`; see [HILE cluster login](hile_cluster_login.html) for setting that up.

---

## Cloning runko

First, we need to clone the `runko` repository to your `hile` storage space. All simulation files that need to be accessed by the compute nodes have to reside in the `vakka` disk space. Therefore, we will also install all of your scripts there.

Move to the `vakka` work disk space, and clone the `runko` repository:

```bash
cd /wrk-vakka/users/$USER
git clone --recursive git@github.com:hel-astro-lab/runko.git
```
---

## Modules

Next, we will automate the loading of the necessary HPC modules on `hile`. The `runko` repository provides a ready-made module setup file that we can link to the home directory.

```bash
ln -s /wrk-vakka/users/$USER/runko/archs/modules ~/modules
```

After this, we can load the required modules with

```bash
module use ~/modules
module --ignore_cache avail
module load runko
```

The module also sets all the compiler and Python directories needed by the code.

----

## Virtual Python environment

Next, we need to initialize our own Python virtual environment. You need to have the correct modules (defined above) loaded.

First, we need to create a directory for storing the virtual Python packages with
```bash
cd /wrk-vakka/users/$USER
mkdir venvs
cd venvs
python3 -m venv runko-cray
```

Then, activate the environment with
```bash
source runko-cray/bin/activate
```
after which you should see the terminal prompt change to
```text
(runko-cray) username@hile:~$
```

Note that the runko module file activates the Python environment automatically the next time you load it.

Then, we can install the Python requirements (stored and reloaded automatically when we log in and activate the venv) with

```bash
MPICC="cc -shared" pip3 install --no-cache-dir --no-binary=mpi4py mpi4py
pip3 install h5py scipy matplotlib numpy
```

The `mpi4py` package needs to be installed separately because the MPI from `cray-python` is configured incorrectly (its modules are compiled with GCC, not CC).

The computing environment is now ready for compilation and regular use. It can be loaded at every login by issuing `module load runko`.

---

## Compiling runko

Next, we can compile `runko` using our new modules. First, move to the `runko` directory

```bash
cd $RUNKODIR
```

It is also recommended to modify `runko/CMakeLists.txt` and activate `hile`-specific compiler flags by adding (around line 30):

```cmake
set(CMAKE_CXX_FLAGS_RELEASE "-Ofast -flto -ffp=4 -march=znver3 -mtune=znver3 -fopenmp -fsave-loopmark")
```

We can then compile the code with

```bash
mkdir build
cd build
CC=cc CXX=CC cmake -DPython_EXECUTABLE=$(which python3) -DCMAKE_BUILD_TYPE=Release ..
make -j4
```
after which you should see the compilation take place and the tests being run. Note that CMake will not find the correct Cray compilers if they are not provided via the prefix `CC=c-compiler CXX=c++-compiler` before the `cmake` call.

---

## Submitting an example SLURM job

The code can be run by, e.g., submitting an example SLURM job in the shock project directory

```bash
cd $RUNKODIR
cd projects/pic-shocks
cd jobs
```
and submitting the example job
```bash
sbatch 1dsig3.hile
```

with the content of `1dsig3.hile` being something like

```bash
#!/bin/bash
#SBATCH -J 1ds3
#SBATCH -C c
#SBATCH --output=%J.out
#SBATCH --error=%J.err
#SBATCH -c 1                   # cores per task
#SBATCH --ntasks-per-node=32  # 128 for amd epyc romes
#SBATCH -t 00-03:00:00         # max run time
#SBATCH --nodes=1              # nodes reserved
#SBATCH --mem-per-cpu=7G       # max 7G/128 cores
#SBATCH --distribution=block:block

# SBATCH --exclude=  # exclude some nodes
# SBATCH --nodelist= # white list some nodes

module load libfabric

# HILE-C node list
# x3000c0s14b1n0,x3000c0s14b2n0,x3000c0s14b3n0,x3000c0s14b4n0,x3000c0s16b1n0,x3000c0s16b2n0,x3000c0s16b3n0,x3000c0s16b4n0,x3000c0s18b1n0,x3000c0s18b2n0,x3000c0s18b3n0,x3000c0s18b4n0

# specific environment variable settings
export OMP_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=true
export HDF5_USE_FILE_LOCKING=FALSE

# Cray optimizations
export MPICH_OFI_STARTUP_CONNECT=1  # create mpi rank connections in the beginning, not on the fly
export FI_CXI_DEFAULT_TX_SIZE=16384 # 4096 # increase max MPI msgs per rank
# export FI_CXI_RDZV_THRESHOLD=16384 # same but for slingshot <2.1
export FI_CXI_RX_MATCH_MODE=hybrid # in case hardware storage overflows, we use software mem

# export FI_OFI_RXM_SAR_LIMIT=524288 # mpi small/eager msg limit in bytes
# export FI_OFI_RXM_BUFFER_SIZE=131072 # mpi msg buffer of 128KiB

# go to working directory
cd $RUNKODIR/projects/pic-shocks/

srun --mpi=cray_shasta python3 pic.py --conf 1dsig3.ini   # Cray
```

This uses `hile` to run a job in the CPU queue (`-C c`) on one node (`--nodes=1`) with 32 cores (`--ntasks-per-node=32`).

Note that the job script needs to include `module load libfabric`, which replaces the `libfabric` module with the newer version located on the compute node.

---

## Basic SLURM commands

You can check the status of the SLURM queue with
```bash
squeue
```

and the status of your own jobs with

```bash
sacct
```

Sometimes you might also need information about the available partitions, which can be accessed with
```bash
sinfo -M all
```

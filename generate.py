#!/usr/bin/env python3

from qmclib import *
import numpy as np


params = duct("configs/template.json")

params.title = "Test"
params.nstep = 100  # number of steps
params.nblk = 50  # number of blocks
params.nblkeq = 5  # number of equilibration blocks
params.nopt_iter = 25  # number of optimization iterations

params.add_diag = 0.0001  # diagonal shift (optimized if >0, fixed if <0)
params.delta = 3.5  # step size
params.p_var = 0.2  # energy - variance mixing parameter

params.nconf = 0  # number of configurations (DMC only)
params.nconf_new = 0  # number of VMC configurations to be saved
params.nloc = -8  # gaussian sum potential
params.gs_ndim = 2  # two-dimensional potential
params.gs_scale = 1  # global scaling multiplier
params.gs_vb = 0.0  # bias potential leveling in Hartree atomic units
params.gs_npot = 2  # number of potentials (or sublattices)

# the following Gaussian parameters are given for gs_npot potentials:
#   general formula f(x,y) = v0*exp(- ((x^2+y^2)/rho^2)^s)
params.gs_v0 = [-5, 0.5]  # Gaussian amplitudes in Hartree atomic units
params.gs_rho = [4.0, 1.0]  # Gaussian widths in Hartree atomic units
params.gs_s = [2.0, 1.0]  # stiffness parameters

params.gs_cent = [[[0, 1], [1, 0], [-1, 0], [0, -1]], [[0, 0]]]  # potential centers
params.gs_ncent = [len(c) for c in params.gs_cent]  # number of potential centers

params.hsf_nf = 0  # number of step functions

params.ndim = 2  # two-dimensional system
params.nctype = 1  # single center type for Jastrow factor
params.znuc = [1]  # nuclear charge at each center type
params.ncent = 4  # number of centers
params.cent = [[0, 1], [1, 0], [-1, 0], [0, -1]]  # centers list
params.iwctype = [1] * params.ncent  # type of each center

params.nbasis = 4  # number of basis functions
params.floating_gauss_cent = [
    [0, 1],
    [1, 0],
    [-1, 0],
    [0, -1],
]  # Gaussian basis centers
params.floating_gauss_width = [0.5] * params.nbasis  # Gaussian basis widths

params.inum_orb = 0
params.ndet = 1  # number of determinants

params.nelec = 4  # number of electrons
params.nup = 2  # number of spin-up electrons

params.norb = 4  # number of "defined" orbitals (can be larger than nelec)
params.lo = [-1] * params.norb
params.ipivot = [0] * params.norb
params.iworbd = [[1, 2, 1, 2]]  # Orbital indices of electrons for each determinant
# Spin-up and spin-down electrons are defined respectively. The lowest-energy
# orbitals are chosen for both spin up and spin down electrons assuming we have
# four tight-binding orbitals independent of spin.


params.nparmo = [
    0,
    0,
    params.nbasis,
]  # number of optimized parameters for Gaussian basis fns (x, y and width)
params.iwo = [
    [],
    [],
    list(range(1, params.nbasis + 1)),
]  # indices of Gaussian basis fns for each parameter (x, y and width)
params.norb_constraints = [
    0,
    0,
    0,
]  # number of constraints for Gaussian basis fns (x, y and width)
params.orb_constraints = [
    [],
    [],
    [],
]  # constraint information for Gaussian basis fns (x, y and rho)

nparm_vals = get_vals(
    params,
    [
        "nparml",
        "nparma",
        "nparmb",
        "nparmc",
        "nparmf",
        "nparmcsf",
        "nparms",
        "nparmg",
        "nparmo",
    ],
)
params.NPARM = int(np.sum([np.sum(np.abs(x)) for x in nparm_vals]))
params.iwbase = [0] * (params.NPARM - params.nparml)

# https://docs.truba.gov.tr/TRUBA/kullanici-el-kitabi/arf/arf-genel-bilgileri.html
slurm = duct(
    {
        "header": "\n#!/bin/bash\n#SBATCH --time=3-00:00:00\n#SBATCH --output=slurm-%j.out\n#SBATCH --error=slurm-%j.err\n#SBATCH -C weka\n#SBATCH --nodes=1\n",
        "extra": '\necho "SLURM_NODELIST $SLURM_NODELIST"\necho "NUMBER OF CORES $SLURM_NTASKS"\n',
        "partition": "orfoz",
    }
)

# command for performing a VMC optimization
run_cmd = "mpirun champ_mpi.exe -m vmc_mov1_mpi -i $fin 1> $fout 2> $ferr"

# use tight-binding orbital coefficients
# 1 2
# 3 4
h = [[0, -1, -1, 0], [-1, 0, 0, -1], [-1, 0, 0, -1], [0, -1, -1, 0]]
[w, v] = np.linalg.eigh(h)
coef = v.T

np.savetxt(".coef", coef)

run = QMCRun(
    params=params,
    path="run",
    run_type="vmc",
    run_cmd=run_cmd,
    slurm_header=slurm.header,
    slurm_extra=slurm.extra,
    slurm_job_name="run",
    slurm_partition=slurm.partition,
    slurm_num_nodes=1,
    slurm_num_cpus=55,
    add_files=[[".coef", "orb_dot_coef"]],
)

run.make()

os.remove(".coef")

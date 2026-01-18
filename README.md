# champ-input-generator

Demonstration of input generation for VMC calculations via CHAMP code

## Purpose

This repository provides a minimal, reproducible CHAMP input-generator example. The focus is correctness of input generation and a stable runtime test case, not physical realism of the model.

## Model

It is a 4-electron system with 2 spin-up and 2 spin-down electrons.

The geometry is a finite square lattice consisting of four lattice sites.

The external potential can be defined by single Gaussians implemented in [this fork](https:///github.com/g1obal/CHAMP). Alternatively, more complex potentials can be defined by sums of sublattice Gaussians implemented in [my fork](https://github.com/cinarn/CHAMP) (see Ref. [1] for details). In this repository, the latter is used as a demonstration.

The external potential consists of four attractive wells centered at the lattice sites and one repulsive Gaussian barrier located at the center of the square.

### Trial wavefunction

The CHAMP code uses trial wavefunctions in Slater–Jastrow form as described in Ref. [2],

$$
\psi(\vec R) = \exp(J(\vec R))\, D(\vec r_1, \dots, \vec r_{N_\uparrow})\, D(\vec r_{N_\uparrow+1}, \dots, \vec r_N)
$$

Jastrow factors involving e–n, e–e, and e–e–n interactions are described by polynomial forms following the work of Güçlü et al. (2005) [3].

In this example, tight-binding (TB) single-particle orbitals are used to construct the Slater determinants. The tight-binding model is used only to generate trial orbitals and does not define the Hamiltonian employed in the QMC simulation.

### Centers

- `gs_cent` defines the external potential centers.
- `cent/znuc` define geometry centers used as anchors for basis and Jastrow terms; they do not represent physical nuclei in this example.

## References

[1] Çınar, M. N. (2024, December). _Modelling of moiré superlattices of heterobilayer structures using continuum quantum Monte Carlo methods_. PhD thesis, Izmir Institute of Technology.

[2] Foulkes, W. M. C., Mitas, L., Needs, R. J., & Rajagopal, G. (2001). Quantum Monte Carlo simulations of solids. _Reviews of Modern Physics_, 73(1), 33–83. https://doi.org/10.1103/RevModPhys.73.33

[3] Güçlü, A. D., Jeon, G. S., Umrigar, C. J., & Jain, J. K. (2005). Quantum Monte Carlo study of composite fermions in quantum dots: The effect of Landau-level mixing. _Physical Review B_, 72(20), 205327. https://doi.org/10.1103/PhysRevB.72.205327

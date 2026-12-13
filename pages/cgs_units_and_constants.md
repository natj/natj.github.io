---
title: CGS units and constants
---

<style>hr { margin: 2em 0 1.5em; }</style>  <!-- section spacing, this page only -->

[Back to Main Page: Joonas Nättilä](/)

## CGS units and constants

The CGS unit system uses the centimetre, gram, and second as its base units. This page lists the constants of nature most often needed in astrophysics, in CGS.

```python
# typical CGS constants in python
c     = 2.99792e+10  # speed of light; cm/s
G     = 6.67430e-8   # gravitational constant; cm^3/(g*s^2)
me    = 9.10938e-28  # electron mass; g
mp    = 1.67262e-24  # proton mass; g
e0    = 4.80320e-10  # electron charge; esu
h_pc  = 6.62607e-27  # Planck constant; erg*s
sigT  = 6.65246e-25  # Thomson cross section; cm^2
sigSB = 5.67037e-5   # S-B constant; erg/(s*cm^2*K^4)
kB    = 1.38065e-16  # Boltzmann constant; erg/K
BQ    = 4.41401e13   # Schwinger field strength; G
lamC  = 2.42631e-10  # Compton wavelength; cm
Msun  = 1.989e33     # solar mass; g
pc    = 3.086e18     # parsec; cm
```


---


### Physical constants

| Quantity | Symbol | Value | Units | Base units |
|---|---|---|---|---|
| Boltzmann constant | *k*<sub>B</sub> | 1.3807 × 10<sup>−16</sup> | erg K<sup>−1</sup> | cm<sup>2</sup> g s<sup>−2</sup> K<sup>−1</sup> |
| elementary (electron) charge | *e* | 4.8032 × 10<sup>−10</sup> | esu | cm<sup>3/2</sup> g<sup>1/2</sup> s<sup>−1</sup> |
| gravitational constant | *G* | 6.6743 × 10<sup>−8</sup> | | cm<sup>3</sup> g<sup>−1</sup> s<sup>−2</sup> |
| Planck constant | *h* | 6.6261 × 10<sup>−27</sup> | erg s | cm<sup>2</sup> g s<sup>−1</sup> |
| reduced Planck constant | ħ ≡ *h*/2π | 1.0546 × 10<sup>−27</sup> | erg s | cm<sup>2</sup> g s<sup>−1</sup> |
| speed of light in vacuum | *c* | 2.9979 × 10<sup>10</sup> | | cm s<sup>−1</sup> |
| Stefan–Boltzmann constant | σ<sub>SB</sub> | 5.6704 × 10<sup>−5</sup> | erg cm<sup>−2</sup> s<sup>−1</sup> K<sup>−4</sup> | g s<sup>−3</sup> K<sup>−4</sup> |
|---|
| electron mass | *m*<sub>e</sub> | 9.1094 × 10<sup>−28</sup> | 511.00 keV/*c*<sup>2</sup> | g |
| proton mass | *m*<sub>p</sub> | 1.6726 × 10<sup>−24</sup> | 938.27 MeV/*c*<sup>2</sup> | g |
| neutron mass | *m*<sub>n</sub> | 1.6749 × 10<sup>−24</sup> | 939.57 MeV/*c*<sup>2</sup> | g |
| atomic mass unit | *u* | 1.6605 × 10<sup>−24</sup> | 931.49 MeV/*c*<sup>2</sup> | g |
| proton/electron mass ratio | *m*<sub>p</sub>/*m*<sub>e</sub> | 1836.2 | | |
|---|
| dynamic viscosity | μ | | poise | g cm<sup>−1</sup> s<sup>−1</sup> |
| kinematic viscosity | ν ≡ μ/ρ | | | cm<sup>2</sup> s<sup>−1</sup> |
|---|
| frequency of 1 eV | ν<sub>0</sub> = 1 eV/*h* | 2.4180 × 10<sup>14</sup> | | Hz |
| energy of 1 eV | *h*ν<sub>0</sub> | 1.6022 × 10<sup>−12</sup> | | erg |
| energy of 1 erg | erg | 6.2415 × 10<sup>11</sup> | 10<sup>−7</sup> J | eV |
| temperature of 1 eV | 1 eV/*k*<sub>B</sub> | 11604 | | K |
|---|
| Avogadro number | *N*<sub>A</sub> | 6.0221 × 10<sup>23</sup> | | mol<sup>−1</sup> |
| gas constant | *R* ≡ *N*<sub>A</sub>*k*<sub>B</sub> | 8.3145 × 10<sup>7</sup> | | erg K<sup>−1</sup> mol<sup>−1</sup> |

Common derived units:
- erg = g cm<sup>2</sup> s<sup>−2</sup> for energy (from *E* = *mc*<sup>2</sup>),
- dyne = g cm s<sup>−2</sup> for force,
- gauss (G) = 10<sup>−4</sup> tesla for magnetic field strength,
- esu (statcoulomb) = cm<sup>3/2</sup> g<sup>1/2</sup> s<sup>−1</sup> for charge.


---


### QED constants

Derived constants, especially in the theory of quantum electrodynamics:

| Quantity | Symbol | Value | Approx. | Base units |
|---|---|---|---|---|
| fine-structure constant | α ≡ *e*<sup>2</sup>/ħ*c* | 7.2974 × 10<sup>−3</sup> | ≈ 1/137 | |
| classical electron radius | *r*<sub>0</sub> ≡ *e*<sup>2</sup>/*m*<sub>e</sub>*c*<sup>2</sup> | 2.8179 × 10<sup>−13</sup> | | cm |
| Thomson cross-section | σ<sub>T</sub> ≡ (8π/3) *r*<sub>0</sub><sup>2</sup> | 6.6524 × 10<sup>−25</sup> | | cm<sup>2</sup> |
| electron Compton wavelength | λ<sub>C</sub> ≡ *h*/*m*<sub>e</sub>*c* | 2.4263 × 10<sup>−10</sup> | | cm |
| critical Schwinger field | *B*<sub>Q</sub> ≡ *m*<sub>e</sub><sup>2</sup>*c*<sup>3</sup>/ħ*e* | 4.4140 × 10<sup>13</sup> | | G |


---


### Astronomical constants

| Quantity | Symbol | Value | Approx. | Units |
|---|---|---|---|---|
| solar mass | *M*<sub>☉</sub> | 1.989 × 10<sup>33</sup> | | g |
| Earth mass | *M*<sub>E</sub> | 5.974 × 10<sup>27</sup> | ≈ 3 × 10<sup>−6</sup> *M*<sub>☉</sub> | g |
| Jupiter mass | *M*<sub>J</sub> | 1.899 × 10<sup>30</sup> | ≈ 10<sup>−3</sup> *M*<sub>☉</sub> | g |
| solar radius | *R*<sub>☉</sub> | 6.955 × 10<sup>10</sup> | | cm |
| Earth radius | *R*<sub>E</sub> | 6.378 × 10<sup>8</sup> | ≈ 10<sup>−2</sup> *R*<sub>☉</sub> | cm |
| Jupiter radius | *R*<sub>J</sub> | 7.149 × 10<sup>9</sup> | ≈ 10<sup>−1</sup> *R*<sub>☉</sub> | cm |
| solar luminosity | *L*<sub>☉</sub> | 3.839 × 10<sup>33</sup> | | erg s<sup>−1</sup> |
| astronomical unit (radius of Earth's orbit) | AU | 1.496 × 10<sup>13</sup> | | cm |
| parsec | pc | 3.086 × 10<sup>18</sup> | | cm |
| light-year | ly | 9.461 × 10<sup>17</sup> | | cm |
| year | yr | 3.156 × 10<sup>7</sup> | ≈ π × 10<sup>7</sup> | s |
| gravitational radius | *r*<sub>g</sub> ≡ *GM*/*c*<sup>2</sup> | 1.477 (*M*/*M*<sub>☉</sub>) | | km |
| Schwarzschild radius | *r*<sub>S</sub> ≡ 2*GM*/*c*<sup>2</sup> | 2.953 (*M*/*M*<sub>☉</sub>) | | km |
| Eddington luminosity | *L*<sub>Edd</sub> ≡ 4π*GMcm*<sub>p</sub>/σ<sub>T</sub> | 1.26 × 10<sup>38</sup> (*M*/*M*<sub>☉</sub>) | | erg s<sup>−1</sup> |


---


### Electrodynamics (Gaussian units)

Electrodynamics has several CGS unit systems. The most common is the Gaussian system, in which Maxwell's equations read

∇ × **E** = −(1/*c*) ∂**B**/∂*t* &nbsp; (Faraday's law) \\
∇ × **B** = (1/*c*) ∂**E**/∂*t* + (4π/*c*) **J** &nbsp; (Ampère–Maxwell law) \\
∇ · **E** = 4πρ &nbsp; (Gauss's law) \\
∇ · **B** = 0 &nbsp; (no monopoles)

The vacuum permittivity and permeability are dimensionless and equal to one, ε<sub>0</sub> = μ<sub>0</sub> = 1.

| Quantity | Symbol | Unit | SI conversion |
|---|---|---|---|
| electric charge | *q* | esu ≡ statcoulomb | 1 C = 2.998 × 10<sup>9</sup> statC |
| electric field | **E** | statvolt cm<sup>−1</sup> | 1 V m<sup>−1</sup> = 3.336 × 10<sup>−5</sup> statV cm<sup>−1</sup> |
| magnetic field | **B** | gauss | 1 T = 10<sup>4</sup> G |
| current | *I* | statampere ≡ esu s<sup>−1</sup> | 1 A = 2.998 × 10<sup>9</sup> statA |
| electric potential (voltage) | *V* | statvolt | 1 V = 3.336 × 10<sup>−3</sup> statV |

The factors of 2.998 come from *c* ≈ 2.998 × 10<sup>10</sup> cm s<sup>−1</sup>, and the powers of ten from m/cm = 10<sup>2</sup> and J/erg = 10<sup>7</sup>.

Electromagnetism requires a new unit dimension: charge. Charge times electric field has the same dimensions in SI and Gaussian units, *q***E** = *MLT*<sup>−2</sup>. Charge times magnetic field differs: *q***B** = *MT*<sup>−1</sup> in SI, whereas in Gaussian units **E** and **B** share dimensions, so *q***B** = *MLT*<sup>−2</sup>. In addition, in SI the quantities *B*<sup>2</sup>, *E*<sup>2</sup>, and *e*<sup>2</sup> need a dimensional constant, either ε<sub>0</sub> or 1/μ<sub>0</sub> = ε<sub>0</sub>*c*<sup>2</sup>, to be expressed in mass *M*, length *L*, and time *T*. Gaussian units need no such constant.


---


### Plasma physics

Electron gyrofrequency (*B* in G): \\
ω<sub>B</sub> ≡ *eB*/γ*m*<sub>e</sub>*c* = 1.76 × 10<sup>7</sup> *B*/γ rad s<sup>−1</sup>

Electron plasma frequency (*n*<sub>e</sub> in cm<sup>−3</sup>): \\
ω<sub>p</sub> ≡ (4π*n*<sub>e</sub>*e*<sup>2</sup>/γ*m*<sub>e</sub>)<sup>1/2</sup> = 5.64 × 10<sup>4</sup> (*n*<sub>e</sub>/γ)<sup>1/2</sup> rad s<sup>−1</sup>


---


### References

- [Principles of Astrophysics course by Alyson Brooks at Rutgers](https://www.physics.rutgers.edu/~abrooks/342/constants.html)
- [Wikipedia on CGS](https://en.wikipedia.org/wiki/Centimetre%E2%80%93gram%E2%80%93second_system_of_units)
- [ScienceWorld (Wolfram)](https://scienceworld.wolfram.com/physics/cgs.html)
- [NRL Plasma Formulary](https://tanimislam.github.io/research/NRL_Formulary_2019.pdf)

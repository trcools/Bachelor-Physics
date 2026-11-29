# Kwantummechanica II (Quantum Mechanics II)

## Tips werkcollege's

Variatonele methode; de oefeningen van H4 en 5 zijn een grote hint vooor het examen!

Sferische harmonieken niet vanbuiteen te leren, wel is $Y_{00}(\Omega) = \frac{1}{\sqrt{4\pi}}$ is handig vanbuiten te leren.

**Grote tip**: $\sqrt{1+x} \approx 1 + \frac{x}{2} + O(x^2)$

## 📂 Directory Structure

```text
Kwantum II/
├── Cursus/         # Course syllabus & textbook material
│   └── Kwantum_2.pdf
├── Examens/        # Archival exam questions & worked solutions (2007 - 2021)
├── Oefeningen/     # Exercise problem sets per chapter (H1, H2, H3, H4 & H5)
└── Theorie/        # Theoretical derivations, key proofs, and conceptual bottlenecks
    ├── Kwantum2_bewijzen_1.pdf       # Core proofs summary
    └── Moeilijkheden-kwantum-II.tex  # LaTeX notes on tricky derivations
```

---

## 📘 Topics Covered

- **Perturbation Theory**: Time-independent perturbation theory (non-degenerate & degenerate cases), fine structure of hydrogen (relativistic correction, spin-orbit coupling, Darwin term), Zeeman effect and Stark effect.
- **Variational Principle & Approximation Methods**: Ground state upper bounds, trial wavefunctions, WKB approximation, connection formulas.
- **Time-Dependent Perturbation Theory**: Transition probabilities, Fermi's Golden Rule, harmonic perturbations, emission and absorption of radiation, selection rules.
- **Scattering Theory**: Partial wave analysis, phase shifts, optical theorem, Born approximation and Lippmann-Schwinger equation.
- **Identical Particles & Many-Body Systems**: Fermions and bosons, Slater determinants, exchange interaction.

---

## 📝 Compiling the Theory Notes

To compile LaTeX notes:

```bash
cd Theorie
pdflatex Moeilijkheden-kwantum-II.tex
```

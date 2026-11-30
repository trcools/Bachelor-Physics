# Kwantummechanica II (Quantum Mechanics II)

## Tips werkcollege's

Variatonele methode; de oefeningen van H4 en 5 zijn een grote hint vooor het examen!

Sferische harmonieken niet vanbuiteen te leren, wel is $Y_{00}(\Omega) = \frac{1}{\sqrt{4\pi}}$ is handig vanbuiten te leren.

**Grote tip**: $\sqrt{1+x} \approx 1 + \frac{x}{2} + O(x^2)$

## Het examen + Te kennen leerstof

- Donderdag 21 januari: 8:30 – 11:30: Theorie-examen Groep 1
- Vrijdag 22 januari:  8:30 – 11:30: Oefeningenexamen voor iedereen
- Vrijdag 22 januari:  13:00 – 16:00: Theorie-examen Groep 2

> Voor studenten met een bijzonder statuut is extra tijd voorzien.

Oefeningenexamen: Je mag hierbij de cursus gebruiken. Het is echter niet toegelaten om de cursus digitaal te raadplegen op een toestel dat toegang heeft tot het internet - deze toestellen mag je niet bijhebben tijdens het examen.

Theorie-examen:  De cursus mag (uiteraard) niet gebruikt worden.

> Er zullen geen vragen gesteld worden over volgende secties uit de cursus:
>
> Volledig hoofdstuk 1
> 2.2.4
> 2.3.7
> 2.3.8 (vanaf vergelijking 2.279, alles voor deze vergelijking is wel te kennen)
> 2.3.9
> 2.3.10
> 3.5
> 3.6.3
> 5.3 (behalve het Feynman-Hellmann theorema, dat is wel te kennen)
> 5.4.4
> 5.4.5
> 6.7
> 6.9
> 7.4.3

De theorievragen worden schriftelijk opgelost. Na een uur beginnen we met een kort mondeling deel. Hierbij worden enkele bijvragen gesteld over de eerste theorie-vraag, die meer peilen naar het algemeen inzicht in de cursus.

Als er om een bepaalde vraag uit te werken resultaten uit vorige hoofdstukken nodig zijn, dan worden die gegeven bij de opgave.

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

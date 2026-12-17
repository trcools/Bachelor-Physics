# Kwantummechanica II (Quantum Mechanics II)

## Tips werkcollege's

Variatonele methode; de oefeningen van H4 en 5 zijn een grote hint vooor het examen!

Sferische harmonieken niet vanbuiteen te leren, wel is $Y_{00}(\Omega) = \frac{1}{\sqrt{4\pi}}$ is handig vanbuiten te leren.

**Grote tip**: $\sqrt{1+x} \approx 1 + \frac{x}{2} + O(x^2)$

## Handige benaderingen voor oef en theorie:
> - $\lim_{N \to \infty}\left(1 + \frac{x}{N}\right) = e^x$
> -  $\psi (\bm r - d\bm r) \approx \psi(\bm r) -  \nabla \psi(\bm r) \cdot d\bm r$
> -  $\psi (\bm r - \delta \phi \times \bm r) \approx \psi(\bm r) -  \nabla \psi(\bm r) \cdot (\delta \phi \times \bm r)$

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

## Verzameling van de bewijzen & afleidingen

> Onderstaande checklist bevat alle bewijzen, stellingen, eigenschappen en theoretische afleidingen uit `Cursus/Kwantum_2.pdf` voor de **te kennen leerstof** (bovenstaande niet-te-kennen secties zijn weggelaten). Op basis van de 6 beschikbare theorie-examens in `Examens/` (2008, 2010, 2011, 2013, 2020, 2021) is per punt geturfd hoe vaak het gevraagd werd (`|`). Onderwerpen die vaker terugkomen ($\ge 2\times$) staan **vetgedrukt**.

- **H2 — Symmetrieën en behoudswetten in kwantummechanica**

  - [ ] **2.1.1:** Symmetrieën en behoudswetten in klassieke mechanica. Invariantie van $L$, behoud van $p_i$, algemene transformatie en rotatie rond een willekeurige as
  - [ ] **2.1.2:** Symmetrieën en behoudswetten in kwantummechanica. Bewijs $[\hat{H}, \hat{U}] = 0$, $[\hat{H}, \hat{G}] = 0$ en $\frac{d}{dt}\hat{G}_H(t) = 0$ in het Heisenbergbeeld
  - [ ] **2.1.3:** Symmetrieën en degeneratie van het energiespectrum. Bewijs dat $\hat{U}|n\rangle$ eigenvector is met zelfde $E_n$ (bv. bij rotatiesymmetrie via ladderoperatoren een volledig $(2S+1)$-voudig ontaard multiplet genereren) (`|`)
  - [ ] **2.2.1:** **Infinitesimale translaties en de momentumoperator. Eindige translaties $\hat{T}(\vec{a}) = \exp(-\frac{i}{\hbar}\hat{\vec{p}}\cdot\vec{a})$, commutator $[\hat{\vec{r}}, \hat{T}(d\vec{r}')]|\vec{r}'\rangle$ en afleiding canonische commutatierelaties $[\hat{r}_i, \hat{p}_j] = i\hbar\delta_{ij}$ en $[\hat{p}_i, \hat{p}_j] = 0$** (`||`)
  - [ ] **2.2.2:** **De momentumoperator in de configuratierepresentatie. Actieve vs. passieve translaties, afleiding $\langle\vec{r}|\hat{\vec{p}}|\psi\rangle = -i\hbar\nabla\psi(\vec{r})$ en matrixelementen $\langle\vec{r}'|\hat{\vec{p}}|\vec{r}''\rangle$** (`||`)
  - [ ] **2.2.3:** **De impulsrepresentatie. Afleiding transformatiefunctie $\langle\vec{r}'|\vec{p}'\rangle = \frac{1}{(2\pi\hbar)^{3/2}} e^{\frac{i}{\hbar}\vec{p}'\cdot\vec{r}'}$ (= genormeerde eigentoestanden van $\hat{\vec{p}}$ in de configuratierepresentatie met Dirac-deltanormering) en Fourierverband tussen $\psi(\vec{r})$ en $\phi(\vec{p})$** (`||`)
  - [ ] **2.3.1:** Infinitesimale rotaties in kwantummechanica. Eindige rotaties $\hat{R}(\vec{n}\varphi)$, identificatie $\hat{\vec{L}} = \hat{\vec{r}}\times\hat{\vec{p}}$ in de configuratierepresentatie en afleiding Lie-algebra $[\hat{L}_i, \hat{L}_j] = i\hbar\epsilon_{ijk}\hat{L}_k$ (`|`)
  - [ ] **2.3.2:** Spinimpulsmoment en totaal draaimoment. Definitie $\hat{\vec{J}} = \hat{\vec{L}} + \hat{\vec{S}}$ en bijhorende commutatierelaties
  - [ ] **2.3.3:** Eigenvectoren en eigenwaarden van het draaimoment. Diagonalisatie van $\hat{J}^2$ en $\hat{J}_z$ via ladderoperatoren $\hat{J}_\pm$ ($a \ge b^2$, $[\hat{J}_z, \hat{J}_\pm] = \pm\hbar\hat{J}_\pm$, $[\hat{J}_+, \hat{J}_-] = 2\hbar\hat{J}_z$, $a = \hbar^2 j(j+1)$, $b = m\hbar$); toepassingen op baanimpulsmoment ($\langle L_x\rangle = \langle L_y\rangle = 0$ en $\langle L_x^2\rangle = \langle L_y^2\rangle$) en spin $s = 1/2$ (`|`)
  - [ ] **2.3.4:** Matrixelementen van draaimomentoperatoren en representaties van de rotatiegroep. Matrixelementen van $\hat{J}_\pm$ (Condon-Shortley-conventie) en algemene $(2j+1)$-dimensionale representaties via Wigner $D$-matrices $D^{(j)}_{m'm}(R)$ (blokdiagonaliteit, groepsrepresentatie en irreducibiliteit) (`|`)
  - [ ] **2.3.5:** Vectorrepresentatie ($j = 1$). Matrixrepresentaties in sferische en Cartesische basis via unitaire transformatie $U$ en controle voor rotaties rond de $z$-as
  - [ ] **2.3.5:** Spinorrepresentatie ($j = 1/2$). Eigenschappen en (anti)commutatierelaties van Pauli-matrices, $D^{(1/2)}(\varphi\vec{e}_z)$ en projectieve/tweewaardige representatie ($2\pi$-tekenomslag en $4\pi$-periodiciteit van de golffunctie), bewijs $(\vec{\sigma}\cdot\vec{a})(\vec{\sigma}\cdot\vec{b}) = (\vec{a}\cdot\vec{b})\mathbf{1} + i\vec{\sigma}\cdot(\vec{a}\times\vec{b})$ en $D^{(1/2)}(\varphi\vec{n})$ (`|`)
  - [ ] **2.3.6:** Samenstelling van spin $1/2$ met spin $1/2$. Overgang tussen productbasis en $\{\hat{S}_1^2, \hat{S}_2^2, \hat{S}^2, \hat{S}_z\}$-basis (singlet $s=0$ en triplet $s=1$)
  - [ ] **2.3.6:** Samenstelling van willekeurige draaimomenten $j_1$ en $j_2$. Eigenschappen van Clebsch-Gordan coëfficiënten ($m = m_1 + m_2$, $|j_1-j_2| \le j \le j_1+j_2$, orthogonaliteit/unitariteit, $\hat{J}_\pm$-recursiebetrekkingen) en bewijs van de Clebsch-Gordanreeks voor Wigner $D$-functies
  - [ ] **2.3.8:** Het baanimpulsmoment in de configuratierepresentatie *(tot vgl. 2.279)*. $\hat{L}_x, \hat{L}_y, \hat{L}_z$ en $\hat{L}^2$ in sferische coördinaten, scheiding van veranderlijken voor $Y_{\ell m}(\theta, \varphi)$, omvorming tot de Legendrevergelijking en bewijs dat de Legendre-veeltermen $P_\ell(z)$ (formule van Rodrigues) oplossing zijn voor $m = 0$
- **H3 — Driedimensionale vraagstukken in de kwantummechanica**

  - [ ] **3.1:** De driedimensionale Schrödingervergelijking. Afleiding tijdsonafhankelijke vorm via factorisatie van de tijdsafhankelijkheid
  - [ ] **3.2:** Vrij deeltje in Cartesische coördinaten. Vlakke-golfoplossing $\psi_{\vec{p}}(\vec{r}, t)$ en energie $E_p = p^2/2m$
  - [ ] **3.3:** Deeltje in een 3D-box. Scheiding van veranderlijken, genormeerde golffunctie en energieniveaus
  - [ ] **3.4:** Deeltje in een centrale potentiaal. Factorisatie $\psi_{E\ell m} = R_{E\ell}(r)Y_{\ell m}(\theta,\varphi)$, constructie van de hermitische radiale impulsoperator $\hat{p}_r = -i\hbar(\frac{\partial}{\partial r} + \frac{1}{r})$ (incl. $[\hat{r}, \hat{p}_r] = i\hbar$ en $\hat{p}_r^2$), radiale Schrödingervergelijking en $(2\ell+1)$-voudige ontaarding (`|`)
  - [ ] **3.4:** Radiale vergelijking in 1D-vorm en gedrag bij de oorsprong. Herleiding via $u_{E\ell}(r) = r R_{E\ell}(r)$ met $V_{\text{eff}}(r)$, indiciële vergelijking en gedrag rond de oorsprong ($R_{E\ell}(r) \sim r^\ell$), en pariteit van de eigenfuncties ($\hat{P}|E,\ell,m\rangle = (-1)^\ell|E,\ell,m\rangle$) (`|`)
  - [ ] **3.4.1:** Vrij deeltje in sferische coördinaten. Oplossing voor $\ell = 0$, inductieve opbouw naar $R_{k\ell}(r)$ via $\chi_{k,\ell+1} = \chi'_{k\ell}/r$, asymptotische $\delta(k'-k)$-normering en verband met sferische Bessel- en Neumannfuncties $j_\ell(\rho), n_\ell(\rho)$
  - [ ] **3.6.1:** Schrödingervergelijking voor een tweedeeltjessysteem. Ontkoppeling in massamiddelpuntscoördinaat $\vec{R}$ ($M$) en relatieve coördinaat $\vec{r}$ ($\mu$)
  - [ ] **3.6.2:** Energieniveaus van het waterstofatoom. Dimensieloze radiale vergelijking, asymptotisch gedrag voor $\rho \to 0$ en $\rho \to \infty$, ansatz + Frobeniusreeks, afbreekvoorwaarde $n = n_r + \ell + 1$, energieniveaus $E_n$ en totale ontaarding $n^2$ ($2n^2$ met spin) (`|`)
  - [ ] **3.7:** **Schrödingervergelijking van een deeltje in een elektromagnetisch veld. Afleiding klassieke Lagrangiaan en Hamiltoniaan uit de Lorentzkracht en Euler-Lagrangevergelijking, en overgang naar de kwantummechanische Schrödingervergelijking** (`|||`)
  - [ ] **3.8:** **Het ijkprincipe. Invariantie van de Schrödingervergelijking met elektromagnetisch veld onder lokale $U(1)$-ijktransformaties en de covariante afgeleide $D_\mu = \partial_\mu + \frac{ie}{\hbar c}A_\mu$** (`|||`)
- **H4 — Verstrooiingstheorie**

  - [ ] **4.1:** Verstrooiingsexperimenten en werkzame doorsneden. Definitie differentiële werkzame doorsnede $\frac{d\sigma}{d\Omega} = \frac{N}{F}$ en totale werkzame doorsnede $\sigma_{\text{tot}}$
  - [ ] **4.2:** Potentiaalverstrooiing en asymptotische randvoorwaarde. Gedrag $\psi(\vec{r}) \to e^{ikz} + f(\vec{k}, \Omega)\frac{e^{ikr}}{r}$ en afleiding $\frac{d\sigma}{d\Omega} = |f(\vec{k}, \Omega)|^2$
  - [ ] **4.2:** Greense functies voor potentiaalverstrooiing. Formele oplossing van $(\Delta + k^2)G(\vec{r}-\vec{r}') = -\delta(\vec{r}-\vec{r}')$, afleiding van $G_+$, $G_-$ en $G_1$ via Fouriertransformatie en contourintegratie (residustelling), en integraaluitdrukking voor $f(\vec{k}, \Omega)$ via asymptotische ontwikkeling van $|\vec{r}-\vec{r}'|$ (`|`)
  - [ ] **4.3:** Lippmann-Schwinger verstrooiingstheorie. Lippmann-Schwingervergelijking $|\psi^\pm\rangle = |\varphi\rangle + \frac{1}{E-\hat{H}_0 \pm i\epsilon}\hat{V}|\psi^\pm\rangle$, bewijs dat $\langle\vec{r}|\hat{G}_0^\pm|\vec{r}'\rangle = -\frac{2m}{\hbar^2}G_\pm(\vec{r}-\vec{r}')$, iteratieve Bornreeks en eerste-orde Bornapproximatie voor $\psi(\vec{r})_B$ en $f_B(\vec{k}, \Omega)$
  - [ ] **4.4:** De Bornapproximatie voor de Yukawapotentiaal. Centrale potentialen ($f_B(k,\theta)$ via $\vec{q} = k\vec{e}_z - \vec{k}$), uitwerking voor de Yukawapotentiaal, Coulomb-limiet ($\mu \to 0$, Rutherfordformule) en convergentievoorwaarde voor de Bornapproximatie
  - [ ] **4.5:** Partiële golfanalyse. Buitenste radiale golffunctie in $j_\ell(kr)$ en $n_\ell(kr)$, faseverschuivingen $\delta_\ell(k)$, verband tussen $f_\ell(k)$ / $f(k,\theta)$ en $\delta_\ell(k)$ ($S$-matrixelement $S_\ell = e^{2i\delta_\ell}$), afleiding $\sigma_{\text{tot}} = \sum_\ell \sigma_\ell$ en bewijs van het optisch theorema $\sigma_{\text{tot}} = \frac{4\pi}{k}\operatorname{Im} f(k, \theta=0)$
  - [ ] **4.6.1:** Verstrooiing door een sferische vierkante potentiaalput. Continuïteit van de logaritmische afgeleide bij $r = a$, algemene uitdrukking voor $\operatorname{tg}\delta_\ell$ en uitwerking voor $\ell = 0$ ($\operatorname{tg}\delta_0(k)$)
  - [ ] **4.6.2:** Verstrooiing aan een harde sfeer. Exacte formule $\operatorname{tg}\delta_\ell(k) = \frac{j_\ell(ka)}{n_\ell(ka)}$, lage-energielimiet ($ka \ll 1$), $s$-golfdominantie en afleiding $\sigma_{\text{tot}} \to 4\pi a^2$ voor $k \to 0$
- **H5 — Benaderingstechnieken**

  - [ ] **5.1:** Niet-ontaarde tijdsonafhankelijke Rayleigh-Schrödingerperturbatietheorie. Machtreeksontwikkeling in $\lambda$, afleiding van $E_n^{(1)}$ en $E_n^{(2)}$ (incl. negatieve tweede-orde verschuiving voor de grondtoestand) en eerste-orde golffunctiecorrectie $|\psi_n^{(1)}\rangle$ (incl. $a_{nn}^{(1)} = 0$ via normering en fasekeuze) (`|`)
  - [ ] **5.2:** Tijdsonafhankelijke perturbatietheorie voor een ontaard energieniveau. Bewijs dat de correcte nulde-orde combinaties $|\chi_{nr}^{(0)}\rangle$ de storingsmatrix $\hat{V}'$ diagonaliseren binnen de ontaarde deelruimte
  - [ ] **5.3:** Feynman-Hellmanntheorema *(enkel dit uit 5.3)*. Bewijs van $\langle\psi(\lambda)|\frac{\partial\hat{H}(\lambda)}{\partial\lambda}|\psi(\lambda)\rangle = \frac{\partial E(\lambda)}{\partial\lambda}$
  - [ ] **5.4.1:** **Interactiebeeld. Definities van $|\psi(t)\rangle_I$ en $\hat{O}_I(t)$, afleiding van de evolutievergelijkingen voor toestandsvectoren ($i\hbar\frac{\partial}{\partial t}|\psi(t)\rangle_I = \hat{V}_I(t)|\psi(t)\rangle_I$) en operatoren ($\frac{d\hat{O}_I(t)}{dt} = \frac{i}{\hbar}[\hat{H}_0, \hat{O}_I(t)]$), en gekoppelde differentiaalvergelijkingen voor $c_n(t)$** (`||`)
  - [ ] **5.4.2:** **Tijdsafhankelijke perturbatietheorie. Equivalente integraalvergelijking voor $\hat{U}_I(t)$, iteratieve afleiding van de Dysonreeks en symmetrisatie met de tijdsordeningsoperator $T$ ($t_1, t_2$-driehoeksgebied naar $\frac{1}{n!}$)** (`||`)
  - [ ] **5.4.3:** De transitiewaarschijnlijkheid. Transitie-amplitudes $c_n^{(0)}, c_n^{(1)}(t), c_n^{(2)}(t)$ uit de Dysonreeks en transitiewaarschijnlijkheid $P(i \to n)$ (`|`)
  - [ ] **5.5:** Interactie met een klassiek stralingsveld. Afleiding van $\hat{V}(t) = -\frac{e}{mc}\vec{A}(t)\cdot\vec{p}$ in de stralingsijk ($\nabla\cdot\vec{A}=0$), absorptiesnelheid $w_{i\to n}$ en elektrische dipoolapproximatie ($E1$) via $[\hat{\vec{r}}, \hat{H}_0] = \frac{i\hbar\hat{\vec{p}}}{m}$
  - [ ] **5.6:** De variationele methode. Bewijs van het variationeel theorema (extrema van $E(\psi) = \frac{\langle\psi|\hat{H}|\psi\rangle}{\langle\psi|\psi\rangle}$ zijn de discrete eigenwaarden/eigenvectoren) en bewijs van het lemma $E(\psi) \ge E_0$ (en $E(\psi)|_{\psi \perp \psi_0} \ge E_1$)
  - [ ] **5.7:** De anharmonische oscillator. Toepassing van de variationele methode met Gaussiaanse proeffunctie $\psi_\sigma(x) = e^{-x^2/2\sigma}$ op de harmonische oscillator en de anharmonische oscillator ($\lambda x^4$, sterke-koppelinglimiet $\lambda \to \infty$)
- **H6 — Relativistische kwantummechanica: de Diracvergelijking**

  - [ ] **6.1:** Klein-Gordonvergelijking. Afleiding uit $H^2 = p^2c^2 + m^2c^4$, afleiding van de behouden stroom $j^\mu$ en bewijs waarom $\rho$ niet positief definiet is
  - [ ] **6.2:** Constructie van de Diracvergelijking. Voorwaarden uit de Einsteinrelatie (anticommutatierelaties voor $\alpha_i$ en $\beta$, spoorloosheid en bewijs minimale dimensie van $\alpha_i, \beta$ / gammamatrices: $N = 4$ in $3+1$D, veralgemeenbaar naar andere ruimtetijddimensies), Diracrepresentatie, en afleiding van de continuïteitsvergelijking $\frac{\partial\rho}{\partial t} + \nabla\cdot\vec{J} = 0$ met positief definiete $\rho = \psi^\dagger\psi$ en $\vec{J} = c\psi^\dagger\vec{\alpha}\psi$ (`|`)
  - [ ] **6.3:** Niet-relativistische limiet. Rustoplossingen, koppeling met een elektromagnetisch veld ($\hat{v} = c\vec{\alpha}$ via Ehrenfest), limiet naar de Paulivergelijking (eliminatie kleine componenten $\chi$ en identiteit $(\vec{\sigma}\cdot\vec{\pi})^2$), en afleiding van de gyromagnetische verhouding $g = 2$
  - [ ] **6.4:** Covariante vorm van de Diracvergelijking. Invoering van $\gamma^0 = \beta, \gamma^i = \beta\alpha_i$, Diracalgebra $\{\gamma^\mu, \gamma^\nu\}_+ = 2g^{\mu\nu}\mathbf{1}$ en $(i\hbar\not{\partial} - mc)\psi = 0$
  - [ ] **6.5:** Lorentzcovariantie van de Diracvergelijking. Voorwaarde $D(\Lambda)^{-1}\gamma^\nu D(\Lambda) = \Lambda^\nu_{\;\mu}\gamma^\mu$, en expliciete constructie van $D(\Lambda)$ voor infinitesimale en eindige Lorentztransformaties via $\sigma^{\mu\nu} = \frac{i}{2}[\gamma^\mu, \gamma^\nu]$
  - [ ] **6.5:** Lorentzcovariantie van de stroom en toegevoegde spinor. Bewijs van $D(\Lambda)^{-1} = \gamma^0 D(\Lambda)^\dagger\gamma^0$ (via $(\gamma^\mu)^\dagger = \gamma^0\gamma^\mu\gamma^0$), Lorentzcovariantie van $J^\mu = c\bar{\psi}\gamma^\mu\psi$ en transformatiewet van $\bar{\psi} = \psi^\dagger\gamma^0$ ($\bar{\psi}' = \bar{\psi}D^{-1}$)
  - [ ] **6.6:** Pariteitstransformatie voor Diracspinoren. Bepaling van $P = e^{i\varphi}\gamma^0$ uit $P\gamma^\nu P^{-1} = \Lambda^\nu_{I\mu}\gamma^\mu$ en tegengestelde intrinsieke pariteit van positieve- en negatieve-energieoplossingen in rust
  - [ ] **6.8:** Vrije-deeltjesoplossingen van de Diracvergelijking. Constructie van $u^{(\alpha)}(p)$ en $v^{(\alpha)}(p)$ via $(\not{p}-mc)(\not{p}+mc) = p^2 - m^2c^2 = 0$, geconjugeerde spinoren $\bar{u}, \bar{v}$, Lorentzinvariante normering ($\bar{u}u = \delta_{\alpha\beta}, \bar{v}v = -\delta_{\alpha\beta}$) en normering $u^\dagger u = v^\dagger v = \frac{E}{mc^2}\delta_{\alpha\beta}$ (incl. $v^\dagger(\tilde{p})u(p) = 0$)
  - [ ] **6.8:** Energie- en spinprojectieoperatoren. Eigenschappen van $\Lambda_\pm(p) = \frac{\pm\not{p}+mc}{2mc}$ en covariante spinprojectieoperatoren $P_\pm(s) = \frac{1\pm\gamma_5\not{s}}{2}$ (incl. $S(s) = \frac{1}{2}\gamma_5\not{s}\gamma_0$)
  - [ ] **6.10:** Gatentheorie van Dirac en ladingstoevoeging. Verklaring stabiliteit en antimaterie/positronen; bewijs dat $\psi_c = C\gamma^0\psi^* = C\bar{\psi}^T$ (met $C = i\gamma^2\gamma^0$) voldoet aan de Diracvergelijking met tegengestelde lading en omgekeerde energie/spin (`|`)
- **H7 — Tweede kwantisatie**

  - [ ] **7.1:** Toestanden met twee deeltjes. Symmetrische en antisymmetrische tweedeeltjestoestanden voor identieke deeltjes, Pauli-principe uit antisymmetrie en normering voor twee bosonen met factor $\sqrt{\prod_\alpha n_\alpha!}$
  - [ ] **7.2.1:** $N$-fermiontoestanden. Bewijs normering op $1$, orthonormale basis en compleetheidsrelatie $\hat{1}_F^N$, en afleiding van de Slaterdeterminant in de coördinaatrepresentatie
  - [ ] **7.2.2:** $N$-bosontoestanden. Normering met $\frac{1}{\sqrt{\prod_\beta n_\beta!}}$, orthonormale basis, bezettingsgetalrepresentatie $|n_1\dots n_M]$ en compleetheidsrelaties $\hat{1}_B^N$ en $\hat{1}_B$
  - [ ] **7.3.1:** Fermion creatie- en annihilatieoperatoren. Actie van $a_\alpha$ afleiden uit $a_\alpha = (a_\alpha^\dagger)^\dagger$ via de compleetheidsrelatie, bewijs van de anticommutatierelaties $[a_\alpha, a_\beta^\dagger]_+ = \delta_{\alpha,\beta}$, $[a_\alpha, a_\beta]_+ = [a_\alpha^\dagger, a_\beta^\dagger]_+ = 0$, en de aantal-operator $\hat{N} = \sum_\alpha a_\alpha^\dagger a_\alpha$
  - [ ] **7.3.2:** Boson creatie- en annihilatieoperatoren. Actie op genormeerde toestanden en in de bezettingsgetalrepresentatie, afleiding van de actie van $a_\alpha$ via $\hat{1}_B$, $|n_1\dots n_M]$ i.t.v. creatieoperatoren, en bewijs van de commutatierelaties $[a_\alpha, a_\beta^\dagger]_- = \delta_{\alpha,\beta}$
  - [ ] **7.4.1:** Tweede-kwantisatie vorm van een ééndeeltje operator $\hat{T} = \sum_{\alpha\beta}\langle\alpha|T|\beta\rangle a_\alpha^\dagger a_\beta$. Bewijs van equivalentie met $T_N = \sum_{i=1}^N T(i)$ op ge(anti)symmetriseerde producttoestanden via $[\hat{T}, a_{\alpha_i}^\dagger]_-$ (voor fermionen en bosonen)
  - [ ] **7.4.2:** Hermiticiteit van $\hat{T}$ en diagonale vorm van een hermitische ééndeeltje operator. Behoud van (anti)commutatierelaties onder unitaire basistransformatie $U$ en reductie naar $\hat{T} = \sum_\alpha \epsilon_\alpha a_\alpha^\dagger a_\alpha$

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

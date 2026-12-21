P=[]
def add(L,**k): L.append(k)
add(P,s='P',c=1,m=1,q="Write the SI unit of electric flux.",id="Flux = E × area.",f="Φ = E·A",a="N m² C⁻¹ (or V m)")
add(P,s='P',c=2,m=1,q="A dielectric of constant K fills a parallel-plate capacitor. What happens to its capacitance?",id="Dielectric between plates → C multiplies by K.",f="C = Kε₀A/d",a="It becomes K times.")
add(P,s='P',c=3,m=1,q="Write the relation between current and drift velocity.",id="Current + drift → I = neAv_d.",f="I = n e A v_d",a="I = n e A v_d")
add(P,s='P',c=5,m=1,q="What is the sign of the magnetic susceptibility of a diamagnetic substance?",id="Dia = repelled → negative.",f="χ < 0 (dia)",a="Small and negative")
add(P,s='P',c=6,m=1,q="Lenz's law is a consequence of the conservation of which quantity?",id="Lenz → opposes the change → energy.",f="—",a="Energy")
add(P,s='P',c=7,m=1,q="What is the power factor of a pure inductor?",id="Pure L → φ = 90°.",f="Power factor = cos φ",a="cos 90° = 0")
add(P,s='P',c=8,m=1,q="Which EM waves are used in RADAR?",id="RADAR / microwave oven → microwaves.",f="—",a="Microwaves")
add(P,s='P',c=11,m=1,q="On what does the stopping potential depend — intensity or frequency?",id="Stopping potential ↔ max KE ↔ frequency.",f="eV₀ = hν − φ₀",a="Frequency (not intensity)")
add(P,s='P',c=14,m=1,q="What are the majority carriers in an n-type semiconductor?",id="n = negative → electrons.",f="—",a="Electrons")

add(P,s='P',c=1,m=2,q="State Gauss's law. Find the flux through a cube with charge q at its centre.",id="Closed surface + enclosed charge → Gauss.",f="Φ = q_enclosed/ε₀",a="Total flux through a closed surface = (1/ε₀) × charge enclosed.\nFor the cube: Φ = q/ε₀ (each face q/6ε₀).",r=3)
add(P,s='P',c=2,m=2,q="Find the equivalent capacitance of 2 µF and 3 µF in series.",id="Series capacitors → add reciprocals (opposite of resistors).",f="1/C = 1/C₁ + 1/C₂ ⇒ C = C₁C₂/(C₁+C₂)",a="C = 6/5 = 1.2 µF")
add(P,s='P',c=3,m=2,q="Define resistivity. How does it change with temperature for a metal?",id="Definition + temperature effect.",f="ρ = RA/l; ρ_T = ρ₀[1 + α(T − T₀)]",a="Resistivity = resistance of a conductor of unit length and unit area.\nFor metals it increases with temperature (more collisions, τ decreases).")
add(P,s='P',c=4,m=2,q="Write the force on a charge q moving with velocity v in field B. When is it zero?",id="Moving charge in B → Lorentz force.",f="F = q(v × B), |F| = qvB sin θ",a="F = qvB sin θ.\nZero when v is parallel/antiparallel to B (θ = 0° or 180°) or when v = 0.")
add(P,s='P',c=5,m=2,q="State Gauss's law in magnetism. What does it tell us?",id="Magnetic flux through closed surface.",f="∮B·dA = 0",a="Net magnetic flux through any closed surface is zero.\nIsolated magnetic poles (monopoles) do not exist.")
add(P,s='P',c=6,m=2,q="State Faraday's laws of electromagnetic induction.",id="Induced emf ↔ change of flux.",f="e = −dΦ/dt",a="1) An emf is induced whenever the magnetic flux linked with a circuit changes.\n2) Induced emf = rate of change of flux: e = −dΦ/dt.",r=3)
add(P,s='P',c=7,m=2,q="Define rms value of AC. Write its relation to peak value.",id="rms = 'DC equivalent' heating value.",f="I_rms = I₀/√2 = 0.707 I₀",a="rms current = the DC that produces the same heat in a resistor in the same time.\nI_rms = I₀/√2.")
add(P,s='P',c=8,m=2,q="What is displacement current? Write its expression.",id="Current inside a capacitor gap → displacement current.",f="i_d = ε₀ dΦ_E/dt",a="Current due to a changing electric field (e.g. between capacitor plates).\ni_d = ε₀ dΦ_E/dt")
add(P,s='P',c=9,m=2,q="Write the two conditions for total internal reflection.",id="TIR → denser to rarer + angle > critical.",f="sin C = 1/µ",a="1) Light goes from denser to rarer medium.\n2) Angle of incidence > critical angle.")
add(P,s='P',c=10,m=2,q="What are coherent sources? Why are two bulbs not coherent?",id="Interference → coherent sources.",f="Constant phase difference",a="Sources with the same frequency and a constant phase difference.\nTwo bulbs emit randomly, so their phase difference keeps changing.")
add(P,s='P',c=11,m=2,q="Find the de Broglie wavelength of an electron accelerated through 100 V.",id="Electron + accelerating voltage → λ = 1.227/√V nm.",f="λ = h/√(2meV) = 1.227/√V nm",a="λ = 1.227/√100 = 0.1227 nm")
add(P,s='P',c=12,m=2,q="Write the energy of the electron in the nth orbit of hydrogen. Find it for the first excited state.",id="H atom energy → −13.6/n² eV.",f="Eₙ = −13.6/n² eV",a="First excited state n = 2: E₂ = −13.6/4 = −3.4 eV")
add(P,s='P',c=13,m=2,q="Define half-life. Write its relation with the decay constant.",id="Half-life ↔ λ.",f="T½ = 0.693/λ",a="Time in which half of the radioactive nuclei decay.\nT½ = ln2/λ = 0.693/λ",r=2)
add(P,s='P',c=14,m=2,q="What is the depletion region in a p-n junction?",id="Junction formation → diffusion → depletion layer.",f="—",a="A thin region near the junction with no free carriers (only immobile ions), formed by diffusion of electrons and holes. It creates the barrier potential.")

add(P,s='P',c=1,m=4,q="Derive the electric field at a point on the axial line of an electric dipole.",id="'Axial line of dipole' → add fields of +q and −q along the axis.",f="E = 2kp/r³ (r ≫ a)",a="Charges −q at A, +q at B, AB = 2a, point P at distance r from centre.\nE₊ = kq/(r − a)², E₋ = kq/(r + a)² (opposite)\nE = kq[1/(r−a)² − 1/(r+a)²] = kq·4ar/(r² − a²)²\nWith p = 2aq: E = 2kpr/(r² − a²)²\nFor r ≫ a: E = 2kp/r³, along p.",t="Axial = 2, equatorial = 1 (and opposite to p). Both fall as 1/r³.",r=3)
add(P,s='P',c=2,m=4,q="Derive the energy stored in a charged capacitor.",id="Energy in capacitor → work done to add charge dq.",f="U = Q²/2C = ½CV² = ½QV",a="When charge is q, V = q/C. Work to add dq: dW = (q/C)dq\nW = ∫₀^Q (q/C)dq = Q²/2C\nU = Q²/2C = ½CV² = ½QV",t="'Half' always — because V grows from 0 to V (average V/2).",r=2)
add(P,s='P',c=3,m=4,q="Derive Ohm's law from drift velocity (J = σE).",id="Ohm's law from electron motion → drift velocity.",f="v_d = eEτ/m; I = neAv_d",a="Acceleration a = eE/m; v_d = eEτ/m\nI = neAv_d = (ne²τ/m)AE\nJ = I/A = (ne²τ/m)E = σE, σ = ne²τ/m\nWith E = V/l: V = (ml/(ne²τA)) I = RI ⇒ Ohm's law.",r=2)
add(P,s='P',c=4,m=4,q="Derive the force per unit length between two parallel current-carrying wires. Define the ampere.",id="Two parallel wires → field of one × current of other.",f="F/l = µ₀I₁I₂/(2πd)",a="Field of wire 1 at wire 2: B₁ = µ₀I₁/(2πd)\nForce on length l of wire 2: F = B₁I₂l\nF/l = µ₀I₁I₂/(2πd); same direction currents attract.\n1 A: the current which, in two parallel wires 1 m apart in vacuum, produces 2×10⁻⁷ N/m force.",r=2)
add(P,s='P',c=6,m=4,q="Derive the motional emf of a rod of length l moving with velocity v in field B.",id="Rod sliding on rails in B → e = Bvl.",f="e = Bvl",a="Area in circuit A = lx, Φ = Blx\ne = −dΦ/dt = −Bl(dx/dt) = −Blv\n|e| = Bvl",r=2)
add(P,s='P',c=7,m=4,q="Explain the principle of a transformer and derive Vs/Vp = Ns/Np.",id="Step-up/step-down → mutual induction.",f="Vs/Vp = Ns/Np = Ip/Is",a="Principle: mutual induction. Same flux Φ links each turn of both coils.\nεp = −Np dΦ/dt, εs = −Ns dΦ/dt\nVs/Vp = Ns/Np\nIdeal: VpIp = VsIs ⇒ Is/Ip = Np/Ns.\nLosses: copper, eddy current, hysteresis, flux leakage.")
add(P,s='P',c=9,m=4,q="Derive the refractive index of a prism in terms of A and D_m.",id="Prism + minimum deviation → r₁ = r₂ = A/2.",f="µ = sin((A + D_m)/2) / sin(A/2)",a="A = r₁ + r₂, D = i + e − A\nAt minimum deviation i = e, r₁ = r₂ = r ⇒ r = A/2\ni = (A + D_m)/2\nµ = sin i / sin r = sin((A + D_m)/2) / sin(A/2)",r=2)
add(P,s='P',c=10,m=4,q="State Brewster's law and prove that the reflected and refracted rays are perpendicular.",id="Polarisation by reflection → tan i_B = µ.",f="µ = tan i_B",a="At i_B, the reflected light is fully polarised and µ = tan i_B.\nSnell: µ = sin i_B/sin r. So sin r = cos i_B ⇒ r = 90° − i_B\nAngle between rays = 180° − i_B − r = 90°.")
add(P,s='P',c=11,m=4,q="Write Einstein's photoelectric equation and explain the laws of photoelectric emission.",id="Photon picture → hν = φ₀ + KE_max.",f="hν = φ₀ + ½mv²_max = hν₀ + eV₀",a="One photon gives all its energy to one electron.\n1) Below threshold ν₀ no emission (hν < φ₀).\n2) KE_max depends on ν, not on intensity.\n3) Current ∝ intensity (more photons).\n4) Emission is instantaneous.",r=3)
add(P,s='P',c=13,m=4,q="What is mass defect and binding energy? Explain the BE/nucleon curve.",id="Nucleus mass < sum of parts → mass defect.",f="Δm = [Zm_p + (A−Z)m_n] − M; E_b = Δm c² (1 u = 931.5 MeV)",a="Δm = mass of nucleons − mass of nucleus. E_b = Δm c².\nCurve: rises for light nuclei, max ≈ 8.75 MeV near A = 56 (Fe), slowly falls for heavy nuclei.\nSo heavy nuclei → fission, light nuclei → fusion release energy.")

add(P,s='P',c=1,m=8,r=3,q="State Gauss's law and use it to find the electric field due to (i) an infinitely long straight charged wire (ii) an infinite plane sheet (iii) a uniformly charged thin spherical shell.",
 id="'Using Gauss law' + symmetric charge → pick the matching Gaussian surface.",
 f="∮E·dA = q/ε₀",
 a="(i) Wire (λ): Gaussian cylinder radius r, length l. Flux only through curved surface:\nE(2πrl) = λl/ε₀ ⇒ E = λ/(2πε₀r)\n(ii) Sheet (σ): Gaussian cylinder through sheet, flux through two flat ends:\n2EA = σA/ε₀ ⇒ E = σ/(2ε₀) (independent of distance)\n(iii) Shell (q, radius R): sphere of radius r.\nOutside (r > R): E·4πr² = q/ε₀ ⇒ E = q/(4πε₀r²)\nInside (r < R): no charge enclosed ⇒ E = 0",
 t="'Shape follows charge': line → cylinder, sheet → pill-box, sphere → sphere.\nAnswers ladder: wire 1/r, sheet r⁰ (constant), shell 1/r² outside, 0 inside.\nDenominators: 2πε₀ (wire), 2ε₀ (sheet), 4πε₀ (shell) — 2π, 2, 4π.")
add(P,s='P',c=3,m=8,r=3,q="State Kirchhoff's laws. Using them, derive the balance condition of a Wheatstone bridge.",
 id="'Kirchhoff + Wheatstone' → junction rule + two loop equations with Ig = 0.",
 f="ΣI = 0 at a junction; ΣIR = Σε in a loop; P/Q = R/S",
 a="Junction rule: sum of currents at a junction = 0 (charge conservation).\nLoop rule: algebraic sum of potential changes in a closed loop = 0 (energy conservation).\nBridge: arms P (AB), Q (BC), R (AD), S (DC); galvanometer G between B and D.\nLet I₁ in P, I₂ in R, Ig in G.\nLoop ABDA: I₁P + IgG − I₂R = 0\nLoop BCDB: (I₁ − Ig)Q − (I₂ + Ig)S − IgG = 0\nBalanced: Ig = 0 ⇒ I₁P = I₂R and I₁Q = I₂S\nDivide: P/Q = R/S",
 t="Kirchhoff 1 = 'charge saved', Kirchhoff 2 = 'energy saved'.\nBridge: 'top pair ratio = bottom pair ratio' → P/Q = R/S (cross product PS = QR).\nDraw the diamond first: 1 mark for a neat labelled diagram.")
add(P,s='P',c=7,m=8,r=3,q="Derive the impedance of a series LCR circuit using a phasor diagram. Find the resonance frequency.",
 id="Series L, C, R with AC → phasors V_R along I, V_L leads 90°, V_C lags 90°.",
 f="Z = √(R² + (X_L − X_C)²), X_L = ωL, X_C = 1/ωC, tan φ = (X_L − X_C)/R",
 a="Same current I in all. V_R = IR (in phase), V_L = IX_L (leads 90°), V_C = IX_C (lags 90°).\nNet: V² = V_R² + (V_L − V_C)²\nV = I√(R² + (X_L − X_C)²) ⇒ Z = √(R² + (X_L − X_C)²)\nPhase: tan φ = (X_L − X_C)/R\nResonance: X_L = X_C ⇒ ωL = 1/ωC ⇒ ω₀ = 1/√(LC), f₀ = 1/(2π√LC)\nAt resonance Z = R (minimum), current maximum.",
 t="'ELI the ICE man': ELI → in L, voltage (E) leads current (I); ICE → in C, current leads voltage.\nZ = 'Pythagoras' of R and (X_L − X_C).\nResonance: 'L and C cancel' → Z = R.")
add(P,s='P',c=12,m=8,r=3,q="Using Bohr's postulates, derive the radius of the nth orbit and the energy of the electron in a hydrogen atom.",
 id="'Bohr model' → centripetal = Coulomb + mvr = nh/2π.",
 f="rₙ = n²h²ε₀/(πme²) = 0.53n² Å; Eₙ = −me⁴/(8ε₀²n²h²) = −13.6/n² eV",
 a="Postulates: stationary orbits; mvr = nh/2π; photon emitted on jump: hν = Eᵢ − E_f.\nForce: mv²/r = e²/(4πε₀r²) … (1)\nQuantisation: v = nh/(2πmr) … (2)\nPut (2) in (1): rₙ = ε₀n²h²/(πme²) ⇒ r₁ = 0.53 Å\nKE = ½mv² = e²/(8πε₀r), PE = −e²/(4πε₀r)\nE = KE + PE = −e²/(8πε₀r)\nPut rₙ: Eₙ = −me⁴/(8ε₀²n²h²) = −13.6/n² eV",
 t="'3 Postulates, 2 Equations, 1 Substitution'.\nr ∝ n², E ∝ −1/n², v ∝ 1/n.\nE = −KE = PE/2 (energy is half the PE).\nNumbers: 0.53 Å and 13.6 eV — write them at the end for full marks.")
add(P,s='P',c=4,m=8,r=2,x=1,q="Using the Biot–Savart law, derive the magnetic field on the axis of a circular current loop.",
 id="Circular loop + 'axis' → Biot–Savart; cos components cancel, sin components add.",
 f="dB = µ₀I dl sinθ/(4πr²); B = µ₀IR²/(2(R² + x²)^(3/2))",
 a="Element dl, distance r = √(R² + x²), angle 90° ⇒ dB = µ₀I dl/(4π(R² + x²))\nPerpendicular parts cancel by symmetry; axial parts add: dB_x = dB·(R/r)\nB = ∫ µ₀I R dl /(4π(R² + x²)^(3/2)) with ∫dl = 2πR\nB = µ₀IR²/(2(R² + x²)^(3/2))\nAt centre (x = 0): B = µ₀I/(2R)",
 t="Check with x = 0 → µ₀I/2R (the answer you already know). 'R squared on top, power 3/2 below'.")
add(P,s='P',c=9,m=8,r=2,x=1,q="Derive the lens maker's formula for a thin double-convex lens.",
 id="Lens with radii R₁, R₂ → refraction at two surfaces, add.",
 f="n₂/v − n₁/u = (n₂ − n₁)/R; 1/f = (µ − 1)(1/R₁ − 1/R₂)",
 a="Surface 1 (air → glass): µ/v₁ − 1/u = (µ − 1)/R₁\nSurface 2 (glass → air, image of 1 is object): 1/v − µ/v₁ = (1 − µ)/R₂\nAdd: 1/v − 1/u = (µ − 1)(1/R₁ − 1/R₂)\nFor u = ∞, v = f: 1/f = (µ − 1)(1/R₁ − 1/R₂)",
 t="Two surfaces = two equations; 'add and the middle term cancels'. Sign rule: R₁ +, R₂ − for convex.")
add(P,s='P',c=10,m=8,r=3,x=1,q="Describe Young's double slit experiment and derive the expression for fringe width.",
 id="Two slits + screen + 'fringe width' → path difference xd/D.",
 f="Path difference = xd/D; bright: x = nλD/d; β = λD/d",
 a="Slits S₁, S₂ distance d, screen at D. Point P at height x.\nPath difference S₂P − S₁P ≈ xd/D\nBright: xd/D = nλ ⇒ xₙ = nλD/d\nDark: xd/D = (2n − 1)λ/2\nFringe width β = xₙ₊₁ − xₙ = λD/d (bright and dark equal)",
 t="'Bright = whole λ, dark = half λ'. β = λD/d → 'Lambda Down over d' — bigger D or smaller d, wider fringes.")
add(P,s='P',c=14,m=8,r=3,x=1,q="Explain the working of a p-n junction diode as a full-wave rectifier with a circuit and waveforms.",
 id="'Full wave rectifier' → centre-tap transformer + two diodes.",
 f="Output frequency = 2 × input frequency",
 a="Circuit: centre-tapped transformer secondary, diodes D₁ and D₂, load R_L from centre tap.\nPositive half: A positive ⇒ D₁ forward, D₂ reverse ⇒ current through R_L (say top to bottom).\nNegative half: B positive ⇒ D₂ forward, D₁ reverse ⇒ current through R_L in the same direction.\nResult: both halves give output in one direction (pulsating DC).\nWaveforms: input sine; output – all humps above the axis.",
 t="'One diode per half, same road through the load'. Half-wave = 1 diode = 1 hump per cycle; full-wave = 2 diodes = 2 humps.")

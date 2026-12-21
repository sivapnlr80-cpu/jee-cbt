# Maths bank. fields: s subject, c chapter, m marks, q, id (identify), f formula, a answer, t trick, r repeat(1-3), x extra(not in model paper)
M=[]
def add(L,**k): L.append(k)
add(M,s='M',c=1,m=1,q="f: R→R, f(x)=3x+2. Is f one-one?",id="'one-one' → assume f(a)=f(b) and show a=b.",f="f(a)=f(b) ⇒ a=b",a="3a+2=3b+2 ⇒ a=b. So f is one-one.")
add(M,s='M',c=2,m=1,q="Find the principal value of sin⁻¹(−1/2).",id="Principal value of sin⁻¹ → answer must lie in [−π/2, π/2].",f="sin⁻¹(−x)=−sin⁻¹x",a="sin⁻¹(1/2)=π/6, so sin⁻¹(−1/2)=−π/6.")
add(M,s='M',c=3,m=1,q="A is 2×3 and B is 3×4. What is the order of AB?",id="Order of product → (rows of A)×(columns of B).",f="(m×n)(n×p)=m×p",a="2×4")
add(M,s='M',c=4,m=1,q="A is a 3×3 matrix with |A|=3. Find |2A|.",id="Scalar outside determinant → power = order.",f="|kA|=kⁿ|A| (n = order)",a="|2A|=2³×3=24")
add(M,s='M',c=5,m=1,q="Find d/dx (e^(sin x)).",id="Function inside function → chain rule.",f="d/dx e^u = e^u·u′",a="cos x · e^(sin x)")
add(M,s='M',c=6,m=1,q="Find the rate of change of the area of a circle with respect to its radius r at r=5 cm.",id="'Rate of change w.r.t. r' → dA/dr.",f="A=πr², dA/dr=2πr",a="2π(5)=10π cm²/cm")
add(M,s='M',c=7,m=1,q="Evaluate ∫ sec²x dx.",id="Standard integral – reverse of d/dx(tan x).",f="d/dx tan x = sec²x",a="tan x + C")
add(M,s='M',c=9,m=1,q="Find the order and degree of (d²y/dx²)³ + (dy/dx)² + y = 0.",id="Order = highest derivative; degree = its power (equation must be polynomial in derivatives).",f="—",a="Order 2, degree 3")
add(M,s='M',c=10,m=1,q="Find the unit vector in the direction of a = i + j + k.",id="'Unit vector' → divide by magnitude.",f="â = a/|a|",a="|a|=√3, â=(i+j+k)/√3")
add(M,s='M',c=11,m=1,q="Write the direction cosines of the y-axis.",id="Axis makes 0° with itself, 90° with the others.",f="l=cos α, m=cos β, n=cos γ",a="0, 1, 0")
add(M,s='M',c=12,m=1,q="In an LPP, what is the function to be maximised or minimised called?",id="Definition question.",f="—",a="Objective function")
add(M,s='M',c=13,m=1,q="P(A)=0.4 and P(B|A)=0.5. Find P(A∩B).",id="Given P(A) and P(B|A) → multiplication rule.",f="P(A∩B)=P(A)·P(B|A)",a="0.4×0.5=0.2")

add(M,s='M',c=1,m=2,q="Show that R={(a,b): a≤b} on R is reflexive and transitive but not symmetric.",id="'Show reflexive/symmetric/transitive' → test each with general a,b,c; give one counter-example for 'not'.",f="Reflexive (a,a); Symmetric (a,b)⇒(b,a); Transitive (a,b),(b,c)⇒(a,c)",a="Reflexive: a≤a true.\nTransitive: a≤b and b≤c ⇒ a≤c.\nNot symmetric: 1≤2 but 2≤1 is false.")
add(M,s='M',c=2,m=2,q="Prove tan⁻¹(1/2) + tan⁻¹(1/3) = π/4.",id="Sum of two tan⁻¹ → use the addition formula.",f="tan⁻¹x + tan⁻¹y = tan⁻¹((x+y)/(1−xy)), xy<1",a="(1/2+1/3)/(1−1/6) = (5/6)/(5/6) = 1\ntan⁻¹(1) = π/4.",r=3)
add(M,s='M',c=3,m=2,q="If A = [[2,3],[1,2]], show that A² − 4A + I = O.",id="Matrix polynomial → compute A², then substitute.",f="A² = A·A",a="A² = [[7,12],[4,7]], 4A = [[8,12],[4,8]]\nA² − 4A + I = [[7−8+1, 0],[0, 7−8+1]] = O.")
add(M,s='M',c=5,m=2,q="Find dy/dx if x = a cos θ, y = a sin θ.",id="x and y both in θ → parametric: (dy/dθ)/(dx/dθ).",f="dy/dx = (dy/dθ)/(dx/dθ)",a="dx/dθ = −a sin θ, dy/dθ = a cos θ\ndy/dx = −cot θ")
add(M,s='M',c=6,m=2,q="Find the intervals in which f(x) = x² − 4x + 6 is increasing or decreasing.",id="'Increasing/decreasing' → sign of f′(x).",f="f′>0 increasing, f′<0 decreasing",a="f′(x) = 2x − 4 = 0 ⇒ x = 2\nIncreasing on (2, ∞), decreasing on (−∞, 2).")
add(M,s='M',c=7,m=2,q="Evaluate ∫ x eˣ dx.",id="Product of algebraic × exponential → by parts (ILATE: x first).",f="∫u v dx = u∫v − ∫(u′∫v)dx",a="x eˣ − ∫eˣ dx = eˣ(x − 1) + C",r=3)
add(M,s='M',c=8,m=2,q="Find the area bounded by y = x², the x-axis and the lines x = 0, x = 2.",id="Curve above x-axis between two vertical lines → ∫y dx.",f="Area = ∫ₐᵇ y dx",a="∫₀² x² dx = [x³/3]₀² = 8/3 sq. units")
add(M,s='M',c=9,m=2,q="Solve dy/dx = e^(x−y).",id="Can put all y on one side, all x on other → variables separable.",f="e^(x−y) = eˣ/eʸ",a="eʸ dy = eˣ dx ⇒ eʸ = eˣ + C")
add(M,s='M',c=10,m=2,q="Find the projection of a = 2i + 3j + 2k on b = i + 2j + k.",id="'Projection of a on b' → divide a·b by |b|.",f="proj = (a·b)/|b|",a="a·b = 2+6+2 = 10, |b| = √6\nProjection = 10/√6")
add(M,s='M',c=13,m=2,q="Two dice are thrown. If the first shows 4, find the probability that the sum is at least 9.",id="'If … given' → conditional probability; shrink the sample space.",f="P(E|F)=n(E∩F)/n(F)",a="First die = 4 ⇒ 6 outcomes. Sum ≥ 9 ⇒ second die 5 or 6 ⇒ 2 outcomes.\nP = 2/6 = 1/3")

add(M,s='M',c=1,m=4,q="Show that f: R→R, f(x) = 2x + 3 is a bijection and find f⁻¹.",id="'Bijection' = one-one + onto. 'Find inverse' → put y = f(x), solve for x.",f="Onto: for every y find x",a="One-one: 2a+3 = 2b+3 ⇒ a = b.\nOnto: y = 2x+3 ⇒ x = (y−3)/2 ∈ R for every y ∈ R.\nSo f is bijective and f⁻¹(y) = (y − 3)/2.",r=2)
add(M,s='M',c=2,m=4,q="Prove 2 tan⁻¹(1/3) + tan⁻¹(1/7) = π/4.",id="2tan⁻¹ → first use double formula, then addition formula.",f="2tan⁻¹x = tan⁻¹(2x/(1−x²)), |x|<1",a="2tan⁻¹(1/3) = tan⁻¹((2/3)/(8/9)) = tan⁻¹(3/4)\ntan⁻¹(3/4) + tan⁻¹(1/7) = tan⁻¹((3/4+1/7)/(1−3/28)) = tan⁻¹((25/28)/(25/28)) = tan⁻¹1 = π/4",r=3)
add(M,s='M',c=4,m=4,q="Prove |1 a a²; 1 b b²; 1 c c²| = (a − b)(b − c)(c − a).",id="Rows with 1, a, a² pattern → R2→R2−R1, R3→R3−R1, take common factors.",f="a² − b² = (a−b)(a+b)",a="R2→R2−R1, R3→R3−R1:\n|1 a a²; 0 b−a b²−a²; 0 c−a c²−a²|\nTake (b−a)(c−a) out: (b−a)(c−a)|1 a a²; 0 1 b+a; 0 1 c+a|\n= (b−a)(c−a)(c+a−b−a) = (b−a)(c−a)(c−b)\n= (a−b)(b−c)(c−a)",r=3)
add(M,s='M',c=5,m=4,q="Verify Rolle's theorem for f(x) = x² + 2x − 8 on [−4, 2].",id="'Verify Rolle' → 3 checks: continuous, differentiable, f(a)=f(b); then find c.",f="f′(c) = 0, c ∈ (a, b)",a="Polynomial ⇒ continuous & differentiable.\nf(−4) = 16 − 8 − 8 = 0, f(2) = 4 + 4 − 8 = 0.\nf′(c) = 2c + 2 = 0 ⇒ c = −1 ∈ (−4, 2). Verified.",r=2)
add(M,s='M',c=5,m=4,q="If y = (sin⁻¹x)², show (1 − x²)y₂ − x y₁ = 2.",id="Square of inverse trig + second derivative → differentiate, multiply by √(1−x²), square, differentiate again.",f="d/dx sin⁻¹x = 1/√(1−x²)",a="y₁ = 2 sin⁻¹x /√(1−x²)\n⇒ √(1−x²) y₁ = 2 sin⁻¹x ⇒ (1−x²)y₁² = 4y\nDifferentiate: (1−x²)2y₁y₂ − 2x y₁² = 4y₁\nDivide by 2y₁: (1−x²)y₂ − x y₁ = 2",r=3)
add(M,s='M',c=6,m=4,q="Find the equations of the tangent and normal to y = x³ at (1, 1).",id="'Tangent/normal at a point' → slope = dy/dx at that point.",f="Tangent: y−y₁ = m(x−x₁); Normal slope = −1/m",a="dy/dx = 3x² = 3 at x = 1.\nTangent: y − 1 = 3(x − 1) ⇒ 3x − y − 2 = 0\nNormal: y − 1 = −(1/3)(x − 1) ⇒ x + 3y − 4 = 0")
add(M,s='M',c=7,m=4,q="Evaluate ∫ x / ((x − 1)(x − 2)) dx.",id="Rational function with linear factors in denominator → partial fractions.",f="A/(x−1) + B/(x−2); cover-up: A = value at x=1 with (x−1) hidden",a="A = 1/(1−2) = −1, B = 2/(2−1) = 2\n∫(−1/(x−1) + 2/(x−2))dx = 2 log|x−2| − log|x−1| + C",r=3)
add(M,s='M',c=9,m=4,q="Solve dy/dx + y = eˣ.",id="dy/dx + P y = Q → linear DE → integrating factor.",f="IF = e^∫P dx; y·IF = ∫Q·IF dx + C",a="P = 1, IF = eˣ\ny eˣ = ∫e²ˣ dx = e²ˣ/2 + C\ny = eˣ/2 + C e⁻ˣ",r=3)
add(M,s='M',c=10,m=4,q="Find the area of the parallelogram with adjacent sides a = i − j + 3k and b = 2i − 7j + k.",id="'Adjacent sides' → |a × b|.",f="Area = |a × b|",a="a × b = |i j k; 1 −1 3; 2 −7 1| = 20i + 5j − 5k\n|a × b| = √(400+25+25) = √450 = 15√2 sq. units")
add(M,s='M',c=13,m=4,q="A can solve a problem with probability 1/2 and B with 1/3. Find the probability that the problem is solved.",id="'Solved' = at least one solves → use 1 − (none solves).",f="P(at least one) = 1 − P(A′)P(B′)",a="P(A′) = 1/2, P(B′) = 2/3\nP = 1 − (1/2)(2/3) = 2/3")

add(M,s='M',c=3,m=8,r=3,q="Solve by matrix method: x + y + z = 6, y + 3z = 11, x − 2y + z = 0.",
 id="'Matrix method / matrix inversion' → AX = B, X = A⁻¹B.",
 f="A⁻¹ = adj A / |A|; X = A⁻¹B",
 a="Step 1: A = [[1,1,1],[0,1,3],[1,−2,1]], X = [x,y,z], B = [6,11,0]\nStep 2: |A| = 1(1+6) − 1(0−3) + 1(0−1) = 7 + 3 − 1 = 9 ≠ 0 ⇒ unique solution\nStep 3: Cofactors: C11=7, C12=3, C13=−1; C21=−3, C22=0, C23=3; C31=2, C32=−3, C33=1\nStep 4: adj A = transpose = [[7,−3,2],[3,0,−3],[−1,3,1]]\nStep 5: X = (1/9)·adj A·B = (1/9)[42−33, 18, −6+33] = (1/9)[9, 18, 27]\nAnswer: x = 1, y = 2, z = 3\nCheck: 1+2+3 = 6 ✓",
 t="'D-C-T-M' → Determinant, Cofactors, Transpose, Multiply by B.\nCofactor sign board: + − + / − + − / + − +.\nAlways check the answer in equation 1 — 10 seconds, saves 8 marks.")
add(M,s='M',c=6,m=8,r=3,q="From a square sheet of side 18 cm, equal squares are cut from each corner and the sides folded to make an open box. Find the side of the square cut for maximum volume and the maximum volume.",
 id="'Maximum volume/area' → write V in one variable, V′ = 0, check V″ < 0.",
 f="V = x(18 − 2x)²",
 a="Step 1: Let cut side = x. Box: base (18 − 2x) × (18 − 2x), height x.\nStep 2: V = x(18 − 2x)²\nStep 3: V′ = (18 − 2x)² − 4x(18 − 2x) = (18 − 2x)(18 − 6x)\nStep 4: V′ = 0 ⇒ x = 9 (no box) or x = 3\nStep 5: V″ = 24x − 144 → at x = 3: 72 − 144 = −72 < 0 ⇒ maximum\nStep 6: V = 3 × 12² = 432 cm³",
 t="Short cut: for a square sheet of side a, best cut = a/6 always! (18/6 = 3).\nSteps: 'Draw – Write V – V′=0 – V″<0 – Answer with units'.")
add(M,s='M',c=7,m=8,r=3,q="Prove ∫₀^(π/4) log(1 + tan x) dx = (π/8) log 2.",
 id="Definite integral 0 to a with a tricky function → property ∫₀ᵃ f(x)dx = ∫₀ᵃ f(a − x)dx.",
 f="∫₀ᵃ f(x)dx = ∫₀ᵃ f(a−x)dx; tan(A−B) = (tanA − tanB)/(1 + tanA tanB)",
 a="Step 1: I = ∫₀^(π/4) log(1 + tan x) dx\nStep 2: Replace x by π/4 − x: tan(π/4 − x) = (1 − tan x)/(1 + tan x)\nStep 3: 1 + tan(π/4 − x) = 2/(1 + tan x)\nStep 4: I = ∫₀^(π/4) [log 2 − log(1 + tan x)] dx = (π/4) log 2 − I\nStep 5: 2I = (π/4) log 2 ⇒ I = (π/8) log 2",
 t="Trick: 'a − x makes it come back' — after the swap, the same I appears with a minus sign → bring it to the left → 2I.\n1 + tan(π/4 − x) = 2/(1 + tan x) — remember '2 over the same thing'.")
add(M,s='M',c=8,m=8,r=3,q="Find the area of the ellipse x²/a² + y²/b² = 1.",
 id="Area of closed symmetric curve → 4 × area in first quadrant.",
 f="∫₀ᵃ √(a² − x²) dx = πa²/4",
 a="Step 1: y = (b/a)√(a² − x²) (first quadrant)\nStep 2: Area = 4 ∫₀ᵃ (b/a)√(a² − x²) dx\nStep 3: ∫√(a² − x²)dx = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a)\nStep 4: Put limits 0 to a: 0 + (a²/2)(π/2) = πa²/4\nStep 5: Area = 4 (b/a)(πa²/4) = πab sq. units",
 t="Ellipse = 'stretched circle': circle πr² → put r² = a·b → πab.\nCheck: a = b = r gives πr² ✓. Draw the figure – 1 mark is for the shaded figure.")
add(M,s='M',c=9,m=8,r=2,q="Solve (x − y) dy − (x + y) dx = 0.",
 id="Every term same degree (degree 1) → homogeneous → put y = vx.",
 f="y = vx ⇒ dy/dx = v + x dv/dx",
 a="Step 1: dy/dx = (x + y)/(x − y)\nStep 2: y = vx: v + x dv/dx = (1 + v)/(1 − v)\nStep 3: x dv/dx = (1 + v)/(1 − v) − v = (1 + v²)/(1 − v)\nStep 4: (1 − v)/(1 + v²) dv = dx/x\nStep 5: Integrate: tan⁻¹v − ½ log(1 + v²) = log|x| + C\nStep 6: v = y/x: tan⁻¹(y/x) = ½ log(x² + y²) + C",
 t="'Same degree → y = vx'. After substitution, always 'subtract v' — then separate.\nSplit (1 − v)/(1 + v²) = 1/(1 + v²) − v/(1 + v²) → tan⁻¹ and ½log.")
add(M,s='M',c=11,m=8,r=3,q="Find the shortest distance between r = (i + 2j + k) + λ(i − j + k) and r = (2i − j − k) + μ(2i + j + 2k).",
 id="Two lines in vector form, 'shortest distance' → skew-lines formula.",
 f="SD = |(a₂ − a₁)·(b₁ × b₂)| / |b₁ × b₂|",
 a="Step 1: a₁ = (1,2,1), b₁ = (1,−1,1); a₂ = (2,−1,−1), b₂ = (2,1,2)\nStep 2: a₂ − a₁ = (1, −3, −2)\nStep 3: b₁ × b₂ = |i j k; 1 −1 1; 2 1 2| = −3i + 0j + 3k\nStep 4: |b₁ × b₂| = √18 = 3√2\nStep 5: (a₂ − a₁)·(b₁ × b₂) = −3 + 0 − 6 = −9\nStep 6: SD = 9/(3√2) = 3/√2 units",
 t="'Point-difference DOT cross, divided by cross' — like a fraction of the box volume over its base area.\nIf the dot product = 0 ⇒ lines intersect (SD = 0).")
add(M,s='M',c=12,m=8,r=3,q="Maximise Z = 3x + 2y subject to x + 2y ≤ 10, 3x + y ≤ 15, x, y ≥ 0 (graphically).",
 id="Linear objective + inequalities + 'graphically' → corner point method.",
 f="Optimum value is at a corner of the feasible region",
 a="Step 1: Lines: x + 2y = 10 → (10,0),(0,5); 3x + y = 15 → (5,0),(0,15)\nStep 2: Feasible region (towards origin): corners O(0,0), A(5,0), B, C(0,5)\nStep 3: B: solve x + 2y = 10 and 3x + y = 15 ⇒ x = 4, y = 3\nStep 4: Z at O = 0, A = 15, B = 12 + 6 = 18, C = 10\nStep 5: Maximum Z = 18 at (4, 3)",
 t="'L-I-C-T' → Lines (two intercepts each), Intersection, Corner table, Top value.\n'≤' with positive numbers → shade towards origin.")
add(M,s='M',c=13,m=8,r=3,q="Bag I has 3 red and 4 black balls, Bag II has 5 red and 6 black balls. A bag is chosen at random and a ball drawn is red. Find the probability that it came from Bag II.",
 id="Result known (red), asking which cause/bag → Bayes' theorem.",
 f="P(E₂|A) = P(E₂)P(A|E₂) / Σ P(Eᵢ)P(A|Eᵢ)",
 a="Step 1: E₁ = Bag I, E₂ = Bag II, P(E₁) = P(E₂) = 1/2; A = red\nStep 2: P(A|E₁) = 3/7, P(A|E₂) = 5/11\nStep 3: P(E₂|A) = (1/2)(5/11) / [(1/2)(3/7) + (1/2)(5/11)]\nStep 4: = (5/11) / (68/77) = (5/11)(77/68) = 35/68",
 t="Bayes = 'My path ÷ All paths'. Draw a tree: each branch = P(bag) × P(red|bag).\nTop = the branch asked; bottom = sum of all red branches.")
add(M,s='M',c=7,m=8,r=2,x=1,q="Derive ∫ √(a² − x²) dx.",
 id="√(a² − x²) → by parts taking 1 as second function, then add back the same integral.",
 f="∫ dx/√(a² − x²) = sin⁻¹(x/a)",
 a="Step 1: I = ∫√(a² − x²)·1 dx = x√(a² − x²) − ∫x·(−x/√(a² − x²))dx\nStep 2: = x√(a² − x²) − ∫(a² − x² − a²)/√(a² − x²) dx\nStep 3: = x√(a² − x²) − I + a² sin⁻¹(x/a)\nStep 4: 2I = x√(a² − x²) + a² sin⁻¹(x/a)\nStep 5: I = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a) + C",
 t="'Half-half rule': x/2 × root + a²/2 × (inverse function). Same shape for √(x² ± a²) with log in place of sin⁻¹.")

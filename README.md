# Sarah Meng Li

PhD student in Computer Science · University of Amsterdam, QuSoft & CWI

<a href="https://www.linkedin.com/in/sarah-li/" title="LinkedIn"><img width="34" height="34" src="assets/icons/linkedin.svg" alt="LinkedIn"></a> &nbsp; <a href="mailto:sarah.li@uva.nl" title="sarah.li@uva.nl"><img width="34" height="34" src="assets/icons/email.svg" alt="sarah.li@uva.nl"></a> &nbsp; <a href="https://scholar.google.com/citations?user=PvIx1RcAAAAJ&amp;hl=en" title="Google Scholar"><img width="34" height="34" src="assets/icons/googlescholar.svg" alt="Google Scholar"></a> &nbsp; <a href="https://x.com/SarahMMMLi" title="X"><img width="34" height="34" src="assets/icons/x.svg" alt="X"></a> &nbsp; <a href="https://www.youtube.com/@sarah-meng-li" title="YouTube"><img width="34" height="34" src="assets/icons/youtube.svg" alt="YouTube"></a> &nbsp; <a href="https://github.com/SarahMMMLi" title="GitHub"><img width="34" height="34" src="assets/icons/github.svg" alt="GitHub"></a> &nbsp; <a href="https://sarahmengli.com/" title="Personal website"><img width="34" height="34" src="assets/icons/website.svg" alt="Personal website"></a>

## About

I work on **fault-tolerant quantum compilation**. My goal is to develop scalable compilation methods that minimise resource overhead while guaranteeing fault tolerance.

I use algebraic number theory to study the structure of quantum circuit families, with applications to the exact synthesis and optimisation of logical circuits.

I use ZX calculus to understand how quantum information flows through quantum protocols and to construct fault-tolerant circuits that implement them.

I created and curate the [Quantum Circuit Zoo](https://qc-outreach.github.io/quantum-circuit-zoo/), an interactive guide to circuit synthesis, rewrite rules and open problems.

## Research

[All illustrated papers](illustrated/Research-in-Pictures.pdf) · [CV](assets/Sarah-Meng-Li-CV.pdf)

[Quantum circuits](#quantum-circuits) · [NISQ](#nisq) · [Quantum error correction](#quantum-error-correction) · [Fault-tolerant quantum computing](#fault-tolerant-quantum-computing)

## Quantum circuits

### Can we prove this step using only the rules on the page?

[![The mouse follows a long proof scroll. The cat feeds illustrated cards into a brass checker.](assets/preview/01.webp)](illustrated/01.pdf)

Two circuits have the same effect. Can we replace one with the other using just the listed rules? The rule set is complete if it can prove every true circuit equality in its family. A single missing step can put an entire proof in doubt.

<details>
<summary>How we approached it</summary>

We give gates a precise meaning in Agda. People check that the formal statement matches the paper, language models help write the proof, and Agda checks each step. To expose a gap, we look for a different interpretation that respects every listed rule but breaks the disputed equality.

A checked proof needs both a faithful statement and a valid chain of steps. A proof assistant can check the chain.

</details>

**[1] EquaCert: Verifying Completeness Results for Quantum Circuits in Agda**  
X. Bian, S.M. Li, J. van de Wetering, Y. Feng  
[Read the paper](https://arxiv.org/pdf/2612.27300) · [arXiv](https://arxiv.org/abs/2612.27300) · [EquaCert on GitHub](https://github.com/qc-outreach/EquaCert) · [Quantum Circuit Zoo](https://qc-outreach.github.io/quantum-circuit-zoo/)<br>
[One-page illustration](illustrated/01.pdf) · [Full-resolution PNG](assets/originals/01.png)

### Can one rule book work for both five and seven levels?

[![A mouse and a cat inspect the gears of several clocks and compare dials of different sizes.](assets/preview/02.webp)](illustrated/02.pdf)

A qudit has p basis states. X cycles through them like a clock hand. Z changes their phases. Conjugating a product of X and Z gates by a Clifford circuit gives another such product, up to phase. Can one family of rules prove all their circuit identities?

<details>
<summary>How we approached it</summary>

We track what happens to X and Z on each wire, first setting phases aside. The resulting table uses arithmetic modulo p. We build a standard circuit for this table. Comparing it with the original tells us which Pauli correction and overall phase to restore.

The clock size stands for p. In each circuit all wires have the same odd prime dimension. The rules depend on p.

</details>

**[2] A Complete and Natural Rule Set for Multi-Qudit Clifford Circuits in All Odd Prime Dimensions**  
X. Bian, S.M. Li, N.J. Ross, J. van de Wetering, Y. Zhao  
[Read the paper](https://arxiv.org/pdf/2609.40106) · [arXiv](https://arxiv.org/abs/2609.40106) · [Three-page summary](https://sarahmengli.com/s/qudit-ext-abs.pdf) · [Slides](https://sarahmengli.com/s/qudit-slides-sarah.pdf) · [Agda proof on GitHub](https://github.com/qc-outreach/EquaCert/blob/main/Agda/Examples/Groups/Clifford%2BMinusOne/Qupit/MainTheorem.agda)<br>
[One-page illustration](illustrated/02.pdf) · [Full-resolution PNG](assets/originals/02.png)

### Can equivalent qutrit Clifford circuits be rewritten alike?

[![Two winding paths of coloured tiles lead to the same emblem. The mouse arranges the tiles in a tray.](assets/preview/03.webp)](illustrated/03.pdf)

A qutrit is a three-level quantum system. Two strings of Clifford gates can look very different yet perform the same operation. A normal form picks one standard circuit for each operation. Can local moves always get us there?

<details>
<summary>How we approached it</summary>

We build a standard sequence from small blocks. Pushing a gate through one block can leave extra gates behind, which later blocks can absorb. Count the gates still waiting before each block. The first count that changes always decreases, so the procedure ends.

The tray stands for one standard form per operation. Here we consider qutrit Clifford circuits and keep track of the overall phase.

</details>

**[3] A Complete and Natural Rule Set for Multi-Qutrit Clifford Circuits**  
S.M. Li, M. Mosca, N.J. Ross, J. van de Wetering, Y. Zhao  
[Read the paper](https://arxiv.org/pdf/2508.14670) · [arXiv](https://arxiv.org/abs/2508.14670) · [Proceedings](https://doi.org/10.4204/EPTCS.426.2) · [Supplement](https://cgi.cse.unsw.edu.au/~eptcs/Published/QPL2025/Papers/101/anc/supplement.pdf) · [Slides](https://drive.google.com/file/d/1nQWYLXOQ-81qu_QqpFjcOLTwM1az-Mfm/view?usp=sharing) · [Agda proof on GitHub](https://github.com/qc-outreach/EquaCert/blob/main/Agda/Examples/Groups/Qutrit-Clifford/MainTheorem.agda)<br>
[One-page illustration](illustrated/03.pdf) · [Full-resolution PNG](assets/originals/03.png)

### How can we hit a target exactly with a small set of gates?

[![A tray of mirrors lies beneath a target. Two tilted mirrors guide a ray of light through its centre.](assets/preview/05.webp)](illustrated/05.pdf)

An exact circuit implements a matrix with no approximation. For m qubits we start with a real orthogonal matrix of size 2ᵐ with integer numerators and a shared denominator (√2)ᵏ. Using X, CNOT, Toffoli and Hadamard gates, how can we build one column without complicating the next?

<details>
<summary>How we approached it</summary>

We add a qubit and embed the matrix in twice the dimension. Each original column determines one geometric reflection. We implement each reflection by changing basis, flipping a sign and undoing the basis change. The extra qubit returns to zero.

The mirrors stand for Householder reflections. Each uses an original column, so earlier reflections do not complicate the next one.

</details>

**[5] Improved Synthesis of Toffoli-Hadamard Circuits**  
M. Amy, A.N. Glaudell, S.M. Li, N.J. Ross  
[Read the paper](https://arxiv.org/pdf/2305.11305) · [arXiv](https://arxiv.org/abs/2305.11305) · [Slides](https://sarahmengli.com/s/PCMI_ImpSyn.pdf) · [Related poster · VCQ 2022](https://sarahmengli.com/s/VCQ_2022_Poster.pdf) · [Video](https://www.youtube.com/watch?v=PLh0BoWJRmo)<br>
[One-page illustration](illustrated/05.pdf) · [Full-resolution PNG](assets/originals/05.png)

### How can we prove that two recipes give the same matrix?

[![Two lines of wooden blocks cast matching shadows. The mouse uses a four-place frame to rearrange them.](assets/preview/06.webp)](illustrated/06.pdf)

A dyadic fraction is an integer divided by a power of two. An orthogonal matrix preserves lengths and angles. Can we reduce every such dyadic matrix to the identity and explain why two different reductions agree?

<details>
<summary>How we approached it</summary>

Take a unit column such as (½, ½, ½, ½). A double Hadamard mixes those four entries into (1, 0, 0, 0). In general, we group odd numerators in fours, adjust signs and mix to reduce denominators. We show that every expression for a matrix rewrites to the same standard sequence.

The square jig represents a four-coordinate operation. These are matrix identities, valid even when the dimension is not a power of two.

</details>

**[6] Generators and Relations for the Group Oₙ(ℤ[1/2])**  
S.M. Li, N.J. Ross, P. Selinger  
[Read the paper](https://arxiv.org/pdf/2106.01175) · [arXiv](https://arxiv.org/abs/2106.01175) · [Slides](https://sarahmengli.com/s/intrel_QPL2021.pdf) · [Video](https://www.youtube.com/watch?v=1P9_vbXdHEE) · [Agda proof on GitHub](https://github.com/qc-outreach/EquaCert/blob/main/Agda/Examples/Groups/CCX%2BHH-TwoLevel/MainTheorem.agda)<br>
[One-page illustration](illustrated/06.pdf) · [Full-resolution PNG](assets/originals/06.png)

## NISQ

### When is a longer route more reliable?

[![The mouse and cat face a damaged footbridge. A map reveals another path across the water.](assets/preview/04.webp)](illustrated/04.pdf)

A CNOT flips its target bit when its control is one. On a chip, some connections implement this gate more reliably than others. Even if a route uses fewer gates, it may cross the noisiest connection.

<details>
<summary>How we approached it</summary>

Fidelity measures how closely a noisy operation matches an ideal one. We weight each connection by its CNOT error rate. The compiler compares branching routes that connect the required qubits and uses the estimated loss in fidelity to choose what to build next.

The shaky bridge is a noisy link. Our estimate assumes sequential CNOTs, Pauli noise and noiseless idle qubits.

</details>

**[4] Improving the Fidelity of CNOT Circuits on NISQ Hardware**  
D. Kim, M. Kim, S.M. Li, M. Mosca  
[Read the paper](https://arxiv.org/pdf/2405.19891) · [arXiv](https://arxiv.org/abs/2405.19891) · [Slides](https://sarahmengli.com/s/IWQC_2024_final_version.pdf) · [Poster PDF](https://sarahmengli.com/s/QPL_routing_2024_v2.pdf)<br>
[One-page illustration](illustrated/04.pdf) · [Full-resolution PNG](assets/originals/04.png)

### Can we connect distant qubits without swapping them back and forth?

[![Thread criss-crosses a patterned ribbon. On a pegboard the same positions are joined by a branching tree.](assets/preview/10.webp)](illustrated/10.pdf)

Imagine three qubits in a row. A CNOT should flip the last bit when the first is one, leaving the middle bit unchanged. Only neighbours can interact. Swapping neighbouring states costs three CNOTs in the standard decomposition. Can we avoid those swaps?

<details>
<summary>How we approached it</summary>

We split a Clifford+T circuit at Hadamard gates. In each section we record which parities receive a phase. A parity is a sum of bits modulo two. We connect the relevant qubits along a tree, compute the parities, apply their phases and restore the required output transformation.

The ribbon marks one section of the circuit. A branching tree connects the required locations while the qubit placement stays fixed.

</details>

**[10] Reducing the CNOT Count for Clifford+T Circuits on NISQ Architectures**  
V. Gheorghiu, J. Huang, S.M. Li, M. Mosca, P. Mukhopadhyay  
[Read the paper](https://arxiv.org/pdf/2011.12191) · [arXiv](https://arxiv.org/abs/2011.12191) · [Slides](https://sarahmengli.com/s/red_cnot_PLDI_Li.pdf) · [Video](https://www.youtube.com/watch?v=pn78Hy87Gcg) · [Benchmark data on GitHub](https://github.com/SarahMLi/cnotcount)<br>
[One-page illustration](illustrated/10.pdf) · [Full-resolution PNG](assets/originals/10.png)

### Why move the outputs back if we know where they are?

[![The mouse carries heavy parcels to cubbies. The pair rearrange the coloured labels above them instead.](assets/preview/12.webp)](illustrated/12.pdf)

Suppose two answers arrive at opposite ends of the chip from where we expected them. A compiler can swap the qubits back or update its record of where each answer lives. Which work can we avoid by keeping track?

<details>
<summary>How we approached it</summary>

A CNOT circuit maps input bits to sums modulo two. We write those sums in a binary matrix and simplify it until only a permutation remains. Our algorithm, PermRowCol, can choose a pivot off the diagonal, so each step can assign an output to a different physical qubit.

The parcels stay in their cubbies. Only their labels move. The compiler must carry the new locations into later gates or measurements.

</details>

**[12] Dynamic Qubit Routing with CNOT Circuit Synthesis for Quantum Compilation**  
A. Meijer-van de Griend, S.M. Li  
[Read the paper](https://arxiv.org/pdf/2205.00724) · [arXiv](https://arxiv.org/abs/2205.00724) · [PyZX on GitHub](https://github.com/Aerylia/pyzx/tree/rowcol) · [Slides](https://sarahmengli.com/s/IQC_2022_QubitMapping.pptx)<br>
[One-page illustration](illustrated/12.pdf) · [Full-resolution PNG](assets/originals/12.png)

## Quantum error correction

### Can we change the protection without disturbing the state?

[![The mouse holds a star between two containers. The cat opens a woven cover to reveal the star inside.](assets/preview/07.webp)](illustrated/07.pdf)

A logical qubit stores one quantum state across several physical qubits. The seven-qubit Steane code and the fifteen-qubit Reed–Muller code make different gates easy to perform. How can we switch codes without reading the logical qubit?

<details>
<summary>How we approached it</summary>

We draw the encoders as ZX diagrams and extend Steane with eight qubits in a fixed auxiliary state. The codes then differ in how three gauge qubits are set. We can measure and adjust these without learning the logical state. We also show code morphing by undoing part of an encoder.

The star is the unknown state. Switching changes its container. Morphing changes how part of the container is built.

</details>

**[7] Graphical CSS Code Transformation Using ZX Calculus**  
J. Huang, S.M. Li, L. Yeh, A. Kissinger, M. Mosca, M. Vasmer  
[Read the paper](https://arxiv.org/pdf/2307.02437) · [arXiv](https://arxiv.org/abs/2307.02437) · [Master’s thesis](https://uwspace.uwaterloo.ca/handle/10012/20193) · [Slides](https://sarahmengli.com/s/IQC_ZX_CSS-gmc5.pdf) · [Poster PDF](https://sarahmengli.com/s/ZX-CSSPoster.pdf)<br>
[One-page illustration](illustrated/07.pdf) · [Full-resolution PNG](assets/originals/07.png)

### Do a drawing, a circuit and a table describe the same encoder?

[![A pencil sketch, a string outline and a gridded pattern depict a tabby. The mouse compares their outlines.](assets/preview/11.webp)](illustrated/11.pdf)

Two encoders can put a qubit into the same protected subspace but disagree about which state means zero. Stabiliser checks specify the subspace. A complete tableau also records the logical X and Z operations and their signs. How can we translate between all three descriptions?

<details>
<summary>How we approached it</summary>

We rewrite the encoder’s ZX diagram to separate parity constraints from phases. This lets us extract a circuit and read off its checks and logical operators. To go back, we turn the tableau’s Pauli rows into projectors and restore the input wires.

The bow matters as much as the cat’s outline. To specify a Clifford encoder, we need the logical information as well as the checks.

</details>

**[11] A Three-Way Normal Form for Stabiliser Codes across ZX Diagrams, Circuits, and Tableaus**  
L. Yeh, J. Huang, A. Kissinger, S.M. Li, J. van de Wetering  
[Read the paper](https://qpl2026.github.io/assets/submissions/non-final/qpl2026-paper187.pdf) · [Recorded talk](https://hva-uva.cloud.panopto.eu/Panopto/Pages/Viewer.aspx?id=dcc6f13c-73aa-46c9-a4e0-b48a00c71383&start=1563.656377) · [Related poster](https://www.cl.cam.ac.uk/research/cascade/events/2026-11-24-posters/pdf/yeh1.pdf)<br>
[One-page illustration](illustrated/11.pdf) · [Full-resolution PNG](assets/originals/11.png)

## Fault-tolerant quantum computing

### Can we prepare a protected state without checking every fault pattern?

[![A patchwork quilt sits in a tangle of thread. The mouse stitches a seam between two finished squares.](assets/preview/08.webp)](illustrated/08.pdf)

A CSS state can be described by two families of checks, one using X operators and one using Z operators. In the seven-qubit Steane code, even logical zero is entangled. As the code grows, checking all possible combinations of faulty gates becomes expensive.

<details>
<summary>How we approached it</summary>

We simplify the checks and draw them as a two-colour ZX diagram. We split large nodes into cat-state circuits and schedule their connections. Each rewrite preserves the guarantee that, within the fault budget, any undetected output error can be represented by at most one error per fault.

The quilt squares are smaller preparation circuits. The way we join them matters. The proof uses the paper’s CSS noise model.

</details>

**[8] SpiderCSS: Scalable Fault-Tolerant CSS State Preparation**  
B. Poór, A.B. Khesin, S.M. Li, B. Rodatz, J. van de Wetering, R. Yeung  
[Read the paper](https://arxiv.org/pdf/2610.03714) · [arXiv](https://arxiv.org/abs/2610.03714) · [SpiderState slides](https://sarahmengli.com/s/SpiderState.pdf) · [SpiderCSS API](https://boldar99.github.io/spidercss/) · [SpiderCSS on GitHub](https://github.com/boldar99/spidercss)<br>
[One-page illustration](illustrated/08.pdf) · [Full-resolution PNG](assets/originals/08.png)

### Can two faults leave three errors without warning?

[![The mouse inspects a frayed strand alongside a sleeping cat, then checks a network of yarn on pegs.](assets/preview/09.webp)](illustrated/09.pdf)

A cat state is an equal superposition of all zeros and all ones. It helps measure a property shared by several qubits. An early fault can spread through later gates. How few CNOT gates can prepare the state while controlling this spread?

<details>
<summary>How we approached it</summary>

We mark the outputs on a graph. Cutting a connection models a fault. Flipping every bit leaves a cat state unchanged, so we count flips on the smaller side. If cutting in two places leaves three outputs on each side, two faults can cause three undetected flips. We rule out dangerous cuts and recover a circuit from a spanning tree.

A single snag can tug several loops. We look for sparse graphs that rule out dangerous cuts within the chosen fault budget.

</details>

**[9] SpiderCat: Optimal Fault-Tolerant Cat State Preparation**  
A.B. Khesin, S.M. Li, B. Poór, B. Rodatz, J. van de Wetering, R. Yeung  
[Read the paper](https://arxiv.org/pdf/2603.05391) · [arXiv](https://arxiv.org/abs/2603.05391) · [One-page summary](https://sarahmengli.com/s/cat-state-prep-one-page.pdf) · [Three-page summary](https://sarahmengli.com/s/cat-state-prep-three-page.pdf) · [Slides](https://sarahmengli.com/s/SpiderCat-slides.pdf) · [Poster PDF](https://sarahmengli.com/s/SpiderCat-Print-Ready.pdf) · [SpiderCat API](https://boldar99.github.io/spidercat/) · [SpiderCat on GitHub](https://github.com/boldar99/spidercat)<br>
[One-page illustration](illustrated/09.pdf) · [Full-resolution PNG](assets/originals/09.png)

## [Quantum Circuit Zoo](https://qc-outreach.github.io/quantum-circuit-zoo/)

[Zoo map](https://qc-outreach.github.io/quantum-circuit-zoo/#zoo-map) · [English tour](https://youtu.be/XRixqoJ3iJU) · [中文导览](https://youtu.be/-1sx6qKggA4)

[Circuit families](https://qc-outreach.github.io/quantum-circuit-zoo/#families/all) · [Rewrite rules](https://qc-outreach.github.io/quantum-circuit-zoo/#rules/all) · [Completeness](https://qc-outreach.github.io/quantum-circuit-zoo/#map/ct/2) · [Synthesis](https://qc-outreach.github.io/quantum-circuit-zoo/#synthesis) · [Normal forms](https://qc-outreach.github.io/quantum-circuit-zoo/#normal-forms) · [Open problems](https://qc-outreach.github.io/quantum-circuit-zoo/#open)

---

[Search the papers and resources](https://sarahmmmli.github.io/academic-homepage/#papers). Try `SpiderCat slides`, `GitHub` or a coauthor’s name. See [editing and export notes](tools/EDITING.md).

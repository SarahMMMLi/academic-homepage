# Sarah Meng Li

PhD student in Computer Science · University of Amsterdam, QuSoft & CWI

<a href="https://www.linkedin.com/in/sarah-li/" title="LinkedIn"><img width="34" height="34" src="assets/icons/linkedin.svg" alt="LinkedIn"></a> &nbsp; <a href="mailto:sarah.li@uva.nl" title="sarah.li@uva.nl"><img width="34" height="34" src="assets/icons/email.svg" alt="sarah.li@uva.nl"></a> &nbsp; <a href="https://scholar.google.com/citations?user=PvIx1RcAAAAJ&amp;hl=en" title="Google Scholar"><img width="34" height="34" src="assets/icons/googlescholar.svg" alt="Google Scholar"></a> &nbsp; <a href="https://x.com/SarahMMMLi" title="X"><img width="34" height="34" src="assets/icons/x.svg" alt="X"></a> &nbsp; <a href="https://www.youtube.com/@sarah-meng-li" title="YouTube"><img width="34" height="34" src="assets/icons/youtube.svg" alt="YouTube"></a> &nbsp; <a href="https://github.com/SarahMMMLi" title="GitHub"><img width="34" height="34" src="assets/icons/github.svg" alt="GitHub"></a> &nbsp; <a href="https://sarahmengli.com/" title="Personal website"><img width="34" height="34" src="assets/icons/website.svg" alt="Personal website"></a>

## About

I work on **fault-tolerant quantum compilation**. My goal is to develop scalable compilation methods that minimise resource overhead while guaranteeing fault tolerance.

I use algebraic number theory to study the structure of quantum circuit families, with applications to the exact synthesis and optimisation of logical circuits.

I use ZX calculus to understand how quantum information flows through quantum protocols and to construct fault-tolerant circuits that implement them.

I created and curate the [Quantum Circuit Zoo](https://qc-outreach.github.io/quantum-circuit-zoo/), an interactive guide to circuit synthesis, rewrite rules and open problems.

## Research

[CV](assets/Sarah-Meng-Li-CV.pdf)

[Quantum circuits](#quantum-circuits) · [NISQ](#nisq) · [Quantum error correction](#quantum-error-correction) · [Fault-tolerant quantum computing](#fault-tolerant-quantum-computing)

## Quantum circuits

### How can we verify that a set of circuit rules is complete?

[![A person compares a paper’s claim and its formal statement. An LLM helps draft the proof for checking in Agda or Lean.](assets/preview/01.webp)](assets/originals/01.png)

We check the theorem and its definitions against the paper. In this work, Agda checks the proof. [Adapted from Fig. 1 · p. 3](https://arxiv.org/pdf/2612.27300#page=3)

Two circuits have the same effect. Can we replace one with the other using just the listed rules? The rule set is complete if it can prove every true circuit equality in its family. A single missing step can put an entire proof in doubt.

<details>
<summary>How we approached it</summary>

We formalise the circuit rules in Agda. A language model helps translate the paper’s argument into a proof that Agda can check. When one result relies on another, Agda also checks that the assumptions match.

A proof can pass every formal check and still answer the wrong question if the definitions differ from those in the paper.

</details>

**[1] EquaCert: Verifying Completeness Results for Quantum Circuits in Agda**  
X. Bian, S.M. Li, J. van de Wetering, Y. Feng  
[Read the paper](https://arxiv.org/pdf/2612.27300) · [arXiv](https://arxiv.org/abs/2612.27300) · [EquaCert on GitHub](https://github.com/qc-outreach/EquaCert) · [Quantum Circuit Zoo](https://qc-outreach.github.io/quantum-circuit-zoo/)<br>
[Full-resolution PNG](assets/originals/01.png)

### Can one rule book work for both five and seven levels?

[![Alternating Z and X blocks form a staircase from n qudits down to one.](assets/preview/02.webp)](assets/originals/02.png)

Each Z–X pair acts on one fewer qudit. The last pair acts on just one. [Adapted from Definition 3.2, right-hand circuit · p. 19](https://arxiv.org/pdf/2609.40106#page=19)

A qudit has p basis states. X cycles through them and Z changes their phases. Conjugating a product of X and Z by a Clifford circuit gives another such product, up to phase. Can the same recipe give a complete set of rules for every odd prime p?

<details>
<summary>How we approached it</summary>

We track what happens to X and Z on each wire, first setting phases aside. The resulting table uses arithmetic modulo p. We build a standard circuit for this table. Comparing it with the original tells us which Pauli correction and overall phase to restore.

For p = 5 and p = 7 the construction follows the same steps. The rules themselves depend on p.

</details>

**[2] A Complete and Natural Rule Set for Multi-Qudit Clifford Circuits in All Odd Prime Dimensions**  
X. Bian, S.M. Li, N.J. Ross, J. van de Wetering, Y. Zhao  
[Read the paper](https://arxiv.org/pdf/2609.40106) · [arXiv](https://arxiv.org/abs/2609.40106) · [Three-page summary](https://sarahmengli.com/s/qudit-ext-abs.pdf) · [Slides](https://sarahmengli.com/s/qudit-slides-sarah.pdf) · [Agda proof on GitHub](https://github.com/qc-outreach/EquaCert/blob/main/Agda/Examples/Groups/Clifford%2BMinusOne/Qupit/MainTheorem.agda)<br>
[Full-resolution PNG](assets/originals/02.png)

### Can equivalent qutrit Clifford circuits be rewritten alike?

[![The gate g and circuit N on the left become a single N′ block after successive rewrites.](assets/preview/03.webp)](assets/originals/03.png)

Successive rewrites absorb gate g into the normal form N, giving N′. [Adapted from Fig. 2 · p. 3](https://arxiv.org/pdf/2508.14670#page=3)

A qutrit is a three-level quantum system. Two strings of Clifford gates can look very different yet perform the same operation. A normal form picks one standard circuit for each operation. Can local moves always get us there?

<details>
<summary>How we approached it</summary>

We build a standard sequence from small blocks. Pushing a gate through one block can leave extra gates behind, which later blocks can absorb. Count the gates still waiting before each block. The first count that changes always decreases, so the procedure ends.

A unique normal form lets us compare two circuits by reducing both. The comparison includes the overall phase.

</details>

**[3] A Complete and Natural Rule Set for Multi-Qutrit Clifford Circuits**  
S.M. Li, M. Mosca, N.J. Ross, J. van de Wetering, Y. Zhao  
[Read the paper](https://arxiv.org/pdf/2508.14670) · [arXiv](https://arxiv.org/abs/2508.14670) · [Proceedings](https://doi.org/10.4204/EPTCS.426.2) · [Supplement](https://cgi.cse.unsw.edu.au/~eptcs/Published/QPL2025/Papers/101/anc/supplement.pdf) · [Slides](https://drive.google.com/file/d/1nQWYLXOQ-81qu_QqpFjcOLTwM1az-Mfm/view?usp=sharing) · [Agda proof on GitHub](https://github.com/qc-outreach/EquaCert/blob/main/Agda/Examples/Groups/Qutrit-Clifford/MainTheorem.agda)<br>
[Full-resolution PNG](assets/originals/03.png)

### How can we hit a target exactly with a small set of gates?

[![All fourteen 8 by 8 patterns A to N in order. A dark square denotes one and a small grey dot denotes zero.](assets/preview/05.webp)](assets/originals/05.png)

For three qubits, the global synthesis algorithm uses these 14 patterns of odd and even numerators. [Adapted from Fig. 1 · p. 9](https://arxiv.org/pdf/2305.11305#page=9)

We want to synthesise a real orthogonal matrix using X, CNOT, Toffoli, and Hadamard gates. Its entries have integer numerators and a common denominator (√2)ᵏ. Reducing one column can increase the denominators in later columns.

<details>
<summary>How we approached it</summary>

For three qubits we look at the whole matrix at once. The parity pattern of the numerators tells us how to reduce the denominator. For any number of qubits, we can instead use one Householder reflection per column. The full circuit returns its extra qubit to zero.

Take the smallest possible k. For k ≥ 2, the 14 patterns cover all cases up to row and column permutations and transposition. Squares mark odd numerators and dots mark even ones.

</details>

**[5] Improved Synthesis of Toffoli-Hadamard Circuits**  
M. Amy, A.N. Glaudell, S.M. Li, N.J. Ross  
[Read the paper](https://arxiv.org/pdf/2305.11305) · [arXiv](https://arxiv.org/abs/2305.11305) · [Slides](https://sarahmengli.com/s/PCMI_ImpSyn.pdf) · [Related poster · VCQ 2022](https://sarahmengli.com/s/VCQ_2022_Poster.pdf) · [Video](https://www.youtube.com/watch?v=PLh0BoWJRmo)<br>
[Full-resolution PNG](assets/originals/05.png)

### Why do different reductions of the same matrix agree?

[![A square with paths from s through r or t to q, with single horizontal and double vertical arrows.](assets/preview/06.webp)](assets/originals/06.png)

The simple step G and the normal step N extend to equivalent paths from s to q. [Adapted from Lemma 4.7, commuting square · p. 7](https://arxiv.org/pdf/2106.01175#page=7)

A dyadic fraction is an integer divided by a power of two. An orthogonal matrix preserves lengths and angles. Can we reduce every such dyadic matrix to the identity and explain why two different reductions agree?

<details>
<summary>How we approached it</summary>

We group odd numerators in fours, change signs, and use double Hadamards to reduce denominators. To prove completeness, we show that a different first step can always be reconciled with the prescribed reduction.

A single arrow is a simple step and a double arrow is a normal reduction. The primed labels denote sequences of steps.

</details>

**[6] Generators and Relations for the Group Oₙ(ℤ[1/2])**  
S.M. Li, N.J. Ross, P. Selinger  
[Read the paper](https://arxiv.org/pdf/2106.01175) · [arXiv](https://arxiv.org/abs/2106.01175) · [Slides](https://sarahmengli.com/s/intrel_QPL2021.pdf) · [Video](https://www.youtube.com/watch?v=1P9_vbXdHEE) · [Agda proof on GitHub](https://github.com/qc-outreach/EquaCert/blob/main/Agda/Examples/Groups/CCX%2BHH-TwoLevel/MainTheorem.agda)<br>
[Full-resolution PNG](assets/originals/06.png)

## NISQ

### When is a longer route more reliable?

[![Seven qubits form two rows joined by qubit 3. Each link carries its error rate, with the largest on the 3–5 link.](assets/preview/04.webp)](assets/originals/04.png)

Of the six links in this Nairobi simulation, 3–5 has the highest CNOT error rate (0.01016). [Adapted from Fig. 23(a–b) · p. 51](https://arxiv.org/pdf/2405.19891#page=51)

A CNOT flips its target bit when its control is one. On a chip, some connections implement this gate more reliably than others. Even if a route uses fewer gates, it may cross the noisiest connection.

<details>
<summary>How we approached it</summary>

Fidelity measures how closely a noisy operation matches an ideal one. We weight each connection by its CNOT error rate. The compiler compares branching routes that connect the required qubits and uses the estimated loss in fidelity to choose what to build next.

Our fidelity estimate assumes sequential CNOTs, Pauli noise, and noiseless idle qubits.

</details>

**[4] Improving the Fidelity of CNOT Circuits on NISQ Hardware**  
D. Kim, M. Kim, S.M. Li, M. Mosca  
[Read the paper](https://arxiv.org/pdf/2405.19891) · [arXiv](https://arxiv.org/abs/2405.19891) · [Slides](https://sarahmengli.com/s/IWQC_2024_final_version.pdf) · [Poster PDF](https://sarahmengli.com/s/QPL_routing_2024_v2.pdf)<br>
[Full-resolution PNG](assets/originals/04.png)

### Can we connect distant qubits without swapping them back and forth?

[![On a six-qubit grid the path 1–2–3–4–5 splits into 1–2–3, 3–4 and 4–5. Qubit 1 is the pivot.](assets/preview/10.webp)](assets/originals/10.png)

The highlighted path connects qubits 1, 3, 4, and 5 via qubit 2. It splits into three subtrees. [Adapted from Fig. 4 (tree and subtrees) · p. 26](https://arxiv.org/pdf/2011.12191#page=26)

Imagine three qubits in a row. A CNOT should flip the last bit when the first is one, leaving the middle bit unchanged. Only neighbours can interact. Swapping neighbouring states costs three CNOTs in the standard decomposition. Can we avoid those swaps?

<details>
<summary>How we approached it</summary>

We split a Clifford+T circuit at Hadamard gates. In each section we record which parities receive a phase. A parity is a sum of bits modulo two. We connect the relevant qubits along a tree, compute the parities, apply their phases and restore the required output transformation.

The filled circle marks the pivot, qubit 1. Each subtree on the right uses the matching edges on the left.

</details>

**[10] Reducing the CNOT Count for Clifford+T Circuits on NISQ Architectures**  
V. Gheorghiu, J. Huang, S.M. Li, M. Mosca, P. Mukhopadhyay  
[Read the paper](https://arxiv.org/pdf/2011.12191) · [arXiv](https://arxiv.org/abs/2011.12191) · [Slides](https://sarahmengli.com/s/red_cnot_PLDI_Li.pdf) · [Video](https://www.youtube.com/watch?v=pn78Hy87Gcg) · [Benchmark data on GitHub](https://github.com/SarahMLi/cnotcount)<br>
[Full-resolution PNG](assets/originals/10.png)

### Why move the outputs back if we know where they are?

[![Two five-wire circuits use six and three SWAPs respectively. The 1 ⊕ 9 output moves from the fifth wire to the fourth.](assets/preview/12.webp)](assets/originals/12.png)

The numbers label qubits. Keeping the new order saves three SWAPs and cuts the CNOT count from 19 to 10. [Adapted from Fig. 2(b–c) · p. 3](https://arxiv.org/pdf/2205.00724#page=3)

Suppose two answers arrive at opposite ends of the chip from where we expected them. A compiler can swap the qubits back or update its record of where each answer lives. Which work can we avoid by keeping track?

<details>
<summary>How we approached it</summary>

A CNOT circuit maps input bits to sums modulo two. We write those sums in a binary matrix and simplify it until only a permutation remains. Our algorithm, PermRowCol, can choose a pivot off the diagonal, so each step can assign an output to a different physical qubit.

Later gates and measurements must use the updated output locations.

</details>

**[12] Dynamic Qubit Routing with CNOT Circuit Synthesis for Quantum Compilation**  
A. Meijer-van de Griend, S.M. Li  
[Read the paper](https://arxiv.org/pdf/2205.00724) · [arXiv](https://arxiv.org/abs/2205.00724) · [PyZX on GitHub](https://github.com/Aerylia/pyzx/tree/rowcol) · [Slides](https://sarahmengli.com/s/IQC_2022_QubitMapping.pptx)<br>
[Full-resolution PNG](assets/originals/12.png)

## Quantum error correction

### Can we change the protection without disturbing the state?

[![A k₁π phase passes through an X spider to outputs 2, 3, 10, and 11.](assets/preview/07.webp)](assets/originals/07.png)

When the first gauge measurement gives −1 (k₁ = 1), the correction acts on qubits 2, 3, 10, and 11. [Adapted from Fig. 8(iv–v) · p. 15](https://arxiv.org/pdf/2307.02437#page=15)

A logical qubit stores one quantum state across several physical qubits. The seven-qubit Steane code and the fifteen-qubit Reed–Muller code make different gates easy to perform. How can we switch codes without reading the logical qubit?

<details>
<summary>How we approached it</summary>

We draw the encoders as ZX diagrams and extend Steane with eight qubits in a fixed auxiliary state. The codes then differ in how three gauge qubits are set. We can measure and adjust these without learning the logical state. We also show code morphing by undoing part of an encoder.

Here k₁ records the first gauge measurement. The π-copy rule moves its effect to the four outputs numbered in red.

</details>

**[7] Graphical CSS Code Transformation Using ZX Calculus**  
J. Huang, S.M. Li, L. Yeh, A. Kissinger, M. Mosca, M. Vasmer  
[Read the paper](https://arxiv.org/pdf/2307.02437) · [arXiv](https://arxiv.org/abs/2307.02437) · [Master’s thesis](https://uwspace.uwaterloo.ca/handle/10012/20193) · [Slides](https://sarahmengli.com/s/IQC_ZX_CSS-gmc5.pdf) · [Poster PDF](https://sarahmengli.com/s/ZX-CSSPoster.pdf)<br>
[Full-resolution PNG](assets/originals/07.png)

## Fault-tolerant quantum computing

### Can we prepare a protected state without checking every fault pattern?

[![Two ZX diagrams have seven outputs each. On the right, three teal nodes have each become a loop of four nodes.](assets/preview/08.webp)](assets/originals/08.png)

SpiderCSS uses SpiderCat to turn each four-legged Z-spider into a loop of four three-legged spiders. [Adapted from Fig. 5, step 1.3.2 · p. 9](https://arxiv.org/pdf/2610.03714#page=9)

A CSS state can be described by two families of checks, one using X operators and one using Z operators. In the seven-qubit Steane code, even logical zero is entangled. As the code grows, checking all possible combinations of faulty gates becomes expensive.

<details>
<summary>How we approached it</summary>

We simplify the checks and draw them as a two-colour ZX diagram. We split large nodes into cat-state circuits and schedule their connections. Each rewrite preserves the guarantee that, within the fault budget, any undetected output error can be represented by at most one error per fault.

The two diagrams have the same fault behaviour under the CSS noise model used in this paper.

</details>

**[8] SpiderCSS: Scalable Fault-Tolerant CSS State Preparation**  
B. Poór, A.B. Khesin, S.M. Li, B. Rodatz, J. van de Wetering, R. Yeung  
[Read the paper](https://arxiv.org/pdf/2610.03714) · [arXiv](https://arxiv.org/abs/2610.03714) · [SpiderState slides](https://sarahmengli.com/s/SpiderState.pdf) · [SpiderCSS API](https://boldar99.github.io/spidercss/) · [SpiderCSS on GitHub](https://github.com/boldar99/spidercss)<br>
[Full-resolution PNG](assets/originals/08.png)

### Can two faults leave three errors without warning?

[![Twelve gold strokes mark edges of a graph fragment. The six boundary vertices are labelled A, B, C and their primed partners.](assets/preview/09.webp)](assets/originals/09.png)

Each gold tick marks one output qubit. Identifying A, B, and C with their primed partners gives the Petersen graph. [Adapted from Fig. 21 · p. 39](https://arxiv.org/pdf/2603.05391#page=39)

A cat state is an equal superposition of all zeros and all ones. It helps measure a property shared by several qubits. An early fault can spread through later gates. How few CNOT gates can prepare the state while controlling this spread?

<details>
<summary>How we approached it</summary>

We mark outputs on a graph and model faults by cutting edges. Flipping every bit leaves a cat state unchanged, so we count flips on the smaller side of the cut. In a six-output example, if cutting two edges separates the outputs into two groups of three, two faults can leave three undetected flips.

For four faults, the Petersen graph obtained by identifying the three labelled pairs has 10 vertices and 12 marks. Their ratio, 5/6, is optimal.

</details>

**[9] SpiderCat: Optimal Fault-Tolerant Cat State Preparation**  
A.B. Khesin, S.M. Li, B. Poór, B. Rodatz, J. van de Wetering, R. Yeung  
[Read the paper](https://arxiv.org/pdf/2603.05391) · [arXiv](https://arxiv.org/abs/2603.05391) · [One-page summary](https://sarahmengli.com/s/cat-state-prep-one-page.pdf) · [Three-page summary](https://sarahmengli.com/s/cat-state-prep-three-page.pdf) · [Slides](https://sarahmengli.com/s/SpiderCat-slides.pdf) · [Poster PDF](https://sarahmengli.com/s/SpiderCat-Print-Ready.pdf) · [SpiderCat API](https://boldar99.github.io/spidercat/) · [SpiderCat on GitHub](https://github.com/boldar99/spidercat)<br>
[Full-resolution PNG](assets/originals/09.png)

## [Quantum Circuit Zoo](https://qc-outreach.github.io/quantum-circuit-zoo/)

[Zoo map](https://qc-outreach.github.io/quantum-circuit-zoo/#zoo-map) · [English tour](https://youtu.be/XRixqoJ3iJU) · [中文导览](https://youtu.be/-1sx6qKggA4)

[Circuit families](https://qc-outreach.github.io/quantum-circuit-zoo/#families/all) · [Rewrite rules](https://qc-outreach.github.io/quantum-circuit-zoo/#rules/all) · [Completeness](https://qc-outreach.github.io/quantum-circuit-zoo/#map/ct/2) · [Synthesis](https://qc-outreach.github.io/quantum-circuit-zoo/#synthesis) · [Normal forms](https://qc-outreach.github.io/quantum-circuit-zoo/#normal-forms) · [Open problems](https://qc-outreach.github.io/quantum-circuit-zoo/#open)

---

[Search the papers and resources](https://sarahmmmli.github.io/academic-homepage/#papers). Try `SpiderCat slides`, `GitHub` or a coauthor’s name. See [editing and export notes](tools/EDITING.md).

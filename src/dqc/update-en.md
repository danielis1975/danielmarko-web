## Part I — Where we were and what has changed

In August 2026 our ["Candidate Ladder"](/dqc/ladder) for DQC (Discrete Quantum Spacetime) stopped at gravity with a cautious sentence: clocks near matter tick differently in the automaton, but **real attraction had not been measured**, and it lacked a mathematical "engine". At that point DQC geometry meant just a single number in each cell: the clock rate.

Three months later the picture is different. After my sleepless nights and hundreds of hours, the machine has a new build, and that build went through fifteen pre-registered sealed tests. Fourteen passed. One ended as unreadable, and we repeated it with a better instrument. We are writing this update now because the most important one finished just last night, on 14 November 2026: a lump of matter orbits a heavy source in our automaton (the DQC software model) along an ellipse, and that ellipse **slowly turns at the same rate at which Mercury's orbit turns around the Sun** (agreement with the theory to within 1 to 2%). This is the very effect with which Einstein convinced the world in 1915 that his theory of gravity was right.

On this page I will try to explain what exactly was achieved, what was not, and why the whole programme is heading for a question to which physics has no answer today: how gravity behaves in a world of quanta.

One thing I will say openly right at the start. Behind the whole programme lies my personal bet that the universe works like a software program. I have carried this intuition for more than two decades; the first version of my text “The Universe Does Not Play Dice – It Plays a Computer Game” was written back in 2008. After that the idea lay in a drawer for many years: one person could not have built such a machine in his evenings. It waited for the age of artificial intelligence, which has only now lent it hands. Without that old intuition this work would not exist. It is a bet, not a result: what is really measured and what is not, I keep apart in the text below.

<aside class="concept">
<span class="concept-tag">Reminder</span>
<h4>What DQC is</h4>
<p>A grid of cells, each holding whole numbers, and one rule that recomputes them at every "tick" from their neighbours. Everything is exact to the last bit, and the whole world of the automaton can be run backwards to the very beginning. The project tests how much real physics can be got out of such a machine. It is not proven, but my personal bet is that the universe <em>really is</em> such a machine.</p>
</aside>

### The new build: ten numbers and one ledger

Picture one cell of the spacetime grid as a small imaginary cube in a vast 3D chessboard, a mathematical matrix (fittingly, "the Matrix"). In the new model it holds **10 stored numbers** that together describe the local state of the geometry:

- **one number** says how fast clocks run in that cell,
- **three numbers** say whether and where space "drags" or "pushes" the flow of numbers (like a current in a river),
- **six numbers** say how the cell is stretched: in which direction a metre is longer and in which it is shorter.

Ten is no accident. Einstein's theory has exactly that many independent numbers at every point; physicists call them the metric.

Above them watches a relentless and exact **ledger**: four numbers that record how much energy and momentum the cell holds right now. The ledger is kept exactly, in whole numbers as indivisible tokens of information: no decimal values, remainders from division or inaccuracies. Energy, in its basic units, the tokens, cannot be lost from a cell or appear in it; it can only flow into a neighbouring cell, and whatever one cell loses, another gains, exactly, to the bit.

The whole mechanism of gravity is then a loop of two linked principles:

1. **What is written in the ledger bends the registers of geometry.** Where there is a lot of energy, clocks slow down and space stretches. The change spreads into the surroundings as a wave, at a finite speed.
2. **Matter reads the registers.** From them it knows how fast its clocks run and how long a metre is, and it moves accordingly.

<figure>
<svg viewBox="0 0 660 270" role="img" aria-label="One grid cell: ten numbers of geometry (one for the clock rate, three for the dragging of space, six for stretching), the ledger of energy and momentum, and matter. The ledger bends the geometry, matter reads the geometry, and matter writes into the ledger.">
  <defs>
    <marker id="au1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="currentColor"/>
    </marker>
  </defs>
  <text x="30" y="24" class="dim">ONE GRID CELL</text>
  <rect x="30" y="36" width="380" height="96" class="bx"/>
  <text x="46" y="58" class="big">Geometry: 10 numbers</text>
  <rect x="46" y="70" width="104" height="48" class="bxd"/>
  <text x="98" y="90" text-anchor="middle">1 number</text>
  <text x="98" y="107" text-anchor="middle" class="dim">clock rate</text>
  <rect x="162" y="70" width="104" height="48" class="bxd"/>
  <text x="214" y="90" text-anchor="middle">3 numbers</text>
  <text x="214" y="107" text-anchor="middle" class="dim">dragging of space</text>
  <rect x="278" y="70" width="118" height="48" class="bxd"/>
  <text x="337" y="90" text-anchor="middle">6 numbers</text>
  <text x="337" y="107" text-anchor="middle" class="dim">stretching of space</text>

  <rect x="30" y="186" width="380" height="60" class="bxa"/>
  <text x="46" y="210" class="big acc">Ledger: 4 numbers</text>
  <text x="46" y="230" class="acc">energy and momentum, conserved to the bit</text>

  <rect x="490" y="96" width="140" height="70" class="bx"/>
  <text x="560" y="126" text-anchor="middle" class="big">Matter</text>
  <text x="560" y="145" text-anchor="middle" class="dim">a wave in the same grid</text>

  <g color="var(--color-accent)"><line x1="150" y1="186" x2="150" y2="138" class="wa" marker-end="url(#au1)"/></g>
  <text x="162" y="166" class="acc">1 · ledger bends geometry</text>
  <g color="currentColor"><line x1="410" y1="84" x2="486" y2="112" class="w" marker-end="url(#au1)"/></g>
  <text x="424" y="78" class="dim">2 · matter reads</text>
  <g color="var(--color-accent-2)"><line x1="520" y1="166" x2="414" y2="210" class="ws" marker-end="url(#au1)"/></g>
  <text x="474" y="216" class="acc2">matter writes to the ledger</text>
</svg>
<figcaption>The loop of the new build. Matter writes into the ledger, the ledger bends the geometry, and matter reads the geometry. There is no random number and no rounding anywhere in it; every step can be reversed exactly.</figcaption>
</figure>

<aside class="concept">
<span class="concept-tag">Concept</span>
<h4>Sealed test</h4>
<p>Every test is written down first: what will be measured, what number should come out and within what band. Alongside that, the <em>wrong</em> variants of the rules are named in advance, the ones that must fail on that same test; otherwise the test would prove nothing. The text and the program are saved in a version-control system, and only then is the run launched, on settings nobody has seen until then. The result can no longer be adjusted. All numbers on this page come from such honest runs unless stated otherwise.</p>
</aside>

## Part II — The scoreboard

The software model of spacetime can be pictured as a house with four floors. The higher you go, the greater the difficulty and the more things must work at once: on the first floor the field is only formed, on the fourth two bodies attract each other through a field that they create themselves.

<figure>
<svg viewBox="0 0 660 250" role="img" aria-label="The four floors of the build and the status of each: the field alone and matter in a finished field are sealed almost completely, the closed loop halfway, two live bodies only at the beginning.">
  <text x="30" y="24" class="dim">FOUR FLOORS OF THE BUILD (rough estimate, not measured)</text>
  <rect x="30" y="38" width="600" height="44" class="bx"/>
  <text x="46" y="65" class="big">4 · Two live bodies</text>
  <text x="250" y="65" class="dim">bodies create and read the field, and move</text>
  <rect x="540" y="52" width="18" height="14" class="bxa"/><rect x="562" y="52" width="18" height="14" class="bxd"/><rect x="584" y="52" width="18" height="14" class="bxd"/><rect x="606" y="52" width="18" height="14" class="bxd"/>
  <rect x="30" y="88" width="600" height="44" class="bx"/>
  <text x="46" y="115" class="big">3 · Closed loop</text>
  <text x="250" y="115" class="dim">a body in its own field, a standing pair</text>
  <rect x="540" y="102" width="18" height="14" class="bxa"/><rect x="562" y="102" width="18" height="14" class="bxa"/><rect x="584" y="102" width="18" height="14" class="bxd"/><rect x="606" y="102" width="18" height="14" class="bxd"/>
  <rect x="30" y="138" width="600" height="44" class="bx"/>
  <text x="46" y="165" class="big">2 · Matter in a finished field</text>
  <text x="250" y="165" class="dim">light, clocks, fall, orbit</text>
  <rect x="540" y="152" width="18" height="14" class="bxa"/><rect x="562" y="152" width="18" height="14" class="bxa"/><rect x="584" y="152" width="18" height="14" class="bxa"/><rect x="606" y="152" width="18" height="14" class="bxa"/>
  <rect x="30" y="188" width="600" height="44" class="bx"/>
  <text x="46" y="215" class="big">1 · The field alone</text>
  <text x="250" y="215" class="dim">waves of geometry, radiation</text>
  <rect x="540" y="202" width="18" height="14" class="bxa"/><rect x="562" y="202" width="18" height="14" class="bxa"/><rect x="584" y="202" width="18" height="14" class="bxa"/><rect x="606" y="202" width="18" height="14" class="bxd"/>
</svg>
<figcaption>A solid segment means a sealed result, a dashed one open work. The two lower floors are finished down to the level of fine corrections, the two upper ones are at the beginning.</figcaption>
</figure>

### Floor 1: the field alone

<ul class="score">
<li><span class="val">0.998 / 0.996 / 1.008 of the formula</span><span><strong>Gravitational waves are radiated as in the textbook.</strong> An oscillating source in a cube of 160 × 160 × 160 cells radiates waves of geometry. How much energy they carry, how they weaken with distance, which directions they go in and how that depends on the speed of oscillation all agree with the formula used to compute gravitational waves from orbiting stars.</span></li>
<li><span class="val">double the wave energy, to 1%</span><span><strong>The waves' own energy also slows clocks.</strong> In Einstein's theory, in fact, not only matter "weighs", but the energy of the field as well. In our automaton this can be honestly measured: a wave of geometry with no matter at all slows clocks exactly as it should. An older version of the accounting, in which part of the wave energy was missing, kept failing that same test.</span></li>
</ul>

### Floor 2: matter reads a finished field

Here the field is prescribed and stationary, and the test is whether matter and light read it correctly.

<ul class="score">
<li><span class="val">0.997 to 0.9998 of Einstein's value</span><span><strong>Light bends near matter twice as much as Newton expected.</strong> The bending of light at the Sun was the first confirmation of Einstein's theory in 1919; the difference from Newton comes precisely from the stretching of space. In the automaton both the bending and the delay of the ray come out according to Einstein's value, independently of the colour of the light.</span></li>
<li><span class="val">difference in fall below 0.04%</span><span><strong>Different bodies fall alike.</strong> Two different lumps of matter released in the same field fall at the same speed. It is Galileo's experiment at the Leaning Tower, here done on whole numbers.</span></li>
<li><span class="val">one geometry for everyone</span><span><strong>Clocks, rulers and waves all see the same space.</strong> Two different bodies and a wave measure the same geometry, including fine second-order corrections. This is not a given: in a badly designed model each kind of matter would "feel" a different space.</span></li>
<li><span class="val">0.1 to 0.4% from theory</span><span><strong>The bending of light also holds in the fine second-order correction.</strong> In a stronger field a second, subtler correction with an exactly known value is added to the bending of light. The automaton hit it in two independent tests. Other reasonable-looking variants of the rules missed by 6 to 14% and were eliminated by these tests.</span></li>
<li><span class="val">up to 40% of the speed of light</span><span><strong>A moving body behaves according to special relativity.</strong> A lump of matter flying through the grid contracts and its energy grows exactly according to Einstein's formulas, although the grid beneath it stands still.</span></li>
<li><span class="val">1.066 and 1.060 against 1.0495</span><span><strong>The ellipse of the orbit turns like the orbit of Mercury.</strong> The first finale of the programme. A lump of matter went around the heavy source three times, 47,462 ticks in all, and after each orbit its ellipse had turned a little. The rate of turning agrees with Einstein's theory to within 1 to 2%. The old rule for reading the field would have given three times as much and was eliminated by the test.</span></li>
</ul>

<figure>
<svg viewBox="0 0 660 300" role="img" aria-label="The ellipse of the orbit around the source turns a little after each orbit; three successive orbits form a rosette.">
  <text x="30" y="24" class="dim">FIRST FINALE: PRECESSION OF THE ELLIPSE</text>
  <g transform="translate(300,160)">
    <ellipse cx="-36" cy="0" rx="120" ry="114" class="w"/>
    <ellipse cx="-36" cy="0" rx="120" ry="114" class="wd" transform="rotate(22)"/>
    <ellipse cx="-36" cy="0" rx="120" ry="114" class="wa" transform="rotate(44)"/>
    <circle cx="0" cy="0" r="9" fill="var(--color-accent-2)"/>
    <circle cx="84" cy="0" r="5" fill="currentColor"/>
  </g>
  <text x="318" y="148" class="acc2">source</text>
  <text x="394" y="152">matter</text>
  <text x="470" y="70" class="dim">orbit 1</text>
  <text x="470" y="90" class="dim">orbit 2 (dashed)</text>
  <text x="470" y="110" class="acc">orbit 3</text>
  <text x="470" y="150">Newton: it stays put.</text>
  <text x="470" y="170">Einstein: it turns.</text>
  <text x="470" y="200" class="acc">Automaton: it turns</text>
  <text x="470" y="218" class="acc">at Einstein's rate.</text>
</svg>
<figcaption>An orbit in the automaton (schematic, the rotation is exaggerated). For Mercury this turning (technically, perihelion precession) amounts to 43 arcseconds per century; in the test the field is much stronger so that the effect can be measured within three orbits.</figcaption>
</figure>

### Floors 3 and 4: the loop closes

On the higher floors the bodies create the field themselves. This is where the model is youngest.

<ul class="score">
<li><span class="val">self-force zero, within the band</span><span><strong>A body does not push itself.</strong> A lump of matter sitting in its own field stays where it is. It sounds trivial, but it is the first thing to go wrong in a badly closed loop: the body would begin to accelerate itself.</span></li>
<li><span class="val">sum of forces within the band</span><span><strong>Action and reaction for a standing pair.</strong> Two bodies attract each other through the field with equal and opposite forces. Other combinations of rules failed on the same test.</span></li>
<li><span class="val">momentum to 0.03 to 0.24%</span><span><strong>Two bodies released from rest fall towards each other.</strong> The first sealed test in which two bodies move in a field that they create themselves. What one body gains, the other body and the field lose, to a fraction of a percent. The test lasts only about two hundred ticks; for longer we do not yet know (see below).</span></li>
</ul>

## Part III — What does not work and what we do not know

The scoreboard has to be read together with this part. Without it, it would be an advertisement.

- **A long run of two live bodies falls apart.** In the ledger a tiny ripple slowly grows, in which neighbouring cells alternate their sign like the squares of a chessboard. According to preliminary trials it grows into a blow-up after roughly a thousand ticks. An orbit of two bodies needs about ten thousand ticks, so the main thing, **two bodies orbiting each other in their own field, we do not yet have.** We know the cause only roughly (the flow of matter and its energy do not match exactly on the shortest waves), and fixing it is the first task in line.
- **Bodies in the live loop are not proper bodies.** In a short fall they are loose wave packets that spread out over time. Cohesive bodies that hold together work so far only in a finished field.
- **The strength of gravity is an inserted number.** The model cannot say why gravity is as weak as it is. An attempt to derive it from the properties of the vacuum did not work; the strength remains an adjustable parameter.
- **In the finest correction the model differs from Einstein.** One number, which describes the clock rate in a strong field, comes out as −4/3 in the theory and, by derivation (not a sealed test), as −1 or −5/6 in our model, depending on the variant. Either a piece of the rule is missing, or this is a prediction by which the model differs from Einstein's theory. Today we cannot decide, and none of the tests so far is sensitive to it.
- **Some deviations are within the band but unexplained.** A lump of matter on an orbit turns 1.5 to 2% more than a point on the same path. Two bodies fall towards each other 6 to 8% faster than the force between standing bodies gives. One of the fifteen tests ended with the verdict "unreadable", because the measuring instrument failed its own check, and it had to be repeated with a better one.
- **Nobody outside has verified this yet.** The autumn results are not in the preprint and have not been peer-reviewed. The development repository is private.

<aside class="concept">
<span class="concept-tag">An honest note</span>
<h4>So is it Einstein's gravity?</h4>
<p>Not yet. The correct claim is narrower: in the situations we tested (a weak to moderately strong field, light, clocks, fall, orbit, waves), the automaton gives the same numbers as Einstein's theory, within the bands stated for each test. Whether the agreement holds in a strong field and in full dynamics is open to further research and experiments. In one number the model already differs from the theory today.</p>
</aside>

## Part IV — Where we are heading: quantum gravity

### The question physics cannot answer

Physics has two great theories. Quantum mechanics describes atoms and particles, and Einstein's theory, not yet reconciled with it, describes gravity. Both are confirmed with enormous precision, and they cannot agree on one simple question.

A quantum particle can be in a state called a superposition: its wave is in two places at once. But matter creates a gravitational field. And here lies the core of the discrepancy: **What field does a body create whose wave is "here and at the same time somewhere else"?** One unified field in the middle? Two half-strength fields? Or is the field itself in a superposition, so that it has both shapes at once?

Today's physics does not know this yet. Several laboratories around the world are already preparing tabletop experiments that should settle it: two tiny bodies, each in a superposition, are left to act on each other through gravity alone, and the aim is to see whether they become quantum entangled in the process. The quantity measured is the phase that builds up between them.

### What a machine on whole numbers can say about it

DQC takes an unusual approach to this question, because there is no chance in it. As I wrote in my original article, in support of Albert Einstein's famous remark “God does not play dice”. The wave is a real field made of whole numbers and it really is spread over both places. The actual position of the particle, "the dot", is always in just one of them. What looks like chance in the laboratory is, in our automaton, an exactly determined outcome; it only looks random to someone who does not know the exact state of all the cells.

This turns the question of quantum gravity from a philosophical one into one of construction: **what is written into the ledger, the wave or the dot?** This very ledger bends the geometry, so the answer decides what field a body in a superposition creates. Each possibility can be built, run and measured. And since the machine can be run backwards, for each one it can be shown exactly where the information was at any moment.

Both halves of this task already stand separately in the automaton:

- **The quantum side** is in the published preprint: a wave on whole numbers, interference at a double slit one particle at a time, and correlations of two particles above the limit that no ordinary classical theory can exceed (the value 2.79 in the Bell test).
- **The gravity side** is this page: a field with ten numbers which, in the situations tested, gives Einstein's numbers.

And there is a first small bridge between them. In a simplified one-dimensional model with point masses we sealed a rule under which two things hold at once. The second body does not learn of the first one's splitting before the field reaches it: the early change is exactly zero. And later exactly one mutual phase builds up between the bodies, which is the quantity the tabletop experiments aim at. This is a toy, not a result about the world: one dimension, point masses, and phases kept in auxiliary counters rather than in the full wave engine.

### The road

<figure>
<svg viewBox="0 0 680 430" role="img" aria-label="The road to quantum gravity: the gravity branch (stable loop, cohesive bodies, live orbit, radiation balance) and the quantum branch (statistics without chance, entanglement without a faster signal) join in a test of a body in two places as the source of a field.">
  <defs>
    <marker id="au4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="currentColor"/>
    </marker>
  </defs>
  <text x="30" y="24" class="dim">GRAVITY BRANCH</text>
  <text x="370" y="24" class="dim">QUANTUM BRANCH</text>

  <rect x="30" y="38" width="280" height="46" class="bxa"/>
  <text x="170" y="58" text-anchor="middle" class="big acc">Today: short fall of two bodies</text>
  <text x="170" y="75" text-anchor="middle" class="acc">and orbit in a finished field</text>
  <g color="currentColor"><line x1="170" y1="84" x2="170" y2="104" class="w" marker-end="url(#au4)"/></g>
  <rect x="30" y="106" width="280" height="46" class="bx"/>
  <text x="170" y="126" text-anchor="middle" class="big">1 · Stable loop</text>
  <text x="170" y="143" text-anchor="middle" class="dim">exact matter flow, no checkerboard</text>
  <g color="currentColor"><line x1="170" y1="152" x2="170" y2="172" class="w" marker-end="url(#au4)"/></g>
  <rect x="30" y="174" width="280" height="46" class="bx"/>
  <text x="170" y="194" text-anchor="middle" class="big">2 · Cohesive bodies, live field</text>
  <text x="170" y="211" text-anchor="middle" class="dim">instead of spreading wave packets</text>
  <g color="currentColor"><line x1="170" y1="220" x2="170" y2="240" class="w" marker-end="url(#au4)"/></g>
  <rect x="30" y="242" width="280" height="46" class="bx"/>
  <text x="170" y="262" text-anchor="middle" class="big">3 · Live orbit of two bodies</text>
  <text x="170" y="279" text-anchor="middle" class="dim">second finale; radiation to the unit</text>

  <rect x="370" y="38" width="280" height="46" class="bxa"/>
  <text x="510" y="58" text-anchor="middle" class="big acc">Today: wave, double slit, Bell 2.79</text>
  <text x="510" y="75" text-anchor="middle" class="acc">published preprint</text>
  <g color="currentColor"><line x1="510" y1="84" x2="510" y2="104" class="w" marker-end="url(#au4)"/></g>
  <rect x="370" y="106" width="280" height="46" class="bx"/>
  <text x="510" y="126" text-anchor="middle" class="big">A · Statistics without chance</text>
  <text x="510" y="143" text-anchor="middle" class="dim">wave in both places, the dot in one</text>
  <g color="currentColor"><line x1="510" y1="152" x2="510" y2="172" class="w" marker-end="url(#au4)"/></g>
  <rect x="370" y="174" width="280" height="46" class="bx"/>
  <text x="510" y="194" text-anchor="middle" class="big">B · Entanglement, no faster signal</text>
  <text x="510" y="211" text-anchor="middle" class="dim">in the same engine as gravity</text>

  <g color="var(--color-accent-2)">
    <line x1="170" y1="288" x2="300" y2="338" class="ws" marker-end="url(#au4)"/>
    <line x1="510" y1="220" x2="380" y2="338" class="ws" marker-end="url(#au4)"/>
  </g>
  <rect x="130" y="342" width="420" height="62" class="bxa"/>
  <text x="340" y="366" text-anchor="middle" class="big acc">A body in two places as field source</text>
  <text x="340" y="386" text-anchor="middle" class="acc">indicator: entanglement phase = mutual energy × time,</text>
  <text x="340" y="400" text-anchor="middle" class="acc">and nothing travels faster than the field</text>
</svg>
<figcaption>The two branches meet in one test. Its indicator is the same quantity that the planned tabletop experiments want to measure, so the automaton's result could be set beside a real measurement.</figcaption>
</figure>

The order of the steps is set by what does not work today. First the checkerboard ripple has to be fixed, so that the loop survives a long run. Then cohesive bodies must be brought into the live field and two of them left to orbit each other: that is the second finale, in which one can also check to the unit whether the energy lost by the orbit is exactly the energy carried away by the waves. In parallel the quantum side has to be moved into the same engine in which gravity runs. Only then does the last test make sense.

### What the model could show in addition

These are candidates, not results. They are things that an ordinary computation either cannot do exactly (it rounds and cannot be reversed), or has no mechanism for without chance. The value and the difficulty are our own estimate.

<div class="tablewrap">

| Candidate | Success indicator | Value | Difficulty |
|---|---|---|---|
| **Exact radiation balance** | the loss of orbital energy equals the energy of the waves in the ledger, to the unit, and the run can be reversed bit-exactly | medium | medium |
| **Own number in the fine correction** | either we find the missing piece of the rule, or the difference from Einstein remains as a prediction for neutron stars | high, if the difference remains | low to medium |
| **Measurement statistics without chance** | positions of the dot over many exact states follow the square of the wave | high | medium |
| **Entanglement without a faster signal** | correlations above the classical limit and at the same time zero signal transfer ahead of the field front | very high | high; known theorems say it cannot be done without a concession, so we must show where the concession is |
| **Quantum gravity** | two bodies in two places become entangled through the field and the phase equals mutual energy times time | very high | high; it stands on everything above |
| **Information in a deep well** | a body collapses into a very strong field, the run is reversed bit-exactly and it can be shown where the information was | high | high |
| **Strength of gravity from the state of the whole** | the locally measured strength depends on the state of the whole closed universe of the automaton in a predicted way | medium to high | medium |
| **Trace of graininess** | the exact way the speed of light on the grid differs by colour and direction, compared with astronomical limits | low to medium | low |

</div>

<div class="finale">
<h3>What follows from this</h3>
<p>In August the automaton had the quantum side and, of gravity, only clocks that tick more slowly near matter. In November it has a field with ten numbers per cell that radiates waves as in the textbook, bends light by Einstein's factor of two, lets different bodies fall alike and turns the ellipse of an orbit like the orbit of Mercury. <strong>All of this on whole numbers, without a single rounding and with the possibility of running every run backwards.</strong></p>
<p>At the same time it lacks the most important thing: two bodies that would keep orbiting each other in their own field. And one thing must be said openly. That the universe is a software program is my personal bet, not a proven result. What is on the table so far is a growing list of things that such an automaton can do, and an exact list of those it cannot do yet.</p>
<p>Quantum gravity is the goal on this road, not a result. The reason we are heading for it is simple: it is a question on which a machine without chance and with an exact ledger must give an unambiguous answer, and that answer will be possible to compare with measurement.</p>
</div>

<p class="colophon">Compiled from the DQC project journal (state as of 14 November 2026). The figures come from sealed runs with bit-exact reverse runs; places where a simplified model or an unverified estimate is involved are explicitly marked in the text. The autumn results are not yet part of the preprint and have not been externally peer-reviewed.</p>

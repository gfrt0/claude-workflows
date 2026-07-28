# Research doctrine: the economics "how to do research" corpus

## What this is

The tracked GitHub upstreams are configurations. This directory tracks a different kind of source: the essays economists write about **how research is actually done** — where ideas come from, when to read the literature, how to tell an economics question from a fact, how to know a project will finish, and how to keep the contribution in view while working.

The synthesis is organised by the decision a researcher actually faces, not by author. Every claim is attributed and every source in the table at the bottom was fetched and read; nothing here is from recall. Where authors disagree, the disagreement is recorded as a **fork**, not averaged — the resulting skill should expose it and let the user pick.

The two adoption candidates that draw on this corpus live in [`../candidates/`](../candidates/).

**Corpus status:** see the sources table for per-source read status — the † rows were read verbatim from PDF, the ‡ rows via fetched-page summaries and so carry weaker quotation guarantees. The corpus is now large enough to disagree with itself in three places, and those disagreements are the most useful thing in it.

---

## The three forks

Recorded up front because they are load-bearing for skill design, and because averaging them would produce advice no one actually gives.

| Fork | Side A | Side B |
|---|---|---|
| **When to read** | **Varian:** work on it for weeks *first*. *"If you look at what someone else did your thoughts will be shaped too much by their views."* | **Pischke:** read early but bounded; act on a concrete project within days. |
| **Seminars** | **Pischke:** go to at least one real seminar and one WIP seminar a week. | **Rubinstein:** *"Do not attend too many seminars in your own field. Otherwise you may simply end up adding a comment to the existing literature, which is mostly made up of comments on previous comments which were themselves only marginal comments."* |
| **Whose interest counts** | **Pischke:** *"a topic should be interesting to others in the profession and not just to you."* **Niehaus:** it must advance the conversation in your field. | **Dixit:** *"Don't give too much weight to the social importance of the issue; instead, do what captures your intellectual interest and creative imagination."* |

None of these is resolvable on the evidence, and each side has a coherent case. Varian and Rubinstein are theorists protecting originality; Pischke and Niehaus are protecting relevance and employability. Dixit backs his side autobiographically: his deliberately "relevant" work is *"mostly and justly forgotten"*, while the work that lasted — product diversity, entry deterrence, duality — *"was not motivated by any sense of relevance."*

**Design consequence:** a skill that always searches the literature first has silently picked Pischke on fork 1. A skill that scores "interest" only as *interest to the field* has silently picked against Dixit on fork 3. Both should be modes.

---

## Decision 1 — Where does the idea come from?

**Niehaus's three-way connection** is the frame everyone else fits inside. A good idea connects: (1) a research opportunity, (2) something demonstrable about reality, (3) the conversation in your field. Varian enters at (2), Pischke at (3), Dixit at (1).

**Look outside the journals** — the majority view.
- **Varian:** *"Journals really aren't a very good source of original ideas… most of the time you will only get someone else's ideas."* Loose ends are loose because the author could not figure out what to do with them. Instead: newspapers, magazines, conversations with people in business, your own life. *"When you read the newspaper, look for the articles about economics … and then look at the ones that aren't about economics, because lots of the time they end up being about economics too."* His *Model of Sales* came from watching TV prices in the *Ann Arbor News* and asking not why prices were sometimes low but **why they were ever high**.
- **Rubinstein:** *"If you want a good idea, look at the world around you or take courses in other disciplines."* Papers in his own dissertation were *"thought of while daydreaming in some law courses I took."*
- **Levine** supplies two mechanical generators: *"find statements by policy-makers, analysts and journalists that make you angry, and find data sets to address the issue"*, and *"read codebooks from a variety of data sets and see if certain questions spark ideas."*
- **Pischke** reads, but bounded — abstracts of the top journals, old journals, **bad** journals, other social sciences, the newspaper — and pairs it with "talk to each other" and "talk to non-economists about issues that interest you as an economist."

**Dixit on accident and readiness.** *"Many ideas, and techniques for theorizing, will come to you by accident; but don't wait for such accidents to happen; encourage them."* The mechanism is keeping everything live: *"you should keep all of your work in your semi-active memory all of the time — the work in progress as well as that not making progress."* Then a newspaper article, a chance remark, or an unrelated theoretical article restarts something stalled. He also recommends a **portfolio** of problems rather than one.

**Druckman's ASK** names the pathways: **A**ssessing (noticing puzzles in the world), **S**ocializing (conversations), **K**aput (learning from a failed experiment — *"the first thing one should do when an experiment fails is to ask why it failed"*). The third is the one no economics source mentions, and it is free.

**Dixit's warning against idea-hunting itself.** *"Every bright student who passes his/her general examinations sets out to revolutionize the subject. But revolutions are not best made by setting out to make them."* Following Kuhn: revolutions are consequences of resolving anomalies noticed **in the course of normal science**. *"And the best way to notice anomalies is to do normal research."* This is an argument against a standalone ideation ritual and in favour of ideas arriving as a by-product of working.

---

## Decision 2 — Is it an economics question?

**Varian's four questions** are the operative test, and they double as a model skeleton:

> *"All economics models look pretty much the same. There are some economic agents. They make choices in order to advance their objectives. The choices have to satisfy various constraints so there's something that adjusts to make all these choices consistent. This basic structure suggests a plan of attack: Who are the people making the choices? What are the constraints they face? How do they interact? What adjusts if the choices aren't mutually consistent?"*

A candidate that cannot answer all four is not yet an economics question — it is an empirical regularity in search of one. The fourth is discriminating: **what adjusts** is the price, the allocation, the entry margin, the equilibrium object. A correlation question has no answer to it.

**Pischke's three categories** partition what a contribution can be, and the target should be declared: *real theory* (contribute a mechanism for others), *applied theory* (illuminate the economics of a particular issue), *empirical work* (test a model or estimate a parameter).

**Athey's method triage** is the same question asked from the other end — *"when there's an economic problem, I come to it and ask about the best approach. Is it a randomized field experiment? Is it a structural model that's going to give me counterfactuals? Is it a theoretical model because we don't really understand what's happening here?"* Note the third condition: theory is the right tool **when the mechanism is not understood**, not when the paper needs decoration. She adds the discipline: *"most of the scholars in that area are not religious about methods… it's all about the best way to answer the question."*

**Sniderman's adjudication test** is the sharpest interest criterion in the corpus: the goal is *"explication, not demonstration"* — beat a **credible competitor**, not the null. A question is interesting to the extent that a named rival account would be undermined by the answer.

**Framing:** motivate from a stake in the world, not a gap in the literature; find the *analytical joint* where existing theory is **silent or conflicted**, not merely absent. Gap-hunting finds unoccupied space, which is frequently unoccupied for good reason.

---

## Decision 3 — Is it worth pursuing, and will it finish?

**Varian's two tests, in order.**
1. *"The first test is to try to phrase your idea in a way that a non-economist can understand. If you can't do this it's probably not a very good idea."*
2. **Interesting before correct.** *"Before you start trying to decide whether your idea is correct, you should stop to ask whether it is interesting. If it isn't interesting, no one will care whether it is correct or not."* Then: *"What would follow from this idea if it is correct? Would it have lots of implications or would it just be a dead end?"*

The standard: *"One of the primary purposes of economic theory is to generate insight. The greatest complement is 'Ah! So that explains it!' … forget about the 'nice solid work' and try to become a Wizard of Ahs."*

**Interesting to whom — fork 3, in full.** **Pischke:** *"Remember a topic should be interesting to others in the profession and not just to you."* **Dixit, dissenting:** *"mere relevance of an issue will not guarantee good research unless you have a genuine drive to work on it. If not, leave it to someone else. Good work on an apparently unimportant problem will have more long-run value than mediocre work on one of greater intrinsic importance. And one's judgment of importance can always be wrong; concepts of relevance can change over time."* His diagnostic for genuine drive is **fun** — *"Perhaps the surest sign is that the work is fun"* — illustrated with Feynman's wobbling plate ("There's no importance whatsoever. I'm just doing it for the fun of it") which became the Nobel work.

**Pischke's triage checklist** is the feasibility gate, verbatim and runnable:
- What is the best case scenario for a project?
- What is the worst case? *Would it still result in a publishable paper?*
- What are the costs? Finding data or data entry, programming work, proving a theorem?
- **How much insight can you get on a project from two weeks of work?** Simple analysis of the easiest available data, write down the simplest possible model.

The two-week question is the operative one: it converts "is this feasible" into "what is the cheapest thing that would tell me whether to continue." Timebox: *"a typical project in economics should yield a draft within six months."* And the tradeoff that sets the bar: *"the more novel is what you are doing, the lower the standards for execution you will get away with."*

**Levine on scope — the magnum opus fallacy.** *"Choosing a paper topic requires balancing the importance and feasibility of the topic."* Then: **"Write a paper, not a dissertation."** *"Negotiate the smallest useful chunk of the Big Project with your dissertation advisers, and do that single piece of research."* He also legitimises unglamorous work: *"Don't be afraid of normal science: repeating in a longitudinal data set what others have done only in the cross section."*

**Dixit on comparative advantage.** *"Discover your best 'distance.'"* Some are sprinters (he names Varian and Nalebuff) — quick, neat, frequent, many areas; most are middle-distance; a few (Lucas, Mirrlees) are marathoners running few races that are epics. *"Each kind of work has its own value… Find out where your comparative advantage lies."* A feasibility gate that ignores the researcher's natural distance will mis-scope.

**Two failure directions, both named.** Pischke: *"You might be either over-optimistic about your ideas (after all, they were yours!) or too pessimistic (if it was a good idea, wouldn't somebody have done it already?)."* A gate that only ever kills is as broken as one that only ever approves.

**Opportunity cost is explicit.** Varian: *"working on this particular idea has an opportunity cost."* Niehaus: **fail fast** — abandon unworkable papers rather than prolonging them. Athey: where you are not deep enough, bring in a collaborator rather than degrade the paper.

**FINER** (via [`../imbad0202/`](../imbad0202/)) is the same content in scoreable form, with one sharp operational test: **the question must imply a methodology; if no method comes to mind, it is too vague.**

---

## Decision 4 — When do you check the literature?

**Varian: not yet.** *"My advice is to wait a bit before you look at the literature… you will do much better if you work on your idea for a few weeks before doing a systematic literature search."* Three reasons: you need the practice of building a model; *"if you look at what someone else did your thoughts will be shaped too much by their views — you are much more likely to be original if you plunge right in"*; and ideas need time to incubate.

**And what to do when you finally look** — Varian §1.7 is a decision tree, and it is exactly the prior-art triage an idea-validation workflow needs:

| Finding | What it means | What to do |
|---|---|---|
| Your model is there, better done | The common case | *"read the article(s) carefully and ask yourself 'Why didn't I do that?'"* — you want to see what you missed |
| Your version is clearer or more general | You kept it simple and it paid | Go to your advisor. *"You would never have found this if you did the literature search right away."* |
| Nothing is there | Two possibilities, and the second is likely | Either it is genuinely new, **or you are wrong**. *"If you've really made your analysis as simple as possible, it is a) less likely to contain an error, and b) any errors that remain will be easier to find."* |

That third row is the one no LLM novelty-checker in [`../ai-research-tooling/`](../ai-research-tooling/) implements: **"no prior work found" is evidence about your search or your correctness at least as much as about your novelty.**

**Rubinstein adds the fourth case: someone *claims* precedent.** A prominent economist says he thought of it long ago and mentioned it in a footnote. Rubinstein's advice is symmetric and neither deferential nor dismissive: *"Naturally, you have to check whether, by some chance, the guy is actually right and your ideas have already appeared in a paper he published many years ago. I'm sure you Googled all the relevant keywords several times and read dozens of related papers but it might be that you missed the one paper that you really had to read."* But also: *"it is likely that this economist had so many ideas during his career that he is now a bit confused."*

**A claimed precedent is a hypothesis about a specific paper, and it is checked against that paper, not accepted on authority.** This is a distinct branch from "search found nothing" and belongs in the validation workflow.

**Pischke** does not defer the search but bounds it: *"reading too much"* is on his list of more-immediately-satisfying activities that displace research. *"DON'T!"*

---

## Decision 5 — How do you build the model?

### What a model is for, before how to build one

**Dixit states the target.** *"I build mathematical models to address specific issues and contexts of economic interest, rather than abstract systems of general and overarching significance. And I try to get specific results from the models (What cause has what effect?) rather than prove theorems (Does equilibrium exist, and is it unique?)."*

That sentence is the whole of the modelling stance this corpus supports: **cause-and-effect results over existence theorems, specific context over general architecture.**

**Athey licenses the informal version.** *"I like to organize my thinking about an applied problem using a conceptual framework, whether that's formalized as an explicit theory model or whether the problem is simple enough that it can be conceptualized verbally."* The payoff is stated concretely: *"having a clear and crisp conceptual framework of the data-generating process will greatly improve the quality of the work; the empirical methods that will be appropriate, the limitations of those methods, and the generalizability of the empirical results."* The model earns its keep by determining method, limitation, and generalizability — not by existing.

**Holmström, via Athey — theory as a laboratory.** *"You want to have a beautiful theoretical model that can be used like a laboratory. And then you change one assumption, and then you change another assumption, and each time you change one assumption, you've isolated an effect and created some insight."* One assumption at a time is both a comparative-statics discipline and an anti-drift mechanism: it makes each step's purpose nameable.

**Rubinstein on the limits.** *Dilemmas of an Economic Theorist* (Presidential Address to the Econometric Society, 2004) poses four questions that a modelling workflow should be able to answer when they come up, rather than being surprised by them:
- *The dilemma of absurd conclusions*: *"Should we abandon a model if it produces absurd conclusions or should we regard it as a very limited set of assumptions that will inevitably fail in some contexts?"* He demonstrates with Adam in the Garden of Eden — a set of individually reasonable assumptions yielding a calibration absurdity — and asks: *"If a basic model of decision making yields conclusions that are absurd, what is the validity of reasonable conclusions from models that use the decision making model as a building block?"*
- *The dilemma of responding to evidence*: should models be judged by experimental results?
- *The dilemma of modelless regularities*: *"are complicated theoretical models really necessary to find interesting regularities?"*
- *The dilemma of relevance*: *"Do we have the right to offer advice or to make statements that are intended to influence the real world?"*

His own summary of the tension: *"my greatest dilemma is between my attraction to economic theory, on the one hand, and my doubts about its relevance, on the other."*

### The procedure

Varian §1.4–1.6, and this is the procedural core of [`../candidates/model-build.md`](../candidates/model-build.md).

1. **Answer the four questions** (Decision 2) to identify the pieces.
2. **Do not prove a theorem next.** *"Most students think that the next stage is to prove a theorem or run a regression. No! The next stage is to work an example. Take the simplest example — one period, 2 goods, 2 people, linear utility — whatever it takes to get to something simple enough to see what is going on."*
3. **Work a second example, then a third.** *"See what is common to your examples."* Only when the examples have given an inkling do you write down a model.
4. **KISS, then go further.** *"Write down the simplest possible model you can think of, and see if it still exhibits some interesting behavior. If it does, then make it even simpler."* Varian's own account: told a colleague's model was *"much more complex"*, he replied *"My model was complex when I started, too, but I just kept working on it till it got simple!"*
5. **Subtraction, not addition.** *"Like sculpture most of the work in building a model doesn't consist of adding things, it consists of subtracting them."* And: *"A model is supposed to reveal the essence of what is going on: your model should be reduced to just those pieces that are required to make it work."*
6. **Then generalise** — a model made as simple as possible is *easier* to generalise, because you now know which pieces are load-bearing. Map it into the canonical model it is a special case of and inherit that model's results.
7. **Expect false starts.** *"This takes a surprisingly long time — there are usually lots of false starts, frustrating diversions, and general fumbling around. But keep at it! If it were easy to do, it would have already been done."*

**Littlewood's four phases, via Dixit** — the same arc from the mathematician's side, and the phase names are useful because they license the unproductive-looking middle:

> *"Preparation, incubation, illumination, and verification. 'In preparation, [t]he essential problem has to be stripped of accidentals and brought clearly into view; all relevant knowledge surveyed; possible analogues pondered. It should be kept constantly before the mind during intervals of other work. Incubation is the work of the subconscious… Illumination, which can happen in a fraction of a second, … almost always occurs when the mind is in a state of relaxation.'"*

*"Stripped of accidentals and brought clearly into view"* is the same instruction as Varian's subtraction and Cochrane's distillation, arrived at independently. Dixit's own gloss: *"when doing frontier research of real intellectual importance and challenge, do not be afraid to spend a lot of time thinking vaguely, or even 'day-dreaming' around the subject. This time is not wasted."*

**Cochrane's constraint on the model that reaches the paper** makes "take it to the data" concrete:

> *"Do not write a 'general' model and then 'for the empirical work, we now specialize the general shock process to an AR(1), we use only 2 firms rather than a continuum, we assume agents have quadratic utility,' etc. **Work out only the specialized model that you actually take to data.**"*

Plus the subordination rule — *"the theory must be the minimum required for the reader to understand the empirical results"* — and the general principle: *"Simple is better. Most students think they have to dress up a paper to look impressive. The exact opposite is true: The less math used, the better."*

**Rubinstein on length and on conclusions.** *"If you have a really good idea, my advice is to limit yourself to 15 double-spaced pages… focus on new ideas, shorten proofs to the bare minimum (yes, that is possible!), avoid stupid extensions, and write elegantly!"* And on the conclusion: *"My ideal conclusion is … not to have one. Our models are like fables and stand on their own."* He is explicit that the demanded concluding section is *"typically a collection of senseless statements, spurious policy recommendations, and half-baked ideas."*

---

## Decision 6 — How do you keep the big picture in view?

The named failure mode this corpus was searched for, and it is unusually direct about it.

**Pischke states the rule and the cadence:**

> *"Remember the forest for the trees. Work on the big picture first and don't get bogged down in details early on. Once you get to the details, **set aside some time to think about the big picture once a week.**"*

A *scheduled re-anchor*, not an exhortation — the only mechanism in the corpus that assumes you will lose the thread and plans for it. Corollary: *"Be prepared to throw stuff away if it doesn't work or detracts from the big picture."* And the reframe permission: *"Questions can change: sometimes your research may suggest it is more interesting to answer a question different from the one you started on."*

**Cochrane supplies the artifact the re-anchor checks against:**

> *"Figure out the **one** central and novel contribution of your paper. Write this down in one paragraph. As with all your writing, this must be concrete. Don't write 'I analyzed data on executive compensation and found many interesting results.' Explain what the central results **are**."*

With the warning that makes it work: *"Distilling your one central contribution will take some thought. It will cause some pain, because you will start to realize how much you're going to have to throw out."* **The pain is the mechanism.** A one-paragraph statement that cost nothing to write has not been distilled.

Two corollaries that generalise past writing:
- *"A good paper is not a travelogue of your search process. We don't care how you came to figure out the right answer. We don't care about the hundreds of things you tried that did not work."*
- The ordering rule: *"There should be nothing before the main result that a reader does not need to know in order to understand the main result."* Applied to a working session rather than a paper, this tests whether the current sub-task is load-bearing.

**Varian names the specific distortion** long immersion produces: *"When you've worked on a topic for several months — or even several weeks — you tend to lose a lot of perspective … literally."* Two forms: thinking something is obvious when it is not, and thinking something is complicated when it is really obvious — *"you've wandered into a forest via a meandering path. Maybe there's a nice clear trail just a few feet away that you've totally missed."* The remedy is external: explain it to someone not in it — *"you have to go back to trying to figure out what you really are talking about: what **is** the fundamental idea of your model?"* — then give a seminar, because *"a talk forces you to get to the point."*

**Dixit's version of the same remedy** is about the lag between doing the work and anyone caring: *"I have learnt the importance of trying to shorten the lag by conveying my ideas simply and clearly."*

**Design implication.** The re-anchor needs three pieces, all present: a **stored one-paragraph contribution** (Cochrane), a **scheduled interval** to re-read it against current work (Pischke), and a **subtraction verdict** — this branch serves the paragraph, or it is cut (Cochrane's "throw out", Varian's sculpture, Littlewood's "stripped of accidentals", Pischke's "throw stuff away"). None of these is "try harder to remember the goal."

---

## Cross-cutting: what the corpus assumes that an LLM does not

- **Failure is the base rate.** *"Most ideas fail"* (Pischke); *"lots of false starts, frustrating diversions, and general fumbling around"* (Varian); *"There are no sure-fire rules for doing good research, and no routes that clearly lead to failure"* (Dixit). A workflow treating a rejected idea as an error state is mis-shaped.
- **Simplification is the expensive step and it comes *after* the first working version.** Every model-building instruction in the corpus is a subtraction instruction. The natural failure of a generative model is the opposite — elaborating a model that already works.
- **The unproductive-looking middle is load-bearing.** Incubation, day-dreaming, "thinking vaguely" (Dixit/Littlewood). An agent optimising for visible progress every turn will skip exactly this.
- **Attention is the binding constraint on the reader.** *"Herb Simon once said that the fundamental scarcity in the modern world was scarcity of attention"* (Varian); *"Readers skim"* (Cochrane).
- **Advice is contested and personal.** Dixit, unprompted: *"Ask any six economists and you will get six dozen recipes for success. Each of the six will flatly contradict one or more of the others. And all of them may be right — for some readers and at some times."* The forks above are not a defect in the corpus; they are the corpus telling you it is a menu.

---

## Sources

All fetched 2026-07-27. † = read in full from PDF; ‡ = read as a fetched web page.

| Author | Title | Year | URL |
|---|---|---|---|
| Hal R. Varian | How to Build an Economic Model in Your Spare Time | 1997 (repr. *The American Economist* 2016) | † https://people.ischool.berkeley.edu/~hal/Papers/how.pdf |
| John H. Cochrane | Writing Tips for Ph.D. Students | 2005 | † https://economics.rice.edu/sites/g/files/bxs4046/files/inline-files/Cochrane%202005%20Writing%20Tips.pdf |
| Steve Pischke | How to get started on research in economics? | 2012 | † http://econ.lse.ac.uk/staff/spischke/phds/get_started.pdf |
| Ariel Rubinstein | 10 Q&A: Experienced Advice for "Lost" Graduate Students in Economics | *J. Econ. Education* 44(3), 2013 | † http://arielrubinstein.tau.ac.il/papers/10QA.pdf |
| Ariel Rubinstein | Dilemmas of an Economic Theorist | *Econometrica* 74(4), 2006 | † https://arielrubinstein.tau.ac.il/papers/74.pdf |
| Avinash Dixit | My System of Work (Not!) | *The American Economist* 38(1), 1994 | † http://pricetheory.uchicago.edu/levitt/Papers/Dixit1994.pdf |
| Susan Athey (int. S. Bowmaker) | Interview, *The Art and Practice of Economics Research: Lessons from Leading Minds* | Edward Elgar, 2012 (int. 2010) | † https://static1.squarespace.com/static/56ec62678a65e20b89da5f33/t/5f481c378f691221f1a3fda8/1598561335875/athey.pdf |
| David Levine | Cheap Advice (dissertation section) | n.d. | ‡ http://faculty.haas.berkeley.edu/LEVINE/cheap_advice.html |
| Paul Niehaus (int. D. Furtado) | Paul Niehaus on Doing Research — *Delia's Guide To Doing Economics* | 2019 | ‡ https://deliasguidetoeconomics.blogspot.com/2019/11/paul-niehaus-on-doing-research.html |
| Masayuki Kudamatsu | Tips4Economists (index into this literature) | n.d. | ‡ https://sites.google.com/site/mkudamatsu/tips4economists |

### Second-hand attributions — verification status

Quoted via [`../scdenney/`](../scdenney/)'s codification rather than read directly. Verified means the source, venue and the substance of the attributed claim were confirmed against an independent record; it does **not** mean the quoted wording was checked against the page.

| Attribution | Status |
|---|---|
| Lundberg, Johnson & Stewart (2021), estimand ladder | **Verified** — *"What Is Your Estimand?"*, *American Sociological Review* 86(3):532–565. The three-step framework matches. Note: sociology, not economics. |
| Sniderman (2018), "explication, not demonstration"; the three modesties | **Verified** — *"Some Advances in the Design of Survey Experiments"*, *Annu. Rev. Polit. Sci.* 21:259–275. Explication is a named approach; modesty of treatment/scale/measurement confirmed. |
| Druckman (2022), ASK framework | **Verified** — *Experimental Thinking*, CUP 2022; "assessing, socializing and kaput" appears in the book's own index (pp. 125–126, 158–159). |
| Mutz (2011), SATE/PATE, sample modesty | **Unverified** — not checked this pass. |
| Lakens (2025), SESOI, severity, exploratory–confirmatory | **Unverified** — not checked this pass. |

### Not yet read — the standing backlog

| Author | Title | URL / note |
|---|---|---|
| Amy Finkelstein | Choosing a research topic (MIT IAP talk) | http://econ.lse.ac.uk/staff/spischke/phds/Amy%20Finkelstein%20IAP%20talk%2007.ppt — `.ppt`, not fetchable as text |
| Gentzkow & Shapiro | Code and Data for the Social Sciences | http://web.stanford.edu/~gentzkow/research/CodeAndData.pdf — workflow/reproducibility, not idea generation; low priority for both gaps |
| S. Bowmaker (ed.) | *The Art and Practice of Economics Research* — the other interviews | Only the Athey interview was read. The volume is a whole corpus of this kind; the single richest unmined source found this pass. |
| Daniel Hamermesh | *The Young Economist's Guide to Professional Etiquette* (JEP 1992); *Facts and Myths about Refereeing* (JEP 1994) | Located; both are professional-conduct rather than idea-generation. Low priority. |

**Searched, nothing found:** Imran Rasul (no research-methods notes or slides located); Jeffrey Ely (Cheap Talk blog exists; no "how to do research" piece surfaced). **Not searched:** Heckman. **Located but not pursued:** Glennerster — her methods writing is on external validity (the Bates–Glennerster "Generalisability Puzzle") and policy communication, adjacent to but not on either gap.

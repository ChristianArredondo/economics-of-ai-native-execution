# Glossary

Key terms used across *The Economics of AI-Native Execution*. Indented quotations are verbatim
from the essay named after them, and each entry links to its source section. Text outside the
quotations is a short editorial note. Where several essays use a term, the entry cites the one
that defines it and lists the others.

**Contents:** [Outcomes and learning](#outcomes-and-learning) · [Software production](#software-production) · [Quality and assurance](#quality-and-assurance) · [Human contribution](#human-contribution) · [The AI-native organization](#the-ai-native-organization)

---

## Outcomes and learning

### Outcome-Driven Development (ODD)

> A software development philosophy in which measurable business or product outcomes are the primary unit of planning, execution, validation, and accountability.

— [Essay I, §5](essays/01-outcome-driven-development.md#5-introducing-outcome-driven-development)

**ODD is not test-driven development.** The two answer different questions, and ODD expects
teams to keep using TDD, DDD and BDD for technical correctness:

| Methodology | Fundamental question |
|---|---|
| Test-Driven Development | Does the implementation satisfy its expected behavior? |
| Outcome-Driven Development | Does the system produce the intended real-world impact? |

> TDD helps establish whether software works as intended.

> ODD helps establish whether what was intended was worth doing.

— [Essay I, §6](essays/01-outcome-driven-development.md#6-beyond-tdd-ddd-and-bdd)

### Impact-sized roadmapping

> Every meaningful roadmap initiative should have an articulated theory of value, an estimate of its potential impact, an assessment of confidence in that estimate, and an understanding of its expected lifecycle cost.

— [Essay I, “Impact-sized roadmapping”](essays/01-outcome-driven-development.md#impact-sized-roadmapping)

### The three clocks: FTTCC, FTTS and FTTVO

Three elapsed times that separate producing software, delivering it, and learning whether it
worked. Essay VI gives the formal definition:

> - `t_0` represent the time at which the initiative is prioritized for execution.
> - `t_c` represent the time at which implementation is complete.
> - `t_s` represent the time at which the intervention reaches its intended initial audience.
> - `t_v` represent the time at which sufficient evidence exists to evaluate its outcome.

$$
FTTCC = t_c - t_0
$$

$$
FTTS = t_s - t_0
$$

$$
FTTVO = t_v - t_0
$$

> The clocks share a common starting point.

— [Essay VI, §4](essays/06-measuring-engineering-in-the-ai-era.md#4-the-three-clocks-of-engineering)

| Clock | Definition | Measures |
|---|---|---|
| **FTTCC** — Feature Time to Code Complete | The elapsed time between prioritizing an initiative and completing its implementation. | Implementation latency |
| **FTTS** — Feature Time to Ship | The elapsed time between prioritizing an initiative and making it available to its intended initial audience. | Delivery latency |
| **FTTVO** — Feature Time to Validated Outcome | The elapsed time between prioritizing an initiative and obtaining sufficient evidence to evaluate its intended outcome. | Learning and validation latency |

— definitions and latencies from [Essay I, “The three clocks of software engineering”](essays/01-outcome-driven-development.md#the-three-clocks-of-software-engineering)

**Clock boundaries.** All three clocks start at `t_0`, when the initiative is prioritized for
execution, not when work begins. They stop at code complete, at release to the intended initial
audience, and at the point where the evidence is sufficient to evaluate the outcome. Essay III
names the intervals between the stops:

> - `Post-implementation latency` represents the elapsed time between implementation completion and delivery to the intended initial audience.
> - `Post-delivery learning latency` represents the elapsed time between delivery and the availability of sufficient evidence to evaluate the intended outcome.

> These are simplified definitions for an intervention following a sequential lifecycle. Progressive delivery, overlapping experiments, and continuous changes may require more granular event models.

— [Essay III, §11](essays/03-the-code-supply-chain.md#11-measuring-the-code-supply-chain)

Some published figures label FTTVO as FTVO, the abbreviation used before this edition.

### Validated outcome

> It does not mean that the original target has necessarily been achieved.

> It means that sufficient evidence exists to support an informed decision about the intervention.

| Decision | Interpretation |
|---|---|
| Scale | Evidence supports additional investment |
| Iterate | Evidence supports a modified intervention |
| Terminate | Evidence does not justify continued investment |
| Continue observing | Available evidence remains insufficient |

> The final category does not constitute a completed validation event.

— [Essay VI, §5](essays/06-measuring-engineering-in-the-ai-era.md#5-what-does-it-mean-to-validate-an-outcome)

### Outcome-oriented metrics hierarchy

Four levels of measurement, each serving a different purpose: Level I, economic outcomes;
Level II, product and operational outcomes; Level III, production-system performance (including
the three clocks); Level IV, assurance and sustainability.

> This requires a hierarchy rather than a single universal productivity metric.

— [Essay VI, §9](essays/06-measuring-engineering-in-the-ai-era.md#9-an-outcome-oriented-hierarchy-of-engineering-metrics)

---

## Software production

### The two marginal costs of software

> - The cost of producing new software.
> - The cost of reproducing existing software.

The second was already low. The series examines what happens as AI lowers the first.

— [Essay II, §1](essays/02-the-falling-marginal-cost-of-software.md#1-the-two-marginal-costs-of-software)

### Jevons paradox and price elasticity of demand

> Greater efficiency did not necessarily produce less consumption.

> It expanded the frontier of what was economically possible.

— [Essay II](essays/02-the-falling-marginal-cost-of-software.md) (introduction)

> The economic concept underlying this relationship is the price elasticity of demand: the degree to which the quantity demanded responds to changes in price.

— [Essay II, §4](essays/02-the-falling-marginal-cost-of-software.md#4-jevons-paradox-and-the-demand-for-software)

### Code supply chain

> An economic opportunity must be identified.
>
> The opportunity must be translated into a sufficiently precise specification.
>
> An implementation must be produced.
>
> Its correctness and safety must be established.
>
> It must be integrated into an existing system.
>
> It must reach its intended users.
>
> Its consequences must be observed.
>
> The resulting evidence must inform subsequent decisions.
>
> Together, these activities form what I call the code supply chain.

— [Essay III, §2](essays/03-the-code-supply-chain.md#2-the-emergence-of-the-code-supply-chain)

### Offense and defense

> Offense encompasses the mechanisms that accelerate the production and delivery of software.

> Defense encompasses the mechanisms that establish its correctness, safety, reliability, and suitability for deployment.

— [Essay III, §6](essays/03-the-code-supply-chain.md#6-offense-and-defense). Also [Essay I, “The offense-defense imbalance”](essays/01-outcome-driven-development.md#the-offense-defense-imbalance) and [Essay IV, §2](essays/04-the-economics-of-engineering-quality.md#2-offense-and-defense).

### Work order

> A work order establishes the execution contract for a particular intervention within the code supply chain.

— [Essay III, §5](essays/03-the-code-supply-chain.md#5-the-work-order-as-a-unit-of-production)

> An outcome-oriented work order describes a bounded commitment to pursue economic value.

— [Essay V, §7](essays/05-the-rise-of-the-mini-founder.md#7-the-work-order-as-an-economic-contract)

### Evidence-bearing pull request

> Its primary function is to communicate not only what has changed, but why the change should be considered sufficiently correct and safe to proceed.

— [Essay III, §8](essays/03-the-code-supply-chain.md#8-the-evidence-bearing-pull-request)

### Risk-adjusted autonomy

> The amount of autonomy granted to an agent or production workflow should depend on the potential consequences of failure, the strength of available evidence, and the reversibility of the change.

— [Essay III, §9](essays/03-the-code-supply-chain.md#9-risk-adjusted-autonomy)

---

## Quality and assurance

### Assurance gap

$$
G = \max(0,P-A)
$$

> - `G` represents the assurance gap.
> - `P` represents production capacity, expressed in comparable units of work per period.
> - `A` represents assurance capacity at the required standard, expressed in the same units of work per period.

> The gap represents production capacity that cannot currently receive the required assurance.

> It does not necessarily represent defective software.

— [Essay IV, §2](essays/04-the-economics-of-engineering-quality.md#2-offense-and-defense)

### Break-even volume for reusable assurance

$$
n^* = \frac{F}{c_m-c_a}
$$

> - `n*` represents the break-even volume at which cumulative manual and automated verification costs are equal.
> - `F` represents the initial investment in automation.
> - `c_m − c_a` represents the marginal economic savings associated with each automated verification, assuming equivalent assurance.

The model assumes equivalent required assurance and a manual cost per change above the
automated cost.

— [Essay IV, §5](essays/04-the-economics-of-engineering-quality.md#5-assurance-leverage)

### Assurance leverage

> Assurance leverage is the ability to increase the volume of software production receiving the required level of assurance without a proportional increase in the resources devoted to verification.

— [Essay IV, §5](essays/04-the-economics-of-engineering-quality.md#5-assurance-leverage)

### Failure impact and reversibility

$$
I = E \times S \times D + R
$$

> - `I` represents the total estimated economic impact of an operational failure.
> - `E` represents the number of affected entities.
> - `S` represents the economic loss per affected entity per unit of time.
> - `D` represents the duration of exposure.
> - `R` represents additional recovery and remediation costs.

> Progressive rollout can reduce exposure.
>
> Rapid detection can reduce duration.
>
> Automated rollback can reduce recovery costs.

— [Essay IV, §10](essays/04-the-economics-of-engineering-quality.md#10-the-economics-of-reversibility)

---

## Human contribution

### Mini-founder

> A mini-founder is an individual operating within an organization who possesses end-to-end responsibility for pursuing a defined economic outcome, together with sufficient authority and access to resources to determine how that outcome should be pursued.

— [Essay V, §5](essays/05-the-rise-of-the-mini-founder.md#5-introducing-the-mini-founder)

### Frontier of individual ownership

> It represents the maximum scope of economic responsibility an individual can sustainably assume under a given combination of capabilities, resources, and organizational constraints.

— [Essay V, §8](essays/05-the-rise-of-the-mini-founder.md#8-the-frontier-of-individual-ownership)

### Amplification factor

$$
V_i^{\mathrm{AI}}=A_iV_i^{0}
$$

> - `A_i` represents the individual’s effective amplification factor, accounting for changes in outcomes and associated costs.

— [Essay VII, §3](essays/07-the-power-law-of-human-talent.md#3-the-economics-of-amplification)

### Commitment premium

> This introduces what I will call a commitment premium: the economic terms necessary to compensate an individual for committing their capabilities to an organization under conditions of uncertainty.

— [Essay VIII, §6](essays/08-why-engineers-will-negotiate-like-professional-athletes.md#6-the-economics-of-guaranteed-compensation)

---

## The AI-native organization

### AI-assisted and AI-native

> An AI-assisted organization uses artificial intelligence to improve the execution of work within an operating model whose underlying assumptions remain substantially intact.

> An AI-native organization deliberately reconsiders those assumptions, redesigning the allocation of work, decision authority, assurance, information, and feedback around the productive capabilities available to humans and AI systems together.

> The relevant characteristic is not the proportion of work performed by AI.

— [Essay IX, §1](essays/09-from-ai-assisted-to-ai-native.md#1-the-distinction-between-assistance-and-transformation)

### AI-native enterprise

> The AI-native enterprise is therefore not defined by a particular headcount, organizational chart, percentage of automated work, or ratio of agents to employees.

> It is defined by its ability to configure its productive resources according to the economics of the work.

— [Essay X, §2](essays/10-the-ai-native-enterprise.md#2-the-changing-boundaries-of-the-firm)

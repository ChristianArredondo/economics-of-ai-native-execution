# Measuring Engineering in the AI Era

*From Engineering Activity to Economic Contribution*

![A mechanical recorder traces a rising line on a rotating paper drum.](../brand/covers/plate-06.webp)

**The Economics of AI-Native Execution — Part II: The Economics of Human Contribution (Essay VI)**

---

Imagine two software engineers operating within the same organization.

Over the course of a month, the first engineer produces forty pull requests, implements several new features, and generates thousands of lines of code with the assistance of autonomous coding agents.

The second engineer produces three pull requests.

The first of these removes an unnecessary configuration requirement that had prevented a meaningful proportion of new customers from activating.

The second introduces instrumentation that reveals why a particular customer segment is disproportionately likely to churn.

The third eliminates a recurring operational problem that had consumed hundreds of hours of engineering capacity.

By conventional measures of engineering activity, the first engineer appears substantially more productive.

By measures of economic contribution, the second may have created considerably more value.

The distinction is not new.

Software organizations have long struggled to establish a meaningful relationship between engineering activity and business performance.

However, artificial intelligence introduces a structural change to this problem.

Historically, engineering activity was expensive. The production of software required substantial human time, specialized knowledge, and organizational coordination.

Although activity was never equivalent to value, it represented the consumption of a scarce productive resource.

As artificial intelligence reduces the marginal cost of implementation, the volume of engineering activity can increase substantially without a corresponding increase in economic contribution.

An individual may generate more code, complete more tickets, and produce more functionality than was previously possible while creating little additional customer value.

Another individual may use the same capabilities to identify and resolve a constraint of enormous economic significance.

The observable activity of the two individuals may be similar.

Their economic contributions may be radically different.

**When execution becomes abundant, measuring execution becomes an increasingly inadequate way of measuring contribution.**

---

## 1. The historical difficulty of measuring engineering

Software engineering has always presented an unusual measurement problem.

In many industrial production environments, the output of a productive activity can be expressed in relatively standardized units.

A factory produces components. A transportation network moves goods. A power plant generates electricity.

Although quality, complexity, and economic value remain relevant, the underlying units of production are often sufficiently comparable to support meaningful measurement.

Software engineering is different.

One line of code may eliminate a security vulnerability with enormous economic consequences.

A thousand lines of code may implement functionality that no customer uses.

Removing software may create more value than producing it.

A conversation with a customer may invalidate an initiative that would otherwise consume months of engineering effort.

The productive output of engineering cannot therefore be reliably inferred from the physical or digital volume of its artifacts.

This problem has been recognized for decades.

Frederick Brooks examined the difficulties of treating software engineering labor as a fungible production input in The Mythical Man-Month.

Subsequent approaches to software measurement have attempted to move beyond simple activity metrics through measures of functionality, delivery performance, developer experience, reliability, and organizational outcomes.

The DORA research program established a particularly influential approach to measuring software delivery performance.

The SPACE framework subsequently emphasized that developer productivity is multidimensional and cannot be adequately represented by a single activity metric.

These developments reflect a common recognition: engineering productivity is not equivalent to engineering activity.

Artificial intelligence makes this distinction more consequential.

A measure that was previously an imperfect proxy for productive effort may become substantially less informative when the cost of generating the measured artifact approaches zero.

---

## 2. The decoupling of activity and economic value

Consider a simplified representation of software production.

An organization converts engineering resources into software artifacts, which are subsequently delivered to customers and may produce economic outcomes.

The sequence can be represented as:

$$
\text{Resources}
\rightarrow
\text{Activity}
\rightarrow
\text{Output}
\rightarrow
\text{Outcome}
\rightarrow
\text{Economic Value}
$$

Each transition introduces uncertainty.

Engineering activity may not produce useful software.

Useful software may not reach its intended audience.

Delivered functionality may not change customer behavior.

Changes in customer behavior may not translate into economic value.

Consequently, increasing activity does not necessarily increase the value created at the end of the system.

AI primarily changes the economics of the earlier transitions.

It enables individuals to produce substantially more artifacts from a given allocation of human time.

But unless the organization improves its ability to select valuable opportunities, deliver appropriate interventions, and evaluate their consequences, the relationship between activity and value may weaken.

Consider three hypothetical engineering organizations.

| Metric | Organization A | Organization B | Organization C |
|---|---:|---:|---:|
| Monthly software changes | 100 | 500 | 300 |
| Initiatives evaluated | 10 | 20 | 30 |
| Initiatives with positive validated impact | 5 | 5 | 15 |
| Illustrative economic benefit | $100,000 | $100,000 | $400,000 |

Organization B produces five times as many software changes as Organization A without increasing its economic contribution.

Organization C produces fewer changes than Organization B but creates substantially more value.

The figures are illustrative. They do not imply that software changes or economic benefits are naturally comparable across organizations.

Their purpose is to establish a distinction between production volume and productive effectiveness.

An organization may become substantially more efficient at producing software without becoming more effective at creating value.

![Organizations A and B generate equal benefit despite a fivefold difference in output. C generates four times that benefit.](images/essay-06/figure-01.webp)

*Figure 1 — The decoupling of activity and value. Increases in software production do not necessarily translate into proportional increases in economic contribution. Hypothetical example.*

There are two convenient ways to ask whether an engineering team has become more productive. Count its output, or ask its members. Each can produce a persuasive answer to a different question.

Linear reported that monthly merged pull requests rose from 2,111 to 5,341 between January and October 2026. The figures document an increase in merged changes. METR found that developers in a separate randomized study believed AI had saved them time even after completing tasks that took longer on average when AI was permitted.

One observation concerns production volume and the other concerns perceived effort. Neither tells us how much more valuable a product became to its customers.

---

## 3. Measuring the production system and its economic purpose

The preceding argument does not imply that engineering activity should cease to be measured.

Production systems require operational instrumentation.

An organization must understand whether work is progressing, where delays occur, whether verification capacity is sufficient, and whether delivery mechanisms are reliable.

The mistake is to confuse these diagnostic measurements with the economic objective of the system.

A factory manager may measure the operating temperature of a machine.

The temperature is useful because it provides information about the condition of the production system.

It is not the economic purpose of the factory.

Similarly, engineering organizations may measure pull request volume, review latency, test execution time, deployment frequency, and agent utilization.

These measurements can reveal important information about the production process.

They should not automatically become objectives in themselves.

A useful engineering measurement architecture distinguishes between four categories.

| Measurement category | Question |
|---|---|
| Economic outcomes | Is the organization creating value? |
| Product and operational outcomes | Are the relevant behaviors or conditions improving? |
| Production-system performance | How efficiently are interventions produced and evaluated? |
| Assurance and sustainability | Is production occurring within acceptable risk and quality constraints? |

Each category serves a different purpose.

Economic outcomes establish direction.

Product and operational outcomes provide evidence of progress.

Production-system measurements identify constraints.

Assurance measurements establish whether the observed productivity is sustainable.

The organization requires all four.

But they should not be treated as interchangeable.

---

## 4. The three clocks of engineering

In Essay I, I introduced three complementary measures of engineering flow:

- Feature Time to Code Complete (FTTCC).
- Feature Time to Ship (FTTS).
- Feature Time to Validated Outcome (FTTVO).

Together, these measures distinguish between the production of software, its delivery, and the acquisition of economically meaningful evidence.

Consider an initiative that has been prioritized for execution.

Let:

- `t_0` represent the time at which the initiative is prioritized for execution.
- `t_c` represent the time at which implementation is complete.
- `t_s` represent the time at which the intervention reaches its intended initial audience.
- `t_v` represent the time at which sufficient evidence exists to evaluate its outcome.

The three clocks can then be expressed as:

$$
FTTCC = t_c - t_0
$$

$$
FTTS = t_s - t_0
$$

$$
FTTVO = t_v - t_0
$$

The clocks share a common starting point.

This allows the organization to distinguish between improvements in implementation speed, delivery speed, and learning speed.

Consider a hypothetical initiative.

| Milestone | Conventional execution | AI-enabled execution |
|---|---:|---:|
| Code complete | Day 10 | Day 1 |
| Shipped | Day 15 | Day 6 |
| Outcome evaluated | Day 35 | Day 26 |

Implementation time declines by 90%.

Time to ship declines by 60%.

Time to validated outcome declines by approximately 26%.

All three improvements are economically relevant.

But they describe substantially different effects.

The organization has achieved a dramatic improvement in its ability to produce code, a meaningful improvement in its ability to deliver software, and a considerably smaller improvement in its ability to learn whether the intervention created value.

![Implementation falls from ten days to one while time to validated outcome falls from 35 days to 26.](images/essay-06/figure-02.webp)

*Figure 2 — The three clocks of engineering. Accelerating implementation does not necessarily accelerate delivery or economic learning proportionally. The three clocks reveal where the remaining constraints reside.*

This distinction becomes increasingly important as AI-enabled implementation accelerates.

An organization that measures only implementation time may conclude that its productive capacity has increased by an order of magnitude.

An organization that measures the complete economic feedback loop may discover that much of the original constraint remains.

---

## 5. What does it mean to validate an outcome?

The term validated outcome requires particular care.

It does not mean that the original target has necessarily been achieved.

It means that sufficient evidence exists to support an informed decision about the intervention.

An experiment that establishes that a particular feature does not improve retention can represent a successfully completed learning cycle.

An infrastructure intervention that fails to reduce operational costs may nevertheless reveal the actual source of those costs.

A customer discovery initiative may establish that the problem being investigated is insufficiently important to justify additional investment.

These are economically meaningful outcomes of investigation, even when the original hypothesis is invalidated.

A validation event should therefore distinguish among several possible decisions.

| Decision | Interpretation |
|---|---|
| Scale | Evidence supports additional investment |
| Iterate | Evidence supports a modified intervention |
| Terminate | Evidence does not justify continued investment |
| Continue observing | Available evidence remains insufficient |

The final category does not constitute a completed validation event.

This distinction prevents an organization from improving its apparent learning velocity by prematurely declaring experiments complete.

Validation standards should be established before the intervention wherever practical.

They should specify the intended metric, required evidence, relevant guardrails, and decision criteria.

The appropriate standard will depend on the nature of the initiative.

A high-volume consumer product may support controlled experimentation.

A low-volume enterprise product may require customer interviews, operational evidence, and carefully interpreted behavioral data.

A security improvement may be evaluated through threat models, executable controls, and independent verification.

An infrastructure initiative may be evaluated through changes in reliability, cost, or the marginal effort required to support future production.

The methodology should remain proportional to the uncertainty and economic consequences of the decision.

The objective is not to impose a single experimental technique on every engineering activity.

It is to establish a credible relationship between an intervention and the evidence used to evaluate it.

---

## 6. Decomposing the engineering feedback loop

The three clocks become more useful when the underlying production process is instrumented.

A representative software initiative might pass through the following stages.

| Stage | Beginning | End |
|---|---|---|
| Shaping | Prioritized | Specification ready |
| Building | Specification ready | First implementation submitted |
| Verification and integration | First implementation submitted | Final required change integrated |
| Release | Final change integrated | Intended initial audience reached |
| Observation and evaluation | Intended audience reached | Sufficient outcome evidence |

The stages are simplified. Actual initiatives may involve parallel activities, multiple work orders, repeated verification cycles, and progressive rollouts.

Nevertheless, establishing consistent milestone definitions allows organizations to identify where elapsed time accumulates.

Consider an organization in which implementation time declines from ten days to one day.

If verification and integration continue to require five days, these activities become increasingly important determinants of delivery performance.

If customer adoption and outcome evaluation require twenty days, further reductions in implementation time may produce relatively little improvement in the complete learning cycle.

The organization should not automatically conclude that every remaining delay is waste.

Certain verification processes are necessary.

Customer behavior may require time to observe.

Long-term retention cannot be established through a short-term experiment.

The objective is to distinguish unavoidable observation or assurance requirements from avoidable organizational latency.

This suggests measuring both active processing time and waiting time.

An initiative may require only two hours of human review while remaining in a review queue for three days.

The binding constraint is not necessarily the effort required to perform the review.

It may be the availability, scheduling, or allocation of review capacity.

This is the operational significance of the code supply chain introduced in Essay III.

The organization cannot systematically improve a production process whose constraints remain invisible.

![The 21 days include 4.5 days of active work, 6.5 of avoidable waiting and 10 of observation.](images/essay-06/figure-03.webp)

*Figure 3 — The anatomy of engineering latency. Decomposing elapsed time reveals opportunities to eliminate avoidable organizational latency without compromising necessary assurance or observation.*

---

## 7. The economic cost of delay

Engineering latency is not merely an operational inconvenience.

It can represent a material economic cost.

Consider an intervention expected to generate $120,000 in annual incremental contribution margin once successfully deployed.

Under a simplified assumption that the benefit accrues uniformly, each month of delay postpones approximately $10,000 of economic benefit.

This is the direct cost of delayed value realization.

However, uncertainty introduces a second category of cost.

Suppose an organization is investing $20,000 per month in an initiative whose underlying hypothesis is incorrect.

If the organization requires three months to establish that the hypothesis is invalid, it may commit substantially more resources than would have been necessary under a faster learning cycle.

Earlier validation can therefore create value in two ways:

- Accelerating the realization of benefits from successful initiatives.
- Reducing continued investment in unsuccessful initiatives.

A simplified representation of the expected economic cost of delay is:

$$
E[CoD(\Delta t)]
\approx
p_s B\Delta t
+
(1-p_s)W\Delta t
$$

Where:

- `Δt` represents the additional delay.
- `CoD(Δt)` represents the economic cost attributable to that delay.
- `E[CoD(Δt)]` represents the expected cost of the delay across possible outcomes.
- `p_s` represents the estimated probability of success.
- `1 − p_s` represents the probability of failure in this two-outcome model.
- `B` represents the economic benefit per unit of time that success would deliver.
- `W` represents the avoidable expenditure per unit of time that continues until an unsuccessful initiative is identified.
- `≈` indicates an approximation.

This is an illustrative local approximation. It assumes constant rates, a simplified success-or-failure model, and that the relevant benefits or avoidable expenditures are genuinely affected by the delay.

Real economic opportunities may exhibit nonlinear benefits, deadlines, competitive effects, and changing probabilities of success.

Nevertheless, the underlying principle is important.

Time has economic significance because decisions and outcomes have economic significance.

A reduction in engineering latency is valuable to the extent that it accelerates beneficial outcomes, reduces unnecessary expenditure, improves decision-making, or releases resources for more valuable opportunities.

The economic objective is not speed in isolation.

It is the reduction of economically consequential latency.

---

## 8. The velocity of economic learning

In an uncertain environment, an organization rarely knows in advance which interventions will produce the greatest economic value.

It must discover that information through a combination of research, experimentation, observation, and judgment.

This makes the rate of economically useful learning a potentially important determinant of organizational performance.

Consider two organizations with identical resources and access to AI.

The first evaluates five meaningful hypotheses each quarter.

The second evaluates fifteen.

If the hypotheses are comparable in significance and the evidence is equally credible, the second organization may acquire substantially more information about the opportunities available to it.

It can redirect resources earlier, refine its understanding of customers, and compound the benefits of previous discoveries.

However, counting experiments introduces the same measurement problem encountered with counting pull requests.

An organization can increase the number of experiments by pursuing trivial hypotheses.

It can increase its apparent learning velocity by lowering evidentiary standards.

It can generate numerous observations without changing any economically meaningful decision.

Consequently, the relevant objective is not experiment volume.

It is the acquisition of decision-relevant evidence.

One possible operational measure is the number of material hypotheses resolved during a given period.

Another is the time required to resolve a consequential uncertainty.

A third is the amount of economic exposure reduced through earlier decisions.

These measures should be interpreted alongside the significance of the underlying opportunities.

A single experiment that invalidates a major strategic assumption may create more economic value than fifty experiments involving minor interface adjustments.

The value of information depends on the decision it can improve.

This principle is established in statistical decision theory and the economics of information.

Formally, the expected value of sample information can be represented as:

$$
EVSI =
E_X\left[\max_a E[U(a,\theta)\mid X]\right] - \max_a E[U(a,\theta)]
$$

Where:

- `EVSI` represents the expected improvement in decision value from observing new evidence, before deducting the cost of obtaining it.
- `a` represents an available decision.
- `θ` represents the uncertain state of the world.
- `X` represents the evidence the investigation may reveal.
- `U(a, θ)` represents the economic utility of choosing a when the state is θ.
- `E[U(a, θ)]` represents the expected utility of that decision given current information.
- `E[U(a, θ) ∣ X]` represents its expected utility after observing X.
- `max_a` selects the highest expected utility among the available decisions.
- `E_X` averages the value of the best decision for each possible observation, weighted by the probability of that observation.

The first term represents the expected value of making a decision after obtaining additional information.

The second represents the expected value of making the decision using currently available information.

An investigation is economically attractive when its expected informational benefit exceeds its cost, including the cost of delay.

Organizations will rarely possess sufficiently precise estimates to calculate this expression for every initiative.

Its practical implication is nevertheless powerful.

Engineering experiments should be prioritized partly according to the importance of the uncertainty they resolve.

Linear also describes implementing alternatives to inform a product decision. The company closed 1,182 pull requests without merging them in October 2026, compared with 251 a year earlier. The count cannot distinguish informative experiments from abandoned work.

To evaluate a discarded implementation, reconstruct the decision it informed. What would the team have done without the evidence? What became observable through the implementation? How did that observation affect the next commitment?

**The objective of an outcome-driven engineering organization is not to maximize the rate at which it produces software. It is to maximize the rate at which it discovers and realizes valuable opportunities.**

---

## 9. An outcome-oriented hierarchy of engineering metrics

An effective measurement system should connect engineering activity to the economic objectives of the organization.

This requires a hierarchy rather than a single universal productivity metric.

At the highest level, the organization identifies the economic outcomes it is attempting to improve.

These may include revenue growth, contribution margin, customer retention, operating efficiency, or risk reduction.

At the next level, it identifies the product and operational outcomes believed to influence those economic objectives.

These may include activation, adoption, workflow completion, customer satisfaction, reliability, or the cost of delivering a service.

At the production-system level, it measures how efficiently interventions are produced, delivered, and evaluated.

Finally, it establishes guardrails that protect the quality and sustainability of the system.

A representative hierarchy might be structured as follows.

### Level I — Economic outcomes

- Revenue and contribution margin.
- Customer retention and expansion.
- Operating expenditure.
- Expected losses and economic risk.

### Level II — Product and operational outcomes

- Customer activation.
- Adoption and engagement.
- Workflow completion.
- Customer support requirements.
- Service reliability.
- Operational efficiency.

### Level III — Production-system performance

- Feature Time to Code Complete.
- Feature Time to Ship.
- Feature Time to Validated Outcome.
- Stage-specific processing and waiting times.
- Work in progress.
- Time required to resolve material hypotheses.

### Level IV — Assurance and sustainability

- Change failure and deployment rework.
- Recovery time.
- Escaped defects.
- Security and compliance violations.
- Customer-facing incidents.
- Maintenance burden and complexity accumulation.
- Human intervention required to support autonomous execution.

![Economic outcomes connect to product outcomes, production performance and assurance.](images/essay-06/figure-04.webp)

*Figure 4 — The outcome-oriented metrics hierarchy. Economic outcomes establish direction, product outcomes provide evidence of progress, production metrics reveal constraints, and assurance metrics protect sustainable value creation.*

The hierarchy should not be interpreted as a strictly deterministic tree.

Multiple product outcomes may influence the same economic objective.

An engineering investment may affect several product capabilities simultaneously.

Certain economic contributions may be difficult to attribute to a particular intervention.

The hierarchy represents the organization’s current understanding of the mechanisms through which engineering contributes to economic value.

Those relationships are themselves hypotheses subject to empirical validation.

This is an important application of Outcome-Driven Development.

The measurement architecture must evolve as the organization’s understanding of value creation improves.

---

## 10. Measuring the quality of production

In Essay IV, I argued that engineering quality becomes a form of productive capacity under conditions of abundant execution.

The implication for measurement is that improvements in throughput cannot be evaluated independently of their consequences for assurance and sustainability.

Consider two organizations that increase their software delivery throughput.

| Metric | Before AI | Organization A | Organization B |
|---|---:|---:|---:|
| Monthly deployments | 100 | 300 | 300 |
| Change failure rate | 5% | 15% | 3% |
| Expected failed deployments | 5 | 45 | 9 |

Both organizations triple their deployment frequency.

Organization A experiences a substantial deterioration in its change failure rate.

Organization B improves its change failure rate while increasing throughput.

However, even Organization B experiences more failed deployments in absolute terms than the original baseline.

The figures are illustrative, but they reveal an important measurement principle.

Relative quality measures should be interpreted alongside absolute operational consequences.

A declining failure rate does not necessarily imply a declining total burden of failure when production volume increases substantially.

Nor are all failures economically equivalent.

A rapidly reversed visual defect and an irreversible data corruption incident should not be treated as interchangeable events.

The organization should therefore examine:

- The frequency of failures.
- The severity and economic consequences of failures.
- The time required to detect and recover from failures.
- The amount of human intervention required.
- The maintenance and complexity burden created by production.

An organization that increases throughput by transferring costs into incident response, customer support, or future maintenance has not necessarily improved its economic productivity.

It may simply have displaced the costs of production.

The relevant objective is sustainable productive capacity, not gross production volume.

---

## 11. Measuring the return on assurance capital

Engineering measurement should also account for investments that improve the productive capacity of future work.

An engineer who introduces a reusable verification mechanism may not immediately improve customer activation or revenue.

Nevertheless, the mechanism may reduce the marginal cost of hundreds of subsequent initiatives.

Similarly, architectural improvements may reduce coordination costs, increase autonomous execution capacity, or eliminate recurring operational failures.

These investments should be evaluated through their expected and observed effects on the production system.

Consider a reusable automated verification mechanism.

Before its introduction, each applicable software change requires thirty minutes of human verification.

After its introduction, the requirement declines to five minutes while maintaining an equivalent assurance standard.

If the organization performs 600 applicable changes each month, the mechanism releases 250 hours of human capacity.

$$
600 \times \frac{30-5}{60}=250
$$

At an illustrative opportunity cost of $100 per hour, this represents $25,000 of potentially reusable human capacity each month.

The distinction between released capacity and realized economic savings is important.

The organization has not necessarily reduced its cash expenditure by $25,000.

The economic benefit depends on whether the released capacity is redeployed toward valuable work, reduces future hiring requirements, or produces another measurable improvement.

An engineering investment should not receive automatic credit for theoretical savings that the organization cannot realize.

Nevertheless, this example demonstrates why the economic contribution of engineering cannot be restricted to immediately observable customer-facing outcomes.

Engineering also creates productive capital.

The measurement system must recognize both the direct creation of value and the creation of capabilities through which future value can be produced.

---

## 12. The problem of comparability

Engineering work is heterogeneous.

A minor interface modification, a database migration, a security redesign, and an exploratory product initiative differ substantially in complexity, uncertainty, risk, and economic significance.

Comparing their delivery times without accounting for these differences can produce misleading conclusions.

Suppose an organization reports that median feature delivery time has declined by 50%.

Several explanations are possible.

The production system may have become more efficient.

The organization may have improved its ability to decompose work.

It may have shifted toward smaller initiatives.

It may have changed the definition of a completed feature.

It may have deferred complex or high-risk work.

The observed improvement cannot be interpreted without understanding the underlying distribution of work.

A more informative approach is to classify initiatives along several dimensions.

| Dimension | Measurement purpose |
|---|---|
| Scope | Distinguish small changes from substantial initiatives |
| Complexity | Account for technical and organizational difficulty |
| Risk | Account for differing assurance requirements |
| Uncertainty | Distinguish known implementations from exploratory work |
| Economic significance | Establish the importance of the opportunity |

These classifications need not become elaborate estimation systems.

Their purpose is to establish sufficient comparability to support meaningful operational analysis.

An organization might compare median and upper-percentile delivery times for similarly sized initiatives within the same product domain.

It might examine the evolution of verification latency for changes subject to comparable risk policies.

It might track the time required to resolve hypotheses of similar economic significance.

Reference initiatives can provide an additional basis for comparison.

The organization can periodically examine representative examples of work and evaluate how the resources, latency, and assurance requirements associated with them have changed.

The objective is not to eliminate all variation.

It is to avoid interpreting changes in the composition of work as changes in productivity.

---

## 13. Measuring the mini-founder

In Essay V, I introduced the mini-founder as an individual with end-to-end responsibility for pursuing a bounded economic outcome.

The role may emerge from engineering, product management, design, analytics, commercial operations, or other professional disciplines.

As individuals assume broader ownership, their contribution becomes increasingly difficult to evaluate through function-specific activity metrics.

A product manager who independently implements an intervention cannot be adequately evaluated through the number of requirements documents produced.

A designer who discovers and resolves a customer problem cannot be adequately evaluated through the number of designs completed.

An engineer who determines that an initiative should not be built cannot be adequately evaluated through implementation volume.

The appropriate unit of evaluation becomes the individual’s contribution to the pursuit of economic outcomes.

This requires examining several dimensions.

### Opportunity judgment

Does the individual identify economically meaningful problems?

Do they distinguish between high-value opportunities and activities that merely appear productive?

### Resource allocation

Does the individual use human expertise, artificial intelligence, and organizational resources proportionally to the expected value of the opportunity?

### Execution effectiveness

Can the individual convert intent into a trustworthy intervention without unnecessary delay or coordination overhead?

### Empirical discipline

Does the individual establish credible evidence, acknowledge uncertainty, and revise decisions when the evidence contradicts the original hypothesis?

### Sustainable contribution

Does the individual preserve or improve the productive capacity of the organization?

Do their decisions create reusable capabilities or impose future costs on others?

These dimensions describe the quality of economic ownership rather than the volume of activity performed.

An exceptional outcome owner may produce relatively little software during a particular period.

Their most valuable contribution may be identifying the correct opportunity, resolving a consequential uncertainty, or preventing an economically unsound investment.

The mini-founder should therefore be evaluated through a longitudinal record of decisions, interventions, evidence, and consequences.

Not through a leaderboard of production artifacts.

---

## 14. The attribution problem

The preceding argument introduces a substantial difficulty.

Economic outcomes are rarely attributable to a single individual.

A successful product initiative may depend on prior architectural investments, customer relationships established by another department, a shared design system, existing distribution channels, and the contributions of numerous specialists.

Market conditions may improve independently of the intervention.

A competitor may exit the market.

A seasonal change may alter customer behavior.

An outcome owner may benefit from circumstances beyond their control.

Conversely, an excellent decision may produce an unfavorable outcome because of an event that could not reasonably have been anticipated.

Consequently, the observed economic performance of an initiative cannot automatically be interpreted as the economic contribution of its owner.

A useful conceptual distinction is between the observed outcome and the counterfactual outcome.

The economic effect of an intervention can be represented as:

$$
\Delta V = V_1 - V_0
$$

Where:

- `ΔV` represents the incremental economic effect of the intervention.
- `V_1` represents the economic value observed under the intervention.
- `V_0` represents the economic value that would have occurred without it.

The second quantity is generally unobservable.

Controlled experiments, quasi-experimental methods, historical comparisons, and other forms of causal inference attempt to estimate it.

Even when the effect of an intervention can be credibly estimated, attributing that effect among its contributors remains a separate problem.

The contribution of an individual might conceptually be represented as:

$$
MC_i = V(S)-V(S\setminus\{i\})
$$

Where:

- `MC_i` represents the marginal economic contribution of individual i to this particular group.
- `S` represents the complete group of contributors.
- `i` identifies the individual being evaluated.
- `V(S)` represents the economic value created by the complete group.
- `S ∖ {i}` represents the group with individual i removed.
- `V(S ∖ {i})` represents the economic value the remaining contributors would have created without that individual under the assumed conditions.

This expression describes the marginal contribution of the individual relative to a hypothetical arrangement without that individual.

In practice, the counterfactual is difficult to establish.

Contributors are interdependent.

Their skills may be complementary.

Removing one individual may change the behavior of the entire system.

The sum of separately estimated marginal contributions need not equal the total value created.

These difficulties are well established in cooperative game theory, including work on the allocation of value among cooperating participants.

The implication is not that individual contribution cannot be meaningfully evaluated.

It is that such evaluation requires judgment, contextual evidence, and an explicit acknowledgment of uncertainty.

An organization should distinguish between:

- The value created by an initiative.
- The responsibilities and decisions owned by an individual.
- The evidence of that individual’s contribution.
- The enabling contributions of other individuals and systems.

This distinction becomes essential if economic contribution is subsequently used to inform compensation.

A measurement system that produces precise numerical estimates of individual value without credible attribution may create the appearance of rigor while concealing substantial uncertainty.

---

## 15. A record of economic contribution

Although perfect attribution is unlikely to be achievable, organizations can improve the quality of the evidence available to evaluate individual contribution.

One approach is to maintain a structured record of economic initiatives.

Each record would capture the opportunity, the decisions made, the resources consumed, the evidence obtained, and the resulting consequences.

An illustrative record might resemble the following.

```yaml
initiative:
  id: activation-014

  outcome_owner: product-engineering-lead

  opportunity:
    description: Reduce onboarding friction
    metric: seven_day_activation_rate
    baseline: 0.35
    target: 0.55

  hypothesis:
    description: Configuration complexity prevents activation

  intervention:
    description: Remove unnecessary configuration requirements

  resources:
    human_hours: 24
    ai_execution_cost_usd: 80
    experiment_cost_usd: 120

  flow:
    time_to_code_complete_days: 1
    time_to_ship_days: 3
    time_to_validated_outcome_days: 24

  evidence:
    method: controlled_experiment
    estimated_activation_lift_pp: 8
    confidence_interval_pp: [3, 13]
    guardrail_violations: none_observed

  decision:
    action: expand_rollout
    target_achieved: false

  contribution:
    opportunity_identification: outcome_owner
    intervention_design: outcome_owner
    implementation: outcome_owner_and_ai
    statistical_review: analytics_specialist
    enabling_capabilities:
      - shared_experimentation_platform
      - automated_regression_suite

  economic_evaluation:
    realized_incremental_value_usd: unknown
    projected_value: pending_retention_analysis
    attribution_confidence: not_established
```

The example deliberately distinguishes between an observed product outcome and its eventual economic value.

An increase in activation does not automatically establish an increase in long-term retention or revenue.

The record also distinguishes between the individual responsible for the initiative and the other contributors who enabled its execution.

Such records can provide a more informative basis for evaluating contribution than conventional activity summaries.

Over time, they may reveal patterns in opportunity selection, decision quality, execution effectiveness, resource allocation, and empirical discipline.

They also provide a foundation for organizational learning.

The organization can examine not merely what was produced, but why it was produced, what was learned, and which decisions subsequently changed.

This creates an institutional memory of economic execution.

![Activation rises by an estimated eight percentage points. Economic value and individual attribution remain uncertain.](images/essay-06/figure-05.webp)

*Figure 5 — The record of economic contribution. A contribution record connects opportunity selection, resource consumption, execution, empirical evidence, and subsequent decisions without conflating product impact with individual economic attribution.*

---

## 16. The danger of turning measurement into a target

Any measurement system can alter the behavior of the individuals being measured.

This is commonly associated with Goodhart’s law: a statistical relationship may deteriorate when it becomes the subject of control.

Campbell’s law similarly examines the distortions that can emerge when quantitative indicators are used for consequential social decisions.

Engineering organizations are particularly susceptible to these effects.

Reward pull request volume, and individuals may divide work into unnecessarily numerous pull requests.

Reward feature completion, and individuals may prioritize easily completed features.

Reward time to ship, and individuals may reduce the scope or rigor of verification.

Reward experiment volume, and individuals may pursue inconsequential hypotheses.

Reward immediate revenue contribution, and individuals may neglect infrastructure, reliability, or long-term product development.

Even an outcome-oriented measurement system can be manipulated.

An individual responsible for customer activation may improve the metric by redefining activation, changing the eligible population, or introducing incentives that produce undesirable downstream behavior.

The solution is not to abandon measurement.

It is to recognize that metrics are imperfect representations of an underlying economic objective.

A robust measurement architecture combines outcome measures, diagnostic indicators, guardrails, contextual evidence, and human judgment.

It also distinguishes between measurements used to improve a production system and measurements used to evaluate individuals.

Review latency may reveal an organizational bottleneck.

It should not automatically become a performance target for individual reviewers.

Feature delivery time may reveal an inefficient production process.

It should not automatically become a quota imposed on every engineer.

Measurements should help individuals understand and improve the system through which they create value.

They should not become substitutes for understanding value itself.

---

## 17. Measuring the AI transformation

The adoption of AI introduces another attribution problem.

Organizations may improve engineering productivity while simultaneously introducing better specifications, reducing work in progress, automating verification, simplifying architecture, and changing organizational ownership.

If all these changes occur together, it becomes difficult to determine which mechanisms produced the observed improvement.

This suggests distinguishing among three overlapping categories of transformation.

### Establish the baseline

Measure the existing production system before introducing substantial changes.

Understand delivery times, waiting times, failure rates, work composition, and the existing economic feedback loop.

### Improve engineering fundamentals

Address avoidable coordination overhead, unreliable verification, excessive work in progress, and other constraints that exist independently of AI.

### Expand AI-enabled execution

Introduce autonomous production capabilities, redesign ownership boundaries, and expand the scope of safely delegable work.

These categories need not be executed sequentially.

An organization should not postpone valuable AI adoption until every conventional engineering deficiency has been resolved.

However, where practical, interventions should be instrumented so that their effects can be distinguished.

Consider the following hypothetical progression.

| Metric | Baseline | Improved fundamentals | AI-enabled production |
|---|---:|---:|---:|
| Median time to code complete | 10 days | 7 days | 2 days |
| Median time to ship | 18 days | 12 days | 6 days |
| Median time to validated outcome | 40 days | 30 days | 24 days |
| Change failure rate | 8% | 5% | 5% |

The organization observes improvements associated with both engineering fundamentals and AI-enabled execution.

The progression does not, by itself, establish causality. Changes in work composition, personnel, customer behavior, or other conditions may influence the results.

Stronger evaluation might use staggered adoption, comparable reference initiatives, matched teams, or controlled pilots where feasible.

The broader objective is to establish whether the organization is becoming more effective, understand which mechanisms contribute to that improvement, and determine where additional investment is justified.

The adoption of AI is itself an economic hypothesis.

It should be evaluated through the same outcome-driven methodology applied to other organizational investments.

![Median FTTVO falls from 40 to 30 to 24 days across three phases. The comparison alone cannot establish causality.](images/essay-06/figure-06.webp)

*Figure 6 — Measuring the transformation. Establishing a baseline and separately instrumenting engineering improvements and AI-enabled interventions can help organizations understand the mechanisms contributing to productivity gains.*

---

## 18. Predictions for the next five years

If the mechanisms described in this essay are directionally correct, several developments should become increasingly observable.

First, conventional measures of engineering activity will become less informative as indicators of individual economic contribution.

Second, organizations will increasingly distinguish between implementation speed, delivery speed, and the speed of economically meaningful learning.

Third, engineering measurement will place greater emphasis on the end-to-end production system rather than the isolated productivity of individual functions.

Fourth, investments in reusable assurance and autonomous execution infrastructure will increasingly be evaluated through their effects on future productive capacity.

Fifth, engineering, product, design, and analytical contributions may become more difficult to separate as individuals assume broader outcome ownership.

Sixth, organizations may develop richer longitudinal records of individual contribution, including decisions, resource allocations, validated outcomes, and enabling investments.

Seventh, the difficulty of attributing economic value among individuals will become increasingly consequential as differences in apparent individual leverage expand.

Finally, organizations that establish credible relationships between engineering decisions and economic outcomes may allocate talent and capital more effectively than organizations that rely primarily on activity-based proxies.

These predictions remain conditional.

AI may also improve the reliability of certain conventional measurements.

Some organizations may discover that operational indicators remain useful predictors of economic performance within particular contexts.

New measurement methodologies may emerge that are substantially more effective than those described here.

The fundamental requirement is that measurement evolves alongside the economic conditions of production.

---

## 19. From theory to practice

### Measure the value of one investigation

Choose a pending decision with two credible alternatives. Before doing any exploratory work, record the option the team currently favors, the cost of pursuing it, and one observation that would change the choice.

Suppose the team plans to build a custom import service because it expects the existing importer to fail on large accounts. Agree on the acceptable processing time and error rate. Run a representative, authorized test against the existing importer before implementing a replacement.

Limit the initial investigation to half a day. Capture the result and the decision in the same ticket. If the importer meets both requirements, identify which planned work can be deferred. If it fails, record the specific constraint a replacement must address. If the test data are unrepresentative, label the result inconclusive.

Within the next planning cycle, check which commitment actually changed. Record the cost of obtaining the evidence, the resources released or redirected, and the remaining uncertainty. A cancelled estimate is a change in planned work. Claim realized savings only when the corresponding expenditure has actually been avoided.

The investigation can be worthwhile even when the original choice survives, particularly if it resolves a material risk. State which risk was resolved and how that affected the decision.

---

## Conclusion

The purpose of engineering is not the production of software.

It is the creation of value through the application of technical and other productive capabilities.

For much of the history of software development, implementation represented a sufficiently expensive activity that organizations devoted considerable attention to measuring and optimizing it.

Artificial intelligence changes the relative economics of that activity.

As the marginal cost of implementation declines, the ability to generate software becomes less informative as a measure of the ability to create value.

The organization must distinguish between the production of an artifact, its delivery, the evidence of its consequences, and its ultimate economic contribution.

It must understand the constraints of the production system without confusing those constraints with its economic purpose.

It must recognize the value of investments that expand future productive capacity.

It must evaluate the decisions of individuals without pretending that complex organizational outcomes can always be precisely attributed to them.

The challenge is not simply to identify better engineering metrics.

It is to establish a measurement architecture appropriate to an economy in which execution is increasingly abundant and judgment remains consequential.

The next essay will examine whether these changing conditions produce a more evenly distributed pattern of human contribution or amplify the differences between individuals.

That question cannot be answered by counting the artifacts they produce.

It requires understanding the economic consequences of the opportunities they select, the decisions they make, and the systems they improve.

**The defining measure of engineering productivity in the AI era may not be how much an individual can produce, but how much economic value they can create from the productive capacity available to them.**

---

### Further reading

- Frederick P. Brooks Jr., *The Mythical Man-Month* (1975).
- John D. C. Little, *A Proof for the Queuing Formula: L = λW* (1961).
- Ronald A. Howard, *Information Value Theory* (1966).
- Lloyd S. Shapley, *A Value for n-Person Games* (1953).
- Donald T. Campbell, *Assessing the Impact of Planned Social Change* (1976).
- Donald G. Reinertsen, *The Principles of Product Development Flow* (2009).
- Nicole Forsgren, Jez Humble, and Gene Kim, *Accelerate* (2018).
- Ron Kohavi, Diane Tang, and Ya Xu, *Trustworthy Online Controlled Experiments* (2020).
- Nicole Forsgren et al., The SPACE of Developer Productivity: There’s More to It Than You Think (2021).
- Daniel Russo et al., *The DevEx Framework: Developer Experience in Practice* (2023).
- Judea Pearl and Dana Mackenzie, *The Book of Why* (2018).

---

### About the cover

**Plate VI — The Measurement of Value.** Mechanical chart recorder.

A precision sensing mechanism translates activity into a continuous, observable record on a rotating drum.

The apparatus illustrates the importance of measuring the consequences of engineering work. Measurement makes it possible to distinguish production, delivery, learning, and economic contribution.

**Red accent:** the moment observation becomes recorded evidence.

---

*This essay is part of The Economics of AI-Native Execution, an ongoing inquiry into the relationship between intelligence, production, and economic value.*

### Empirical evidence

Appendix A — Evidence from Industry collects the case studies, counterevidence, and open questions behind the ten essays in The Economics of AI-Native Execution.

*Previous: [The Rise of the Mini-Founder — The Convergence of Engineering, Product, and Business](05-the-rise-of-the-mini-founder.md).*

*Next: [The Power Law of Human Talent — Will AI Turn 10x Engineers Into 100x Engineers?](07-the-power-law-of-human-talent.md)*

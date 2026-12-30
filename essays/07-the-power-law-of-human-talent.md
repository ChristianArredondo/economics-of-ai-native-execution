# The Power Law of Human Talent

*Will AI Turn 10x Engineers Into 100x Engineers?*

![Three levers move pointers by different amounts on separate scales.](../brand/covers/plate-07.webp)

**The Economics of AI-Native Execution — Part II: The Economics of Human Contribution (Essay VII)**

---

In 1981, economist Sherwin Rosen examined a peculiar characteristic of certain labor markets.

Relatively small differences in individual ability could produce extraordinarily large differences in economic outcomes.

The most successful performers, authors, and other professionals could command incomes far exceeding those of individuals whose abilities were only moderately different from their own.

The economic explanation did not lie exclusively in the distribution of talent.

It also lay in the technologies through which that talent was expressed.

A musician could record a performance once and distribute it to millions of listeners. An author could produce a single manuscript and reach an audience far larger than would have been possible through individual instruction.

The cost of expanding the reach of their work was no longer proportional to the amount of labor required to produce it.

Rosen’s [*The Economics of Superstars*](https://people.stern.nyu.edu/wgreene/entertainmentandmedia/rosensuperstars.pdf) established an important relationship between individual ability, the substitutability of that ability, and the technologies capable of amplifying it.

Software engineering already exhibits some of these characteristics. A technical decision can influence an organization’s productive capacity for years.

Artificial intelligence may introduce an additional mechanism of amplification.

For much of the history of software engineering, the economic scope of an individual was constrained by their capacity for execution and their ability to coordinate the execution of others.

What happens when those constraints begin to weaken?

Will AI reduce the differences between individual contributors by making specialized capabilities more widely accessible?

Or will it amplify those differences by enabling certain individuals to direct substantially greater productive capacity?

I believe these effects can coexist.

**AI may compress the distribution of execution capability while expanding the distribution of economic contribution.**

---

## 1. Productivity and economic contribution

The traditional notion of the 10x engineer is economically imprecise.

Ten times what?

The volume of code produced? The number of features delivered? The complexity of technical problems resolved? The value generated for the organization?

These are different distributions.

An engineer who implements ten times as many changes as a colleague does not necessarily generate ten times as much economic value.

An engineer who recognizes that a particular feature should not exist may generate substantial value without implementing anything at all.

As established in Essay VI, the economic contribution of an individual must ultimately be understood through the consequences of their decisions and actions, not exclusively through the artifacts they produce.

As AI expands execution capacity, the economic significance of the decisions governing production may increase.

The relevant comparison is between individuals directing productive resources toward different economic outcomes.

The distribution of execution capability and the distribution of economic contribution need not evolve in the same direction.

---

## 2. The nature of concentrated performance

Organizational theories have frequently assumed that individual performance follows a relatively symmetrical distribution. However, some forms of performance exhibit substantial positive skew.

In 2012, Ernest O’Boyle and Herman Aguinis published [*The Best and the Rest: Revisiting the Norm of Normality of Individual Performance*](https://doi.org/10.1111/j.1744-6570.2011.01239.x).

Their analysis of 198 samples, encompassing hundreds of thousands of individuals across several fields, identified substantial concentration in measured performance and characterized the observed distributions as Paretian.

[Subsequent research](https://doi.org/10.1111/peps.12060) has questioned whether the characteristics of those measurements justify conclusions about the underlying distribution of individual job performance.

The distinction is important.

A distribution of measurable outcomes is not necessarily a distribution of inherent human ability. Differences in opportunity, resources, demand, and organizational context can produce considerably different outcomes among individuals with comparable capabilities.

Nor does evidence of concentration establish that a particular distribution is mathematically a power law.

Nevertheless, consider the possibility that a relatively small proportion of contributors accounts for a disproportionately large proportion of the economic value generated within an organization.

![A heavy tail makes very large contributions more frequent than a bell curve suggests.](images/essay-07/figure-01.webp)

*Figure 07.1 — The Distribution of Contribution. A heavy-tailed distribution illustrates how unusually large individual contributions may occur more frequently than a bell-shaped distribution would suggest.*

A Pareto distribution provides an illustrative model through which to examine the implications of this possibility.

For an idealized Pareto distribution with a finite mean, the share of aggregate contribution attributable to the highest-performing fraction of contributors is:

$$
C(p)=p^{1-\frac{1}{\alpha}}
$$

Where:

- `C(p)` represents the share of total contribution attributable to the top fraction p of contributors.
- `p` represents the fraction of contributors, expressed as a decimal greater than zero and no greater than one. For example, 0.05 denotes the top 5%.
- `α` represents the Pareto shape parameter. A finite mean requires α greater than one.
- `1 − 1/α` is the exponent that relates population share to contribution share.

Under different assumptions about the shape parameter:

| Pareto shape parameter | Share of contribution generated by the top 5% |
| ---: | ---: |
| 2.0 | 22.4% |
| 1.5 | 36.8% |
| 1.2 | 60.7% |
| 1.1 | 76.2% |

The figures are mathematical implications of the assumed distribution, not empirical estimates of employee contribution.

They nevertheless illustrate an important economic possibility.

A relatively small change in the degree of concentration can substantially change the proportion of aggregate value attributable to a small number of contributors.

If the top 5% of contributors generate a majority of an organization’s value, the economic consequences of recruiting, empowering, and retaining those individuals may be substantial.

But the premise must be established rather than assumed.

Actual economic contributions arise through interactions between individuals, organizational resources, prior investments, and external conditions. The model assumes nonnegative, additively attributable contributions. As discussed in Essay VI, establishing such an attribution is considerably more difficult than calculating a distribution.

The Grok Bot team's presentation distinguishes a contributor's individual pull request count from the total volume of changes across the team. A distribution of authored changes can tell us who submitted the work. Estimating economic contribution would also require an account of the shared systems, judgments, and complementary work that made those changes possible. The proposed distribution of economic value remains a hypothesis.

The relevant question is therefore not whether every organization follows a particular power law.

It is whether the economic mechanisms introduced by AI make highly concentrated contribution more likely in certain organizational environments.

---

## 3. The economics of amplification

An increase in the productivity of exceptional individuals does not, by itself, establish an increase in the concentration of economic contribution.

Consider a simplified relationship between an individual’s baseline contribution and their contribution in an AI-enabled environment:

$$
V_i^{\mathrm{AI}}=A_iV_i^{0}
$$

Where:

- `i` identifies an individual contributor.
- `V_i^{0}` represents the individual’s baseline economic contribution over a specified period.
- `V_i^{AI}` represents the individual’s economic contribution with AI over a comparable period.
- `A_i` represents the individual’s effective amplification factor, accounting for changes in outcomes and associated costs.
- `A_i V_i^{0}` represents the baseline contribution multiplied by that factor.

The superscripts 0 and AI label the two conditions. They indicate which contribution is being measured.

The model assumes positive baseline contributions and comparable circumstances. It describes a potential change in contribution; it does not independently establish that AI caused the change.

Consider a hypothetical organization with 100 contributors.

Five generate ten units of contribution each. The remaining 95 generate one unit each.

The first group accounts for approximately 34.5% of aggregate contribution.

Now consider three possible patterns of AI amplification:

| Scenario | Amplification of initial top 5% | Amplification of remaining 95% | Total contribution | Initial top 5% share |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 1× | 1× | 145 | 34.5% |
| Uniform amplification | 5× | 5× | 725 | 34.5% |
| Compression | 3× | 8× | 910 | 16.5% |
| Concentration | 12× | 3× | 885 | 67.8% |

![The original top five percent account for 34.5% at baseline, 16.5% under compression and 67.8% under concentration.](images/essay-07/figure-02.webp)

*Figure 07.2 — The Alternative Effects of Amplification. AI can increase aggregate economic contribution while preserving, compressing, or expanding its concentration among individuals.*

Aggregate contribution increases in every AI-enabled scenario, but its relative distribution remains unchanged only under uniform amplification.

Importantly, the scenario with the greatest concentration does not necessarily produce the greatest aggregate contribution.

An organization’s economic objective is not to maximize the differences between individuals.

It is to maximize sustainable aggregate value.

The possibility of increased concentration depends on the distribution of effective amplification factors and their relationship to baseline contribution.

Four mechanisms may influence that relationship:

- The democratization of specialized capabilities.
- The amplification of judgment.
- The expansion of individual economic scope.
- The ability of individuals to increase the productive capacity of others.

---

## 4. The democratization of specialized capabilities

There is already empirical evidence that AI can function as an equalizer.

In a [study published in the *Quarterly Journal of Economics*](https://doi.org/10.1093/qje/qjae044) in 2025, Erik Brynjolfsson, Danielle Li, and Lindsey Raymond examined the introduction of a generative AI assistant among more than 5,000 customer support agents.

Average productivity, as measured by successfully resolved issues per hour, increased by approximately 15%.

Less experienced and lower-skilled workers benefited disproportionately, with improvements of approximately 30% in issues resolved per hour. Highly skilled and experienced workers experienced considerably smaller gains.

One interpretation is particularly relevant to software engineering.

AI can make capabilities that previously required specialized experience more widely available.

A junior engineer can receive assistance reasoning about an unfamiliar codebase.

A product manager can develop a functioning prototype.

A designer can implement an interface.

A domain expert can automate a workflow without first acquiring extensive software engineering experience.

Specialized capabilities become less exclusive, increasing the substitutability of individuals performing certain kinds of work.

However, equalization within a defined task is not equivalent to equalization across the entire process of value creation.

An individual capable of implementing a specification is not necessarily capable of determining whether the specification should exist.

The distinction becomes more consequential when the individual is no longer required to work exclusively from predetermined specifications.

---

## 5. The amplification of judgment

Productivity is frequently evaluated within a predetermined scope of work.

An engineer receives a technical requirement. A consultant receives a defined analytical problem.

The economic opportunity created by abundant execution extends beyond performing these tasks more efficiently.

Recall the economic argument established in Essay II.

A reduction in the marginal cost of software production expands the set of opportunities that can justify investment.

As implementation and coordination costs decline, the capacity to select among economically viable initiatives may become more important.

Consider two contributors with comparable access to AI and equivalent budgets.

The first uses the additional capacity to implement a larger portion of an existing roadmap.

The second uses it to investigate customer behavior, identify a commercially meaningful problem, test competing explanations, and direct implementation toward the most promising intervention.

Both may generate value.

The distinction is that the second is exercising discretion over a larger portion of the organization’s investment process.

This includes decisions concerning which opportunities to investigate, which hypotheses to pursue, how much to invest in obtaining evidence, and when to abandon an initiative.

AI can accelerate the consequences of both poor and valuable decisions.

![Five contributors converge in execution capability while their economic contributions diverge.](images/essay-07/figure-03.webp)

*Figure 07.3 — Capability and Contribution. Differences in execution capability may diminish even as differences in economic contribution increase.*

This does not imply that judgment is permanently beyond the capabilities of AI.

AI may also improve the ability of individuals to identify valuable problems, analyze evidence, and make economically sound decisions. If these capabilities become widely reproducible, the distribution of contribution may compress rather than expand.

The hypothesis is that, within a particular period and organizational context, differences in the quality of economically consequential decisions may remain significant even as differences in execution capability decline.

---

## 6. The uneven frontier of amplification

Expertise and AI assistance are not uniformly complementary.

In [*Navigating the Jagged Technological Frontier*](https://doi.org/10.1287/orsc.2025.21838), a field experiment involving 758 knowledge workers, researchers found that AI-assisted participants completed tasks within the model’s capability frontier more rapidly and produced higher-quality results.

On a task outside that frontier, however, access to AI reduced the likelihood of producing a correct solution.

A [randomized study published by METR in 2025](https://arxiv.org/abs/2507.09089) examined experienced open-source developers working in repositories with which they were already familiar.

When allowed to use the AI tools available during the study, the participants took 19% longer to complete their tasks.

This result was particularly interesting because the developers themselves expected AI to accelerate their work.

A [subsequent METR update in February 2026](https://metr.org/blog/2026-02-24-uplift-update/) suggested that newer tools were likely providing greater speed improvements, while acknowledging selection effects and measurement difficulties that limited the strength of that conclusion.

These results illustrate the conditional, rather than permanent, nature of amplification.

The effectiveness of AI depends on the tasks being performed, the organizational context, the cost of verification, and the ability of individuals to recognize when delegation is appropriate.

A technically capable contributor who delegates indiscriminately may generate considerable rework.

An individual who understands when to delegate, how to constrain execution, and how to establish the suitability of AI-generated work may obtain substantially greater value from the same productive resources.

Conversely, an expert whose advantage derives primarily from a capability that AI has commoditized may experience a reduction in relative economic differentiation.

AI does not necessarily amplify every form of talent.

It changes the relative economic scarcity of different capabilities.

---

## 7. The expansion of individual economic scope

In Essay V, I introduced the concept of the mini-founder: an individual responsible for a bounded economic outcome, equipped with the authority and resources necessary to pursue it.

The scope of such a role is determined partly by the amount of production that an individual can responsibly direct.

Historically, investigating a commercially meaningful opportunity might have required several specialists and the coordination costs associated with their involvement. AI may allow certain initiatives to be pursued with fewer such dependencies.

An engineer, designer, product manager, or domain expert may be capable of conducting initial discovery, developing a prototype, instrumenting the relevant behavior, and validating an intervention with a substantially smaller support structure.

The occupational origin of the individual is not the fundamental distinction.

The distinction is the economic scope of the individual’s responsibility.

| Production model | Individual responsibility | Principal constraint |
| --- | --- | --- |
| Specialized production | Execution within a defined role | Access to complementary specialists |
| AI-assisted production | Direction and acceleration of specified work | Delegation and assurance |
| Outcome-driven production | Discovery, execution, and evaluation of a bounded economic objective | Judgment, evidence, and accountable authority |

Complex initiatives will continue to require complementary expertise and collaboration. Nevertheless, the minimum viable organizational unit required to investigate certain economic opportunities may become smaller.

A contributor capable of directing a larger scope of activity may pursue opportunities that would otherwise remain uninvestigated.

They may also identify invalid assumptions before an organization commits substantial resources to an initiative.

This is a different interpretation of the 100x contributor.

The individual need not produce the output of one hundred ordinary engineers.

Rather, the individual may be capable of directing productive resources toward outcomes whose economic consequences are disproportionately large.

The magnitude is not an intrinsic characteristic of the person.

It is a property of the interaction between that person’s capabilities, the opportunities available to them, and the productive capacity they can direct.

---

## 8. Individual contribution as organizational leverage

The amplification of exceptional talent need not occur exclusively through the individual’s own production.

Consider an engineer who establishes a reusable verification system that reduces the cost of assuring every subsequent change.

Or a designer who codifies an interface system through which other contributors can produce reliable and consistent experiences.

Or a product manager who develops an experimentation process that improves the quality of decisions across an entire product organization.

Each contributes to the productive capacity of other individuals.

Their economic contribution is distributed across subsequent work, much of which they may never personally execute.

This connects directly to the conception of productive capital introduced in Essay IV.

Investments in reusable assurance, knowledge, and decision-making infrastructure can generate returns across many future initiatives.

There is an apparent paradox.

An exceptional individual can generate substantial economic value by reducing the degree to which the organization depends on exceptional individuals.

This creates a distinction between concentrated contribution and concentrated dependency.

The former may be economically desirable.

The latter can introduce considerable organizational risk.

An organization that depends on a small number of individuals to understand essential systems, authorize important decisions, or maintain critical customer relationships may be extremely vulnerable to their departure.

The objective should not be to maximize individual indispensability.

It should be to establish organizational mechanisms through which valuable individual contributions can compound and persist beyond the individuals who originated them.

---

## 9. The organizational conditions for amplification

Individual economic contribution is not determined by the individual in isolation.

An exceptional contributor operating within a system of prolonged approval cycles, rigid functional boundaries, restricted access to customer evidence, and narrowly defined responsibilities may be unable to exercise their capabilities meaningfully.

An AI-enabled production system may therefore encounter a different kind of constraint.

The constraint is not necessarily the technical capacity of the contributor.

It may be the extent to which the organization permits that capacity to be directed toward valuable ends.

This is why the architecture of the organization becomes a complement to the capabilities of its individuals.

An individual entrusted with a bounded economic objective requires appropriate access to evidence, a defined budget, meaningful decision authority, and proportionate assurance requirements.

Greater individual leverage requires governance proportionate to the economic consequences of the work, including mechanisms for challenging decisions, preserving institutional knowledge, and intervening when necessary.

Different organizational arrangements may therefore produce substantially different capability-amplification effects, even when they employ equally capable individuals using equivalent AI systems.

The distribution of contribution is partly an outcome of organizational design.

---

## 10. Implications for the labor market

If certain individuals become capable of directing a substantially larger share of an organization’s economically consequential activity, the implications extend beyond the organization of engineering teams.

For some forms of work, the increased substitutability of execution capabilities may reduce the premium associated with performing them.

For other forms of work, the cost of losing an individual capable of directing highly valuable activity may increase.

These forces can operate within the same organization.

Aggregate labor demand and individual contribution are separate questions. Lower production costs may expand demand, while layoffs alone cannot establish that contribution has become more concentrated.

Nevertheless, an individual who has repeatedly demonstrated the ability to generate substantial, measurable, and difficult-to-substitute economic outcomes may possess increased bargaining power.

The organization may seek to secure access to that individual’s capabilities, while the individual may seek to capture a larger share of their economic contribution and obtain protection from abrupt termination.

These incentives already exist in professional athletics and other labor markets characterized by differentiated talent.

Software organizations face a more difficult attribution problem. Their outcomes are often produced collectively and depend on complementary assets and organizational conditions.

But where contribution becomes sufficiently observable, portable, and difficult to replace, the conventional employment relationship may evolve.

The economic consequences of that evolution are the subject of Essay VIII.

---

## 11. Predictions for the next five years

If the economic mechanisms described in this essay are directionally correct, I would expect several developments.

First, AI will reduce differences in the ability of individuals to perform increasingly standardized technical, analytical, and creative tasks.

Second, organizations that combine abundant execution with outcome-level autonomy may experience greater differences in economic contribution among individuals than organizations in which work remains narrowly specified.

Third, the identity of exceptional contributors will change. Individuals whose judgment was previously constrained by occupational specialization may become capable of directing substantially more valuable activity.

Fourth, selected product domains will increasingly be owned by smaller groups of highly leveraged contributors operating through shared production and assurance infrastructure.

Fifth, an increasing proportion of high-value individual contribution will involve the creation of systems that amplify the productive capacity of other contributors rather than the direct production of software.

Finally, organizations that can credibly identify difficult-to-substitute individual contribution may develop more differentiated approaches to talent acquisition, compensation, and retention.

These predictions remain conditional.

AI may democratize economically consequential judgment as rapidly as it democratizes execution.

Organizational constraints may remain more significant than individual production constraints.

Some forms of economic value may continue to require large, tightly coordinated teams.

And apparent differences in individual contribution may be attributable to unequal access to opportunities rather than differences in judgment or effective amplification.

The relevant empirical question is whether, after accounting for those conditions, AI-enabled organizations exhibit a change in the distribution of economic contribution rather than merely an increase in aggregate productivity.

---

## 12. From theory to practice

The implications of this essay can begin to be investigated without restructuring an organization or implementing a new performance evaluation system.

The objective of an initial experiment is to establish whether an individual can direct a greater scope of productive activity toward a measurable economic outcome when equipped with existing AI tooling and appropriate decision authority.

It is not to establish whether that individual is a 10x or 100x contributor.

That would require considerably more evidence.

### An individual leverage experiment

Select one recurring, low-risk workflow or customer problem whose outcome can be observed within the period of the experiment.

Prefer a problem for which the contributor has access to the necessary evidence and can implement a reversible intervention using existing permissions.

An internal workflow that consumes recurring human time is a useful starting point.

The experiment might be conducted by a single engineer, product manager, designer, or domain expert, with an illustrative incremental budget of 12 human hours and $50 of approved tooling for the full intervention.

Select a workflow frequent enough to observe within one or two weeks. Use historical records for the baseline. Move through the steps as soon as the evidence permits. At the first review, check both the scope of responsibility exercised and the aggregate effect on the team. If volume is too low for a credible comparison, retain the observations and defer the estimate.

**Step 1 — Establish the baseline and the existing scope of responsibility.**

Document how the workflow currently operates, who performs it, which dependencies are involved, and how much human effort is required.

Measure average handling time per successful completion, alongside guardrails such as the error rate and downstream rework.

If available, identify a recent comparable task delivered through the conventional, specification-driven workflow. Record its lead time, human effort, assistance from other contributors, and observed outcome, without assuming it is an equivalent causal comparison.

Agree on a minimum improvement that would justify further investment.

**Step 2 — Expand the scope of investigation.**

Instead of prescribing a feature, give the contributor a bounded objective and the discretion to investigate alternative interventions.

Use AI to examine the evidence, develop competing hypotheses, explore implementation options, and determine whether the identified problem can be solved more effectively through automation, process changes, or the removal of unnecessary work.

Select the smallest credible, reversible intervention.

Record the decisions made, the resources required, the alternatives rejected, and the additional capabilities the contributor was able to exercise without unnecessary handoffs.

**Step 3 — Execute with proportionate assurance.**

Implement the intervention within existing security, review, testing, and release requirements.

Capture the full human effort involved, including work performed by reviewers and other contributors, rather than recording only the time spent by the outcome owner.

Where feasible, retain a comparison group or use a phased rollout.

Where this is impractical, collect comparable before-and-after observations and record changes in volume, case complexity, or other conditions that could confound the result.

**Step 4 — Evaluate individual leverage and aggregate benefit.**

Measure the change in the workflow and determine whether the intervention reduced total human effort without weakening the guardrails.

For a time-saving intervention:

$$
H_{\mathrm{net}}=N(t_0-t_1)-H_{\mathrm{change}}
$$

Where:

- `H_net` represents estimated net human hours saved during the observation period after accounting for the one-time effort of introducing the change.
- `N` represents the number of comparable successful completions during the post-intervention observation period.
- `t_0` represents baseline average human hours per successful completion.
- `t_1` represents average human hours per successful completion after the intervention. Include verification and rework in both averages.
- `t_0 − t_1` represents estimated human hours saved per successful completion.
- `H_change` represents one-time human hours spent on discovery, implementation, review, and rollout across the team. Exclude recurring effort already counted in the averages.

Use arithmetic means for this calculation.

Consider a workflow with the following hypothetical observations:

| Metric | Baseline | Following intervention |
| --- | ---: | ---: |
| Average human time per successful completion | 20 minutes | 12 minutes |
| Human effort per completion | — | 40% reduction |
| Successful completions during the seven-day observation period | — | 120 |
| Gross human hours saved | — | 16 |
| One-time human hours invested | — | 10 |
| Net human hours saved | — | 6 |

At eight minutes saved per successful completion, the ten-hour intervention recovers its initial human effort at 75 completions. At 120 completions, the estimated net saving is six hours, provided the work remains comparable and the guardrails hold. These numbers describe the team’s use of time. They cannot establish the originating contributor’s independent share of the gain.

Additional tooling and infrastructure costs must be considered separately. Time saved does not necessarily represent a reduction in cash expenditure; its value depends on how the released capacity is utilized.

The experiment should also record whether the contributor completed a larger scope of economically relevant work, reduced unnecessary dependencies, and created reusable capabilities that could benefit others.

Those observations distinguish an experiment in individual leverage from one concerned exclusively with automating an existing task.

| Decision | Illustrative criteria |
| --- | --- |
| Expand | At least a 20% reduction in handling time, no deterioration in the error-rate or rework guardrails, and positive net benefit after relevant costs |
| Revise | Promising improvement, but uncertain attribution, insufficient observations, or identifiable costs offsetting the benefit |
| Stop | No meaningful improvement, a breached guardrail, or expected benefits insufficient to justify further investment |

Agree on the actual thresholds before beginning.

A single experiment cannot distinguish the independent effects of AI, individual capability, increased autonomy, and the specific opportunity under investigation.

A small team can extend the exercise by comparing similarly scoped problems under a specification-driven workflow and an outcome-owned workflow, keeping tooling, time budgets, and assurance requirements comparable. Rotating the working models across contributors in subsequent cycles can help reduce the influence of differences in task assignment and prior experience.

The objective is not to rank individuals on the basis of a short observation period.

It is to establish which mechanisms allow existing human capabilities to generate greater, sustainable economic value.

---

## Conclusion

Technological progress does not merely increase the productivity of human beings.

It also changes which human capabilities are economically consequential.

Artificial intelligence may make capabilities that previously differentiated individuals widely accessible.

At the same time, it may expand the economic scope of individuals capable of selecting valuable opportunities, directing productive resources, establishing assurance, and interpreting evidence.

These effects need not be contradictory.

The distribution of execution capability can become less concentrated while the distribution of economic contribution becomes more concentrated.

Yet greater concentration is neither inevitable nor necessarily economically desirable.

The preceding essays established that execution is becoming more abundant, that trustworthy production requires complementary assurance, and that individuals may increasingly own economically meaningful outcomes.

This essay introduces the possibility that those individuals will benefit from that environment to substantially different degrees.

**When execution becomes abundant, the distribution of economic value may increasingly depend on the distribution of effective judgment.**

If the contribution of certain individuals becomes sufficiently large, observable, and difficult to substitute, the economics of employing those individuals may change as well.

---

### Further reading

- Sherwin Rosen, [*The Economics of Superstars*](https://people.stern.nyu.edu/wgreene/entertainmentandmedia/rosensuperstars.pdf) (1981). American Economic Review, 71(5), 845–858.
- Ernest H. O’Boyle Jr. and Herman Aguinis, [*The Best and the Rest: Revisiting the Norm of Normality of Individual Performance*](https://doi.org/10.1111/j.1744-6570.2011.01239.x) (2012). Personnel Psychology, 65(1), 79–119.
- James W. Beck, Adam S. Beatty, and Paul R. Sackett, [*On the Distribution of Job Performance: The Role of Measurement Characteristics in Observed Departures from Normality*](https://doi.org/10.1111/peps.12060) (2014). Personnel Psychology.
- Erik Brynjolfsson, Danielle Li, and Lindsey Raymond, [*Generative AI at Work*](https://doi.org/10.1093/qje/qjae044) (2025). Quarterly Journal of Economics, 140(2), 889–942.
- Joel Becker et al., [*Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity*](https://arxiv.org/abs/2507.09089) (2025).
- Fabrizio Dell’Acqua et al., [*Navigating the Jagged Technological Frontier*](https://doi.org/10.1287/orsc.2025.21838) (2026). Organization Science.
- METR, [*We Are Changing Our Developer Productivity Experiment Design*](https://metr.org/blog/2026-02-24-uplift-update/) (2026).

---

### About the cover

**Plate VII — The Amplification of Contribution.** Mechanical leverage apparatus.

A common mechanical input passes through several lever configurations, producing different degrees of displacement.

The apparatus illustrates how access to the same execution technology can produce substantially different economic outcomes depending on individual judgment, expertise, opportunity, and leverage.

**Red accent:** the greatest amplified displacement, representing disproportionate economic contribution.

---

*This essay is part of The Economics of AI-Native Execution, an ongoing inquiry into the relationship between intelligence, production, and economic value.*

### Empirical evidence

Appendix A — Evidence from Industry collects the case studies, counterevidence, and open questions behind the ten essays in The Economics of AI-Native Execution.

*Previous: [Measuring Engineering in the AI Era](06-measuring-engineering-in-the-ai-era.md).*

*Next: [Why Engineers Will Negotiate Like Professional Athletes](08-why-engineers-will-negotiate-like-professional-athletes.md).*

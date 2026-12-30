# From AI-Assisted to AI-Native

*The Organizational Architecture of Abundant Execution*

![Belt-driven machines share an overhead shaft on the left, while individual motors power machines on the right.](../brand/covers/plate-09.webp)

**The Economics of AI-Native Execution — Part III: The AI-Native Enterprise (Essay IX)**

---

Toward the end of the nineteenth century, industrial electricity introduced an opportunity to reconsider the design of the factory.

Before electrification, many manufacturing plants obtained mechanical power from a central source. Its motion was distributed throughout the plant by rotating shafts, pulleys, and belts. The arrangement of machinery was intimately connected to the arrangement of the apparatus that powered it.

Early electrification did not necessarily eliminate that architecture.

A factory could replace its steam engine with an electric motor while retaining much of the mechanical transmission system that connected one power source to its machinery.

The source of productive capacity had changed.

The organization of production had not.

As economic historian Warren D. Devine Jr. documented in [*From Shafts to Wires*](https://www.cambridge.org/core/journals/journal-of-economic-history/article/abs/from-shafts-to-wires-historical-perspective-on-electrification/500078D9B4764BA1109A7967437CF226), the eventual adoption of individually driven machinery offered benefits extending beyond the efficiency of the power source itself. Machines could increasingly be positioned according to the requirements of production rather than the geometry of mechanical power distribution.

Paul David subsequently examined this history in [*The Dynamo and the Computer*](https://econpapers.repec.org/article/aeaaecrev/v_3a80_3ay_3a1990_3ai_3a2_3ap_3a355-61.htm), using the diffusion of electricity to illuminate the difficulty of realizing the economic potential of major technological innovations.

The distinction is instructive.

One factory adopted a new technology.

Another reconsidered which elements of its existing architecture remained economically necessary in the presence of that technology.

Artificial intelligence presents a corresponding opportunity in software development.

The preceding eight essays examined the declining cost of execution, the changing requirements of trustworthy production, the emergence of outcome-oriented individual responsibility, and the economic consequences of differences in human contribution.

The remaining question is organizational.

If those changes are directionally correct, what kind of production system should an organization construct around them?

**The transition from AI-assisted to AI-native is not primarily a transition in tooling. It is a transition in the architecture through which productive capacity is converted into economic value.**

---

## 1. The distinction between assistance and transformation

Consider an engineering organization that adopts AI coding assistants.

Its engineers use them to implement features, generate tests, investigate defects, and review changes.

The organization may realize considerable improvements in implementation efficiency.

Nevertheless, its planning process remains unchanged. Its work continues to move between functional roles through the same series of handoffs. Its release process follows the same cadence. Its evaluation system continues to reward the same observable activities.

The capabilities available at each stage of production have changed.

The relationships between those stages have not.

There is nothing inherently objectionable about this arrangement. Introducing useful tools into an existing process is often the lowest-risk way to begin extracting value from a new technology.

But it represents a particular form of adoption.

An AI-assisted organization uses artificial intelligence to improve the execution of work within an operating model whose underlying assumptions remain substantially intact.

An AI-native organization deliberately reconsiders those assumptions, redesigning the allocation of work, decision authority, assurance, information, and feedback around the productive capabilities available to humans and AI systems together.

These are analytical distinctions, rather than discrete categories into which every organization can be unambiguously placed.

A company may operate an AI-native process in one area while retaining conventional arrangements in another. It may use AI extensively in a particular workflow without having redesigned that workflow.

Nor does the distinction imply that an AI-native organization must automate every activity.

Where a deterministic program, a conventional process, or an experienced human provides the more effective alternative, an AI-native organization should be capable of choosing it.

The relevant characteristic is not the proportion of work performed by AI.

It is the extent to which the organization can deliberately allocate its available productive resources in pursuit of an economic objective.

## 2. The legacy architecture of software production

Many of the familiar arrangements of software development reflect a historical environment in which implementation capacity was relatively scarce.

Organizations needed mechanisms for allocating specialist engineering time among competing requests.

Requirements were elaborated before scarce implementation resources were committed. Work was grouped into batches so that teams could plan their capacity. Functional specialists coordinated with one another because the capabilities required to deliver an outcome were distributed across several individuals or departments.

Those arrangements were often economically rational.

In particular, specialization enabled substantial gains in technical depth, professional expertise, and the productive use of complementary skills.

But some of its associated coordination mechanisms also acquired costs.

Consider the following stylized process.

A product manager identifies a customer problem and translates it into requirements. A designer develops an interaction. An engineer implements it. A reviewer assesses the implementation. A release process makes it available to customers. A subsequent analysis determines whether the initiative produced the intended effect.

Each stage may be performed competently.

Yet the economic performance of the system depends on the interactions between them.

A question encountered during implementation can return the work to product or design. A delayed review can postpone release. A missing instrumentation event can postpone the acquisition of evidence until another release occurs.

These delays may be rational when they protect consequential decisions or allow necessary expertise to be applied.

Others persist because they were designed around earlier constraints.

Artificial intelligence creates an opportunity to distinguish the two.

An engineer may be capable of investigating several product alternatives before a formal specification is completed. A product manager may be capable of creating an instrumented prototype rather than communicating every design intention through a written requirement. A designer may be capable of validating a functional interaction without depending on a complete engineering handoff.

As Essay V argued, the convergence of these capabilities can originate in any of the professional disciplines involved.

The organizational question is whether the operating model permits the resulting capabilities to be exercised productively.

If a contributor can originate, implement, and validate a bounded intervention but the organization still requires separate approval at every historical functional boundary, much of the potential value of that new capability remains unrealized.

Conversely, removing boundaries without providing adequate information, authority, or assurance can create avoidable errors and new coordination failures.

The objective is not to eliminate specialization.

It is to eliminate dependencies that no longer provide sufficient economic value relative to their cost.

![AI assistance speeds implementation within existing handoffs. An AI-native workflow gives an outcome owner responsibility through verified release and uses observed evidence to reassess the objective.](images/essay-09/figure-01.webp)

*Figure 1 — Two architectures of production. In the AI-assisted arrangement, implementation accelerates inside the existing sequence of work and handoffs. In the AI-native arrangement, bounded outcome ownership, shared capabilities, assurance, and evidence form a closed loop. The diagrams are conceptual rather than prescriptions for every organization.*

## 3. The difference between local and systemic productivity

An organization can become more productive at a particular activity without becoming proportionately more effective at achieving its goals.

This distinction was introduced in Essays III and VI.

Consider a team capable of producing twenty independently reviewable changes per week but capable of reviewing, releasing, and supporting only ten.

Increasing the rate of change generation may have little effect on delivery throughput. It may instead increase the amount of work awaiting review.

The economic problem has moved.

The organization might respond by acquiring additional implementation capacity, because implementation is the activity for which it now observes the most dramatic productivity gains.

Yet additional investment in that activity may have limited marginal value while the binding constraint remains elsewhere.

This is one of the reasons that conventional measurements of AI adoption are insufficient.

An increasing proportion of AI-generated code may indicate that a technology is being used.

It does not establish that the organization is delivering economically valuable outcomes more effectively.

Consider the broader consequences of the accelerated production of candidates for release.

More potential changes require decisions about priority. More implementation alternatives require selection. More generated code may require verification. More experiments require instrumentation and interpretation. More product capabilities require maintenance, support, and consideration of their interactions with existing capabilities.

Some of these costs can themselves be reduced through AI.

Others cannot be reduced without modifying the architecture of the production system.

In steady conditions, [Little’s Law](https://doi.org/10.1287/opre.9.3.383) relates the average amount of work in a system to its rate of flow and the average time spent within it. If the rate at which the system completes work does not increase, accumulating more work in progress is not a mechanism for reducing the time that work spends there.

The principle has an important operational implication.

A team should not respond to increased execution capacity by starting an unrestricted number of initiatives.

It should protect the flow of the work most likely to advance its economic objectives.

This does not imply that parallelism is undesirable. AI can make independent investigations and isolated implementation tasks economical to execute concurrently.

The distinction is between productive parallelism within an intentionally bounded system and increased inventory at a constrained stage.

An organization capable of generating twenty alternatives does not necessarily benefit from creating twenty commitments.

## 4. The complementarity between AI and organizational capability

The economic return on a technological capability depends, in part, on the capabilities with which it is combined.

A team with reliable integration tests, accessible product context, well-understood deployment procedures, and observable customer outcomes can use AI-generated implementations differently from a team in which each of those capabilities is absent.

The same model may be available to both teams.

The economically usable capacity of the two systems may differ substantially.

This is a form of technological complementarity.

Economists Erik Brynjolfsson, Daniel Rock, and Chad Syverson examined the relationship between general-purpose technologies and complementary intangible investments in [*The Productivity J-Curve*](https://www.nber.org/papers/w25148). Their account emphasizes that new processes, skills, and organizational arrangements may be necessary to realize economic benefits that are not immediately visible when a technology is introduced.

Software production offers a useful setting in which to examine the idea.

Consider two interventions:

- The introduction of AI-assisted execution.
- The improvement of the operating practices through which software is selected, produced, and evaluated.

Their combined effect need not equal the sum of their separately observed effects.

An illustrative model can represent this interaction using the mean elapsed time required to deliver comparable, verified work to an intended audience:

$$
\Gamma=(T_{10}-T_{11})-(T_{00}-T_{01})
$$

Where:

- `T` represents mean elapsed delivery time for comparable, verified work. The first subscript indicates existing (0) or improved (1) operating practices. The second indicates whether the AI intervention is absent (0) or present (1).
- `T_{00}` represents mean delivery time under existing practices without the AI intervention.
- `T_{01}` represents mean delivery time under existing practices with the AI intervention.
- `T_{10}` represents mean delivery time under improved practices without the AI intervention.
- `T_{11}` represents mean delivery time under improved practices with the AI intervention.
- `T_{10} − T_{11}` represents the reduction in mean delivery time associated with AI under improved practices.
- `T_{00} − T_{01}` represents the corresponding reduction under existing practices.
- `Γ` represents the difference between those reductions, measured in the same units of time. A positive value means the observed time saving associated with AI is larger under improved practices.

Consider the following hypothetical observations:

| Operating practices | Without the AI intervention | With the AI intervention |
| --- | ---: | ---: |
| Existing practices | 12 days | 10 days |
| Improved practices | 8 days | 4 days |

Under the existing practices, the AI intervention is associated with a reduction of two days.

Under the improved practices, it is associated with a reduction of four days.

The modeled interaction is therefore an additional reduction of two days, beyond the reduction associated with AI under the existing practices.

![Hypothetical mean delivery time falls from 12 to 10 days with AI under existing practices and from 8 to 4 days under improved practices. The descriptive difference is two days.](images/essay-09/figure-02.webp)

*Figure 2 — The complementarity of technology and practice. In this hypothetical example, the reduction associated with AI is larger when the operating practices have been improved. The additional two-day reduction is an interaction on an additive time scale, not an estimate of an industry-wide effect.*

A positive interaction in this simplified comparison would be consistent with the proposition that the operating practices increase the usefulness of AI.

A zero interaction would indicate that the reductions are additive on the chosen measurement scale. A negative interaction would suggest that the combined reductions are smaller than that additive comparison would imply.

The interpretation depends on the outcome, the scale on which it is measured, and the comparability of the observations.

Without an appropriate experimental design, the expression is a descriptive contrast rather than a causal estimate. Differences in the complexity of work, the composition of the team, learning over time, and changes in underlying demand may affect the result.

An organization should not infer that a particular combination of practices and technology produces complementary gains merely because its most recent projects were completed more quickly.

Nor should it remove useful AI tools from productive work simply to complete an experimental matrix.

The analytical objective is to distinguish improvements attributable to better operating practices, improvements associated with AI, and improvements potentially enabled by their interaction.

This distinction has implications for the sequence of organizational investment.

## 5. World-class practices before, alongside, and through AI

The sequence through which an organization becomes AI-native matters.

One approach is to introduce AI at scale and subsequently address the limitations exposed by its adoption.

Another is to improve the underlying production system while introducing progressively more capable forms of AI-assisted execution.

The second approach does not require an organization to achieve an ideal state before beginning.

It requires the organization to distinguish between the mechanisms through which it expects to improve.

Consider three overlapping phases.

**Establish the baseline.**

Determine how work currently progresses from prioritization to delivery and initial validation. Identify the economically consequential outcomes, the constraints governing production, and the measures that must not deteriorate in pursuit of speed.

A baseline provides information about where the next investment is likely to create value. It also provides a reference against which subsequent improvements can be assessed.

**Strengthen the fundamentals.**

Reduce unnecessary work in progress. Make economic objectives explicit. Improve experimentation, release reliability, observability, access to relevant context, and the decision-making processes through which work advances.

Many of these investments are economically valuable irrespective of AI.

They also increase the likelihood that additional execution capacity can be converted into usable results.

**Redesign the system around the new capabilities.**

Introduce bounded delegation to AI systems, incorporate automated evidence into the production process, reconsider unnecessary functional handoffs, and provide outcome owners with the information and authority required to direct the expanded capacity.

These phases need not occur in succession across the entire organization.

A team may begin observing its existing process on Monday and identify a reversible AI-native improvement by Friday. Another team may require months of foundational investment before a particular form of delegation becomes economically reasonable.

The important distinction is that the gains from each intervention should be examined rather than attributed indiscriminately to AI.

The [2025 DORA research on AI-assisted software development](https://dora.dev/research/2025/dora-report/) offers a contemporary perspective consistent with the broader principle that technological adoption interacts with an organization’s existing capabilities.

That evidence does not establish that every organizational redesign will succeed.

It reinforces the importance of investigating the production system within which a tool is deployed.

The same discipline applies to the possibility that AI provides little benefit for a particular class of work.

A randomized study of experienced open-source developers working in mature repositories during early 2025 found that the AI tools available to them in that setting increased completion time. The authors subsequently [described methodological challenges in measuring later tools](https://metr.org/blog/2026-02-24-uplift-update/), including changes in who was willing to work without AI.

The appropriate response to such results is neither technological pessimism nor a presumption that every future workflow will improve.

It is to recognize that the value of a productive capability cannot be inferred independently of its context.

## 6. From specified tasks to operational contracts

One of the most consequential differences between conventional and AI-native production may concern the unit of work.

Traditional software development frequently begins with a specified implementation.

A ticket identifies a feature, defect, or technical requirement. A contributor receives the work, completes the implementation, and determines whether it satisfies the specified acceptance criteria.

This remains an appropriate arrangement for many activities.

But when a contributor or an agentic system can investigate competing alternatives, produce implementations economically, and evaluate their consequences, specifying the implementation in advance may unnecessarily limit the range of useful work.

The higher-level unit of responsibility becomes a bounded outcome.

An AI-native operating model nevertheless requires a clear mechanism for constraining the activity undertaken in pursuit of that outcome.

Consider the difference between two instructions.

The first asks an agent to implement a new onboarding screen.

The second identifies a particular point of onboarding abandonment, defines the population and measurement of interest, establishes what the agent may inspect or change, specifies the evidence it must produce, and identifies the person responsible for deciding whether an intervention should be released.

The second instruction provides greater discretion concerning the means of achieving the objective while imposing more explicit boundaries on the activity.

The corresponding artifact might be called an operational contract.

It is not an employment agreement or a legal instrument. It is a compact record of the objective, delegated decision space, evidence requirements, and accountability associated with a unit of productive work.

| Element | Function |
| --- | --- |
| Economic objective | Defines the problem or outcome worth influencing. |
| Outcome measure and baseline | Defines what evidence would indicate meaningful progress. |
| Owner and decision rights | Identifies the accountable human and the decisions they may delegate. |
| Scope and resource limits | Specifies permissible systems, data, actions, time, and spending. |
| Risk classification and guardrails | Defines prohibited actions and when additional assurance is required. |
| Verification and release criteria | Defines the acceptance evidence and necessary approvals. |
| Stop and escalation conditions | Defines when an agent or contributor must suspend work and seek a decision. |
| Validation and next decision | Establishes how observed consequences will inform continuation, revision, or termination. |

The work order at the heart of a code supply chain can become an implementation-level realization of such a contract.

A small change may need only a few lines of structured context. A high-consequence initiative may require extensive specification, independent review, regulatory approval, and a deliberately staged deployment.

The documentation should be proportionate to the risk and uncertainty of the activity.

The objective is not to create a more sophisticated bureaucracy around every minor change.

It is to provide the minimum sufficiently explicit context through which productive capacity can be delegated without transferring responsibility away from the human organization.

![A human owner sets scope and decision rights. Contributors and AI systems escalate exceptions, verify releases and return evidence for a human decision to continue, revise or stop.](images/essay-09/figure-03.webp)

*Figure 3 — The architecture of bounded delegation. A human owner establishes the objective, permissible decision space, and evidence requirements. Execution occurs within those boundaries. Assurance and escalation mechanisms constrain the activity; observed evidence informs the next human decision.*

This principle distinguishes delegated execution from delegated accountability.

An agent may be capable of operating through several iterations without continuous instruction.

That does not make the agent the party responsible for the economic, security, or customer consequences of its actions.

The human organization remains responsible for deciding which forms of autonomy it is prepared to authorize and under what circumstances.

## 7. The operational infrastructure of autonomy

An organization cannot efficiently delegate a responsibility for which the necessary context and capabilities remain inaccessible.

An agent investigating an engineering problem may need to understand the repository, the system architecture, previous incidents, accepted implementation patterns, and the meaning of available telemetry.

A contributor assessing a product opportunity may need customer evidence, experiment definitions, business constraints, historical decisions, and the mechanisms through which an intervention can be evaluated.

If each task requires someone to reconstruct that context manually, the cost of delegation may become substantial.

An important form of organizational capital therefore consists of the reusable infrastructure through which productive capacity can be exercised.

This infrastructure has several components.

**Accessible organizational context.** Product definitions, system documentation, decision records, and relevant customer evidence should be discoverable and maintainable within appropriate access boundaries. The objective is not to place all organizational information into a model’s context indiscriminately; it is to make authorized, relevant information available when it is needed.

**Executable production capabilities.** Reproducible development environments, predictable interfaces, approved tooling, and isolated execution environments reduce the effort required to initiate and verify work.

**Executable assurance.** Tests, policy checks, risk classification, access controls, and deployment constraints should increasingly be implemented in the systems that govern work, where those rules can be expressed reliably and enforced outside the model. A textual instruction not to perform a prohibited action is not equivalent to a permission boundary that prevents the action.

**Observable consequences.** Instrumentation, traceable decisions, and outcome evidence enable the organization to determine what actually happened rather than relying entirely on the assertions of the system that performed the work.

**Resource controls.** Delegated tasks require appropriate limits on spending, compute, external actions, concurrency, and the accumulation of changes. An inexpensive individual operation does not imply an inexpensive unbounded process.

The architecture described in Essay III is relevant here.

A reliable code supply chain makes it possible to allocate additional generation capacity without requiring a proportionate increase in manual intervention at every subsequent stage.

But such infrastructure becomes organizationally valuable only if it can be used consistently by the people and systems responsible for outcomes.

The platform should reduce the cost of coordination rather than introduce a new dependency through which every small decision must pass.

The resulting inversion is subtle.

In a conventional organization, repeated human coordination often compensates for limitations in the infrastructure.

In an AI-native organization, investments in reusable context, tools, and assurance should make a larger portion of coordination systematic.

At Eve, a background agent can record a lesson from a completed task in a version-controlled instruction file. A correction that once depended on the availability of a particular engineer can become available to every subsequent contributor. Someone must still decide when the instruction has become obsolete.

Human attention can then be directed toward ambiguous, consequential, or economically important decisions.

## 8. The changing function of organizational coordination

As execution becomes more abundant, coordination does not become irrelevant.

Its economic function changes.

Consider a recurring meeting in which several participants report the status of work completed during the preceding period.

Some of its function is informational. The participants need to know what has occurred, which dependencies are unresolved, and where decisions are required.

Where the relevant evidence can be collected and made accessible reliably, the cost of distributing that information can decline.

The meeting may no longer need to devote the same amount of human attention to the transmission of status.

It can instead concentrate on decisions: whether an experiment justifies further investment, whether a particular risk warrants intervention, or whether scarce assurance capacity should be redirected.

The same principle applies to planning and approval processes.

A roadmap can cease to function primarily as a schedule of scarce implementation capacity and increasingly become a record of hypotheses concerning economic opportunities.

It still requires prioritization.

In fact, prioritization may become more important as more opportunities become technically feasible.

The difference is that commitments should increasingly be sized according to the evidence required to resolve uncertainty and the resources required to obtain that evidence.

This changes the function of an engineering manager as well.

Rather than primarily distributing implementation tasks and monitoring their completion, an engineering manager may devote a larger share of attention to identifying systemic constraints, improving assurance capacity, clarifying decision rights, and creating the conditions under which contributors can exercise productive judgment.

Product and design leadership undergo corresponding changes.

They continue to provide distinctive expertise and judgment. Their economic function is not exhausted by producing requirements and visual artifacts for subsequent implementation.

A productive operating model makes it possible for these disciplines to collaborate around outcomes rather than requiring every economically relevant decision to conform to a historical sequence of professional artifacts.

There is no necessary implication that management layers or specialist roles should disappear.

The economic value of a coordination mechanism depends on the cost it imposes and the information, alignment, assurance, or decisions it provides.

In some settings, AI may increase the need for independent judgment, domain expertise, or cross-functional coordination.

Linear’s account of code review illustrates a change in decision rights. Engineers increasingly found themselves reviewing implementations produced by agents. The company subsequently gave authors the discretion to approve eligible changes after an initial agent review, while retaining mandatory independent review in sensitive areas. Monthly requests for human review per author fell from 85 in June to 54 in October 2026. Measuring the time and risk associated with the remaining reviews would help establish the economic consequence of that change.

The relevant question is which forms of coordination improve the conversion of productive capacity into trustworthy economic results.

## 9. The limits of the factory analogy

The history of electrification offers an instructive analogy, but software development is not industrial manufacturing in the conventional sense.

A factory producing a standardized component can often define the physical characteristics of an acceptable unit in considerable detail before production begins.

Software development frequently concerns the discovery of what should be produced in the first place.

The economically important uncertainty may concern customer behavior, the relationship between system capabilities and commercial outcomes, or the consequences of an intervention that have not yet been observed.

A reliable production process does not eliminate that uncertainty.

It makes it possible to investigate it more economically.

AI introduces additional differences.

Its outputs can vary. Its apparent competence can exceed its actual reliability. It may generate plausible evidence that does not establish the validity of a conclusion. Its behavior may change when the model, context, tools, or environment change.

For these reasons, the operating architecture of an AI-native organization should not assume that all intellectual activity can be converted into deterministic, independently operating machinery.

The individually driven machine in the electrification analogy represents an expanded local capability.

It does not represent a fully autonomous organization.

The objective is to establish a controlled system in which the cost of exploring and executing alternatives declines without a corresponding loss of accountability, trust, or economic discipline.

In particular, an organization should be cautious about interpreting reduced coordination overhead as evidence that all of the activities formerly performed through that coordination were unnecessary.

Some of those activities protected against risks not readily visible in short-term measurements.

Others enabled difficult knowledge to be transferred among people.

The appropriate test is not whether an organizational practice predates AI.

It is whether the practice continues to generate sufficient economic value under the new conditions.

## 10. Predictions for the next five years

If the mechanisms described in this essay are directionally correct, I would expect several developments.

First, the variance in the economic returns realized from AI may increasingly reflect differences in organizational systems, rather than merely differences in access to models. Teams using similar technologies may experience substantially different outcomes because their context, assurance, decision rights, and feedback mechanisms differ.

Second, the adoption of agentic systems may accelerate the development of shared organizational infrastructure. Repository conventions, approved execution environments, product context, automated evaluations, policy enforcement, and observability may become increasingly important forms of productive capital.

Third, the unit of delegated work may move upward in abstraction for selected activities. Contributors may increasingly receive bounded objectives rather than fully prescribed implementations, while work orders become more explicit about scope, evidence, and resource constraints.

Fourth, a greater share of coordination may occur asynchronously through inspectable evidence and structured decision records. Recurring human coordination may increasingly be reserved for judgment, ambiguity, conflicts between objectives, and consequential decisions.

Fifth, the economic role of management may shift further toward the design and improvement of the productive system itself. Managers may spend less time coordinating individual implementation activities and more time resolving systemic constraints, allocating responsibility, and developing trustworthy execution capacity.

Finally, successful organizational transformation may become more closely associated with disciplined, incremental migration than with announcements of broad AI adoption.

These expectations remain conditional.

The availability of reliable AI capabilities, the economics of the underlying work, the organizational capacity to adapt, and the costs of introducing new controls will all affect the rate and direction of change.

Evidence against this hypothesis would include sustained, comparable improvements in end-to-end economic outcomes from tool adoption alone, with little additional benefit from investments in the surrounding production system.

It would also include evidence that the additional coordination, assurance, and maintenance required by redesigned workflows consistently outweighs the benefits they generate.

The relevant empirical question is whether organizational architecture materially changes the return on abundant execution.

## 11. From theory to practice

The transition described here need not begin with a company-wide transformation program.

It can begin with one team, one class of work, and one unnecessary dependency in the process through which an outcome is delivered.

The practical experiments in the preceding essays addressed the selection of outcomes, trustworthy production, individual leverage, and the measurement and distribution of economic contribution.

The objective of this exercise is different.

It is to test whether changing the coordination architecture around already available AI capability improves the performance of the production system.

### A pilot for one coordination decision

Select a recurring, low-risk class of work for which the team already uses approved AI tooling and for which completed examples are available.

Suitable candidates may include small instrumented product improvements, reversible user-interface changes, or bounded enhancements within an established component. Exclude changes requiring extraordinary security, legal, regulatory, or architectural decisions.

Select the class of work before reviewing prospective results.

The pilot should operate within the authority of an existing team or a manager and a consenting contributor. It should not involve a reorganization, changes to compensation, new production permissions, or removal of required review gates.

Start with two hours of preparation and measurement and existing tools. Use the next three comparable items or ten working days, whichever comes first, for an initial review. Stop earlier if a required safeguard is compromised. Track ordinary delivery effort separately.

A larger comparison is justified only if the initial test identifies a meaningful reduction in delay or effort and preserves required controls. The worked example below illustrates such a follow-up with ten items and ten hours of preparation and measurement. Use actual costs when evaluating your own pilot.

**Step 1 — Map the existing production system.**

Select recent, comparable units of work and reconstruct their progression from the moment they were prioritized until they were available to the intended audience. Use the same start and stop definitions and the same elapsed-time convention for the baseline and pilot.

Measure elapsed delivery time, waiting at handoffs, total human effort across functions, and the time required to obtain the first interpretable outcome signal where one is available.

Record relevant quality measures, including rework, failed changes, incidents, and required approval compliance.

Identify one point at which activity repeatedly waits for information, coordination, or a decision.

The purpose is to identify a candidate systemic constraint, not to identify the least productive individual.

**Step 2 — Redesign one decision boundary.**

Choose one reversible organizational change that addresses the identified constraint.

For example, a team may discover that low-risk improvements spend considerable time waiting for a product specification to be completed before implementation can begin.

With the relevant product and engineering owners’ agreement, substitute a compact operational contract that identifies the economic objective, permissible scope, applicable design standards, acceptance evidence, and escalation conditions.

Authorize the contributor to investigate alternatives within the agreed boundary using the existing AI tools.

Retain the organization’s verification, independent review, release, and monitoring requirements.

Explicitly define which decisions still require product, design, security, or engineering judgment.

Agree on the minimum improvement and the guardrails before the pilot begins.

**Step 3 — Operate the redesigned workflow.**

Process a limited number of comparable work items using the modified arrangement.

Keep the underlying AI tools, risk classification, and ordinary constraints broadly comparable with the baseline. Record changes that materially affect the comparison, including model changes, differences in complexity, and changes in team availability.

Document when contributors can advance work without waiting, when escalation remains necessary, and whether the operational contract provides sufficient context.

Capture evidence of quality, total human effort, and elapsed time. Do not count generated artifacts as delivered outcomes.

If a guardrail is breached, halt or revert the redesigned process as appropriate.

**Step 4 — Evaluate the system-level result.**

Compare the pilot observations with the baseline. Where practical, compare comparable work proceeding through the existing arrangement contemporaneously or alternate the process on subsequent low-risk work.

Consider the following hypothetical results:

| Measurement | Existing AI-assisted process | Redesigned process |
| --- | ---: | ---: |
| Comparable work items delivered | 10 | 10 |
| Mean elapsed delivery time per item | 30 hours | 20 hours |
| Mean non-overlapping handoff waiting time per item | 24 hours | 15 hours |
| Mean total human effort per item | 5.0 hours | 3.5 hours |
| Required approval compliance | 10 of 10 | 10 of 10 |
| Items requiring consequential rework | 1 of 10 | 1 of 10 |

Here, the arithmetic mean elapsed delivery time declines by approximately one-third.

The estimated reduction in total human effort is fifteen hours across the ten redesigned work items. After accounting for the illustrative ten hours of one-time preparation and measurement, the pilot has released approximately five net human hours, before additional tooling costs.

This estimate does not establish a reduction in cash expenditure. The value of the released capacity depends on its subsequent use.

Nor does a sample of ten items establish that safety or quality is unchanged. Continue observing downstream consequences over an appropriate period. The elapsed-time measure does not itself establish customer impact; record the validation latency and observed product evidence separately, using the measurement principles of Essay VI.

The comparison is also not a causal estimate of AI’s contribution. AI was already part of both arrangements.

Rather, it provides preliminary evidence concerning whether the change in operating architecture improves the usefulness of the capabilities already available to the team.

Document the result in a short operating-model decision record:

| Evidence | What to capture |
| --- | --- |
| Economic objective and scope | Bounded class of work, intended outcome, risk tier, and accountable owner. |
| Existing constraint | Observed handoff, wait, or decision dependency and its economic consequence. |
| Architectural change | Decision rights or information flow changed; explicit boundaries and controls retained. |
| System-level effect | Delivery latency, total human effort, validation latency where observable, guardrails, and costs. |
| Residual uncertainty | Comparability of work, sample limitations, follow-up evidence, and remaining constraints. |
| Next decision | Expand cautiously, revise, or stop with a documented rationale. |

For example, expand to another bounded observation period when comparable delivery time improves by at least 20%, total human effort decreases after accounting for relevant recurring and one-time costs, the required controls remain in place, and available quality evidence does not reveal deterioration.

Revise the arrangement if the results are promising but the evidence is too weak, escalation is excessive, or the dependency has simply moved elsewhere.

Stop or roll back when a material guardrail is breached, the change does not justify its costs, or the apparent improvement depends on bypassing necessary coordination.

A team can complete this assessment without changing its organizational chart.

At the first review, identify where the affected work waited before and after the intervention. If the delay merely moved to another person, restore or revise the arrangement. If too few comparable items arrived, leave the decision open and specify the next observation needed.

That is a more useful first step toward an AI-native organization than a mandate to use AI more frequently.

## Conclusion

The widespread availability of artificial intelligence creates a new set of productive possibilities.

It does not automatically create the organizational conditions through which those possibilities become economically valuable.

The history of industrial electrification illustrates the distinction.

A new source of power can be introduced into an existing system without changing the architecture through which production occurs.

The greater opportunity may lie in reconsidering that architecture.

For software organizations, this implies examining which assumptions about implementation scarcity, specialization, coordination, assurance, and decision authority continue to be justified as execution becomes more abundant.

It implies investing in the complementary infrastructure through which humans and AI systems can exercise productive capabilities responsibly.

And it implies retaining an orientation toward economic outcomes rather than measuring technological adoption as an end in itself.

The organization that uses AI to execute its historical process more quickly may become substantially more productive.

The organization that reconsiders the economic purpose of that process may discover a different production system altogether.

**AI assistance changes the capabilities available to an organization. AI-native transformation changes the system through which those capabilities become value.**

There remains one question.

If the architecture of individual workflows can change, how should the enterprise coordinate those workflows, determine their objectives, allocate resources among them, and remain accountable for their collective consequences?

That is the subject of the final essay.

---

### Further reading

- Warren D. Devine Jr., [*From Shafts to Wires: Historical Perspective on Electrification*](https://www.cambridge.org/core/journals/journal-of-economic-history/article/abs/from-shafts-to-wires-historical-perspective-on-electrification/500078D9B4764BA1109A7967437CF226) (1983). The Journal of Economic History, 43(2), 347–372.
- Paul A. David, [*The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox*](https://econpapers.repec.org/article/aeaaecrev/v_3a80_3ay_3a1990_3ai_3a2_3ap_3a355-61.htm) (1990). American Economic Review, 80(2), 355–361.
- John D. C. Little, [*A Proof for the Queuing Formula: L = λW*](https://doi.org/10.1287/opre.9.3.383) (1961). Operations Research, 9(3), 383–387.
- Erik Brynjolfsson, Daniel Rock, and Chad Syverson, [*The Productivity J-Curve: How Intangibles Complement General Purpose Technologies*](https://www.nber.org/papers/w25148) (2018; revised 2020). NBER Working Paper 25148.
- DORA, [*State of AI-assisted Software Development*](https://dora.dev/research/2025/dora-report/) (2025).
- Joel Becker et al., [*Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity*](https://arxiv.org/abs/2507.09089) (2025).
- METR, [*We Are Changing Our Developer Productivity Experiment Design*](https://metr.org/blog/2026-02-24-uplift-update/) (2026).

---

### About the cover

**Plate IX — The Reorganization of Production.** Transition from centralized line shafts to distributed electric motors.

A sequence of industrial machines transitions from a common mechanical power source to independently powered workstations.

The illustration draws on the historical transformation of factories through electrification. The full productive potential of a general-purpose technology emerges as organizations redesign their workflows, infrastructure, and operating models around its capabilities.

**Red accent:** the coupling of an independently powered machine, representing the transition toward AI-native execution.

---

*This essay is part of The Economics of AI-Native Execution, an ongoing inquiry into the relationship between intelligence, production, and economic value.*

### Empirical evidence

Appendix A — Evidence from Industry collects the case studies, counterevidence, and open questions behind the ten essays in The Economics of AI-Native Execution.

*Previous: [Why Engineers Will Negotiate Like Professional Athletes](08-why-engineers-will-negotiate-like-professional-athletes.md).*

*Next: [The AI-Native Enterprise](10-the-ai-native-enterprise.md).*

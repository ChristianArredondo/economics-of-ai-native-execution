# The Code Supply Chain

_Engineering in an Age of Abundant Code_

![A red probe inspects one of the components moving along a mechanical assembly line.](../brand/covers/plate-03.webp)

**The Economics of AI-Native Execution — Part I: The Economics of Software Production (Essay III)**

---

In April 1956, the Ideal X, a converted oil tanker, departed Newark, New Jersey, carrying 58 shipping containers bound for Houston, Texas.

The voyage would become an important milestone in the history of global commerce.

Before containerization, transporting goods across the world was an extraordinarily labor-intensive process. Individual pieces of cargo had to be loaded, unloaded, inspected, transferred, and reorganized at various points along their journey.

Ships were already capable of transporting enormous quantities of goods. Yet the efficiency of maritime commerce was constrained by the processes surrounding transportation.

Containerization addressed this problem through standardization.

Rather than requiring every participant in the transportation system to handle the individual contents of a shipment, goods could be organized into standardized units compatible with ships, trucks, trains, cranes, and warehouses.

The container was not simply a more efficient way of packaging goods.

It was an interface between different stages of a production and distribution system.

![Standardized containers replace individually handled cargo.](images/essay-03/figure-01.webp)

_Figure 1 — From breakbulk to containerization_

Its widespread adoption required changes in infrastructure, organizational practices, transportation networks, and international standards.

The transformation was systemic.

Software engineering may now be approaching a comparable inflection point.

Artificial intelligence is dramatically expanding our capacity to produce code. Yet the processes through which that code is specified, verified, integrated, deployed, and evaluated remain largely organized around an earlier era of production scarcity.

The result is a growing mismatch between our capacity to produce software and our capacity to transform that production into reliable economic value.

The next major transformation in software engineering may therefore have less to do with writing code and more to do with managing its flow.

**Software engineering is becoming the management of a code supply chain.**

---

## 1. From software development to software production

For much of the history of software engineering, the engineer was both the designer and the primary producer of software.

An engineer would investigate a problem, formulate a solution, implement that solution, test it, and participate in its deployment.

Although organizations introduced increasingly sophisticated tools to assist these activities, the production of code remained fundamentally dependent on human effort.

The architecture of software development reflected this constraint.

Engineering organizations were structured around the allocation of human implementation capacity. Projects were estimated in engineering days. Roadmaps were constrained by available headcount. Backlogs accumulated faster than teams could address them.

The central production problem was obtaining sufficient engineering capacity.

AI changes this relationship.

An engineer can increasingly delegate implementation to autonomous agents, supervise multiple concurrent workstreams, generate alternative solutions, and automate substantial portions of the verification process.

The engineer is no longer necessarily the primary producer of every line of code for which they are responsible.

Instead, the engineer increasingly participates in a broader production system involving human judgment, computational resources, autonomous agents, automated verification, and organizational controls.

This distinction matters.

Producing code is an activity.

Producing reliable software that generates economic value is a system.

As the capacity of the former expands, the architecture of the latter becomes increasingly important.

---

## 2. The emergence of the code supply chain

A conventional supply chain coordinates the transformation of inputs into finished goods and their delivery to consumers.

It involves procurement, production, quality assurance, inventory management, transportation, distribution, and feedback.

Each stage has its own capacity, constraints, failure modes, and economic characteristics.

Software production exhibits a comparable structure.

An economic opportunity must be identified.

The opportunity must be translated into a sufficiently precise specification.

An implementation must be produced.

Its correctness and safety must be established.

It must be integrated into an existing system.

It must reach its intended users.

Its consequences must be observed.

The resulting evidence must inform subsequent decisions.

Together, these activities form what I call the code supply chain.

![Nine stages connect intake to feedback through a risk gate.](images/essay-03/figure-02.webp)

_Figure 2 — The code supply chain_

The concept extends beyond the conventional software supply chain, which is frequently discussed in the context of dependencies, build integrity, artifact provenance, and security.

Those concerns remain essential. But the definition used here encompasses the entire production system, beginning with economic intent and ending with evidence of economic impact.

| Stage           | Primary responsibility                         | Output                           |
| --------------- | ---------------------------------------------- | -------------------------------- |
| Intake          | Identify and prioritize an opportunity         | Work order                       |
| Specification   | Establish requirements and constraints         | Executable specification         |
| Production      | Generate an implementation                     | Proposed change                  |
| Verification    | Establish correctness and safety               | Evidence                         |
| Risk assessment | Determine the required level of oversight      | Authorization or escalation      |
| Integration     | Incorporate the change into the system         | Integrated artifact              |
| Distribution    | Deliver the change to its intended audience    | Live software                    |
| Observation     | Measure behavior and consequences              | Operational and outcome evidence |
| Feedback        | Evaluate results and inform future investments | Subsequent decision              |

This model changes the way we think about engineering productivity.

The productivity of a supply chain cannot be inferred from the productivity of a single machine.

Similarly, the productivity of an engineering organization cannot be inferred from the rate at which its engineers or AI agents generate code.

The relevant question is how effectively the entire system transforms opportunities into validated outcomes.

---

## 3. The bottleneck migrates

In The Goal, published in 1984, Eliyahu Goldratt introduced a widely influential framework for understanding production systems: the Theory of Constraints.

The central intuition is that the throughput of a system is constrained by its limiting resources.

Increasing the capacity of a resource that is not currently constraining the system does not necessarily increase overall throughput.

Consider a simplified software production system.

Assume that its stages have the following sustainable processing capacities, measured in comparable units of work per week.

| Stage                      | Conventional capacity | AI-enabled capacity |
| -------------------------- | --------------------: | ------------------: |
| Specification              |                    15 |                  20 |
| Implementation             |                    10 |                 100 |
| Verification               |                    20 |                  25 |
| Integration and review     |                    15 |                  15 |
| Deployment                 |                    25 |                  25 |
| Initial outcome evaluation |                    12 |                  12 |

Under a simplified sequential-flow model, the conventional system can process at most 10 units of work per week.

After the introduction of AI, implementation capacity increases tenfold.

Yet the system can complete at most 12 units per week.

A 900% increase in implementation capacity produces only a 20% increase in end-to-end throughput.

![Weekly throughput rises from 10 to 12 as outcome evaluation becomes the bottleneck.](images/essay-03/figure-03.webp)

_Figure 3 — The migration of the bottleneck._

These numbers are hypothetical. Real engineering systems contain parallel workstreams, variable project sizes, dependencies, feedback loops, and probabilistic failures.

Nevertheless, the economic intuition is important.

Once implementation ceases to be the primary constraint, further investments in implementation capacity may produce diminishing organizational returns.

The bottleneck may migrate to specification.

It may migrate to verification.

It may migrate to human review, deployment, customer discovery, or the availability of sufficient evidence to evaluate an outcome.

The relevant managerial question changes from:

> How can we make engineers produce code faster?

To:

> What currently constrains the rate at which this organization converts opportunities into validated outcomes?

These are fundamentally different optimization problems.

The first optimizes a production resource.

The second optimizes a production system.

---

## 4. The economics of work in progress

In 1961, John Little published a mathematical result that would become foundational to queueing theory.

Under appropriate steady-state conditions, the average number of items within a system equals the average arrival rate multiplied by the average time an item spends in the system.

The relationship is commonly expressed as:

$$
L = \lambda W
$$

Where:

- `L` represents the average number of work items within the system.
- `λ` represents the average arrival rate of work items, equal to average throughput under stable operating conditions.
- `W` represents the average time a work item spends within the system.

Applied to a software production system:

$$
\text{Average Lead Time} =
\frac{\text{Average Work in Progress}}
{\text{Average Throughput}}
$$

Consider an engineering organization completing an average of 10 comparable work items per week.

If it maintains an average of 20 work items in progress, its average lead time is two weeks.

If work in progress increases to 50 items while throughput remains unchanged, average lead time increases to five weeks.

| Work in progress | Weekly throughput | Average lead time |
| ---------------: | ----------------: | ----------------: |
|               10 |                10 |            1 week |
|               20 |                10 |           2 weeks |
|               50 |                10 |           5 weeks |
|              100 |                10 |          10 weeks |

AI makes this relationship particularly relevant.

An engineer who previously worked on one implementation at a time may now initiate several concurrent implementations.

Across an organization, dozens of engineers may initiate hundreds of autonomous workstreams.

If the downstream capacity of the organization does not expand accordingly, these additional workstreams accumulate in queues.

Pull requests wait for review.

Completed implementations wait for integration.

Integrated changes wait for deployment.

Deployed features wait for validation.

The organization appears extraordinarily productive when measured by the amount of work initiated.

Yet its ability to complete economically meaningful work may remain largely unchanged.

During a sustained period in which arrivals exceed completions, the queue will continue to grow rather than settle into the steady state assumed by Little’s Law.

![Fifty items in progress at ten completions a week imply five weeks of lead time.](images/essay-03/figure-04.webp)

_Figure 4 — The economics of work in progress._

This is one of the central dangers of AI-enabled engineering.

The marginal cost of initiating work declines faster than the marginal cost of completing it.

The natural response is to initiate more work.

The economically rational response is to ensure that the additional work can flow through the system.

The Toyota Production System offers a useful precedent.

Rather than maximizing the utilization of every production resource independently, lean production emphasizes flow, small batches, the reduction of unnecessary inventory, and the identification of constraints.

The objective is not to keep every machine continuously producing.

It is to ensure that the production system delivers what is required, when it is required.

AI agents should be subject to a similar principle.

Their availability does not constitute an economic justification for their utilization.

---

## 5. The work order as a unit of production

A production system requires a mechanism for translating intent into actionable work.

Historically, software engineering organizations have relied on tickets, user stories, product requirements documents, and technical specifications.

These artifacts were primarily designed to coordinate human participants.

Humans could interpret incomplete requirements, ask clarifying questions, recognize unstated assumptions, and resolve ambiguities through conversation.

Autonomous agents change the economics of this coordination.

An incomplete specification can now produce a substantial amount of incorrect work before a human becomes aware that the underlying intent was misunderstood.

The cost of generating that work may be low.

The cost of discovering, reviewing, correcting, or integrating it may not be.

The specification therefore becomes increasingly important as an interface between human judgment and autonomous execution.

I propose a lightweight artifact called the work order.

A work order establishes the execution contract for a particular intervention within the code supply chain.

It should answer several questions:

- What economic or product objective does this work support?
- What intervention is being attempted?
- What constitutes completion?
- What constraints must be respected?
- What evidence is required?
- What risks determine the necessary level of oversight?
- Who remains accountable for the result?

A work order might be represented as follows:

```yaml
work_order:
  id: WO-2027-014

  outcome:
    id: customer-activation
    metric: seven_day_activation_rate
    expected_impact:
      direction: increase
      magnitude: 5_percentage_points
      confidence: low

  intervention:
    description: Reduce onboarding configuration friction
    size: small
    complexity: medium
    risk: medium

  acceptance_criteria:
    - Existing integrations remain functional
    - Customers can complete onboarding
      without manual configuration
    - Activation events are recorded correctly

  verification:
    required:
      - unit_tests
      - integration_tests
      - regression_tests
      - event_instrumentation_checks

  delivery:
    strategy: staged_rollout
    feature_flag: onboarding_simplification
    rollback: disable_feature_flag

  ship_definition:
    - Enabled for intended initial audience
    - Telemetry confirms expected functionality
    - No critical guardrail violations

  ownership:
    accountable: product_engineer
    review_policy: repository_risk_policy
```

The schema is illustrative rather than a proposed universal standard.

Its purpose is to establish a consistent interface between the stages of software production.

The work order is distinct from the outcome specification introduced in Essay I.

An outcome specification describes the desired economic or product result.

A work order describes a particular intervention intended to contribute to that result.

One outcome may generate multiple work orders. A work order may be completed successfully even when the underlying hypothesis is subsequently invalidated.

![Two work orders test one hypothesis against a shared outcome.](images/essay-03/figure-05.webp)

_Figure 5 — From economic intent to execution._

The amount of specification should remain proportional to the complexity and risk of the work.

A small, reversible interface change may require only a few lines.

A migration involving sensitive customer data may require extensive planning, verification, and explicit authorization.

Standardization should reduce coordination costs.

It should not create a new bureaucracy.

---

## 6. Offense and defense

A production system must balance its capacity to produce with its capacity to assure the quality of what it produces.

I think of these complementary capabilities as offense and defense.

Offense encompasses the mechanisms that accelerate the production and delivery of software.

Defense encompasses the mechanisms that establish its correctness, safety, reliability, and suitability for deployment.

| Offense                       | Defense                             |
| ----------------------------- | ----------------------------------- |
| Autonomous code generation    | Automated verification              |
| Parallel implementation       | Work-in-progress limits             |
| Rapid integration             | Dependency and compatibility checks |
| Automated deployment          | Risk-based release controls         |
| Frequent experimentation      | Experiment guardrails               |
| Increased production capacity | Increased assurance capacity        |

Historically, the same human engineers performed substantial portions of both functions.

An engineer wrote code, inspected the implementation, tested its behavior, and participated in its review.

As AI expands production capacity, this arrangement becomes increasingly difficult to sustain.

Suppose an organization increases its production capacity tenfold while maintaining the same verification and review capacity.

One of two things is likely to occur.

The organization accumulates unverified work.

Or it relaxes its assurance requirements to accommodate the additional production.

The first produces congestion.

The second introduces risk.

Neither represents a sustainable productivity improvement.

![Production capacity grows faster than assurance capacity.](images/essay-03/figure-06.webp)

_Figure 6 — Offense and defense._

A simplified model illustrates the relationship:

$$
Q_{safe} \leq \min(P,A)
$$

Where:

- `Q_safe` represents the throughput of production that can receive the required level of assurance.
- `min` identifies the smaller of the two capacities.
- `P` represents production capacity, expressed in comparable units of work per period.
- `A` represents assurance capacity, expressed in the same units of work per period.

This model assumes comparable units of work and a consistent assurance standard. Actual assurance requirements vary considerably according to the nature and risk of a change.

The broader principle is that production and assurance capacity must develop together.

Every meaningful increase in offense should be accompanied by a corresponding improvement in defense, or by evidence that existing defense capacity is sufficient.

This does not imply that every line of AI-generated code requires additional human review.

Quite the opposite.

It implies that assurance itself must become increasingly automated, systematic, and proportional to risk.

The objective is not to produce more code.

It is to produce more software that can be safely delivered.

---

## 7. Building quality into the production system

W. Edwards Deming argued that organizations should reduce their dependence on inspection by building quality into the production process itself.

The distinction is particularly relevant to AI-enabled software engineering.

A conventional code review process frequently acts as a late-stage inspection mechanism.

An engineer produces an implementation.

Another engineer inspects the implementation.

Problems are identified.

The implementation is revised.

The process repeats until the reviewer is satisfied.

This model can be effective when production volumes are relatively constrained and reviewers possess sufficient context.

It becomes increasingly expensive when the rate of code production expands substantially.

A human reviewer who previously evaluated a handful of changes per day may be confronted with dozens of AI-generated changes.

The natural response is to introduce AI-assisted code review.

That can be useful.

But automating the inspection step alone preserves the underlying architecture of the production system.

The more fundamental opportunity is to move assurance upstream.

Acceptance criteria can be established before implementation.

Architectural constraints can be encoded in repository policies.

Regression tests can be derived from known failure modes.

Security requirements can be enforced automatically.

Changes to sensitive components can trigger additional controls.

Deployment systems can prevent releases that violate operational guardrails.

The objective is to make certain categories of incorrect or unsafe changes difficult to produce and impossible to integrate without appropriate authorization.

The production system should not depend exclusively on a reviewer noticing that something is wrong.

It should contain mechanisms that actively prevent known classes of failure.

This is the software equivalent of building quality into the production process rather than attempting to inspect quality into the finished product.

---

## 8. The evidence-bearing pull request

Containerization transformed transportation partly by establishing a standardized interface between different participants in the logistics system.

A shipping container could move between ships, trucks, trains, and warehouses without requiring its contents to be individually repackaged at every transition.

The software pull request can serve as an analogous interface within the code supply chain.

Conventionally, a pull request consists primarily of a proposed code change, a description, and a collection of automated checks.

Its purpose is to enable other engineers to understand and evaluate the implementation.

In an AI-native production system, I believe the pull request should evolve into something more comprehensive.

An evidence-bearing pull request.

Its primary function is to communicate not only what has changed, but why the change should be considered sufficiently correct and safe to proceed.

A high-quality evidence-bearing pull request might contain:

- A reference to the originating work order and intended outcome.
- A clear description of the implementation and its boundaries.
- Traceability between acceptance criteria and verification results.
- Evidence that the intended behavior has changed.
- Evidence that relevant existing behavior has not regressed.
- Security, dependency, and compatibility assessments.
- A declaration of the change’s risk classification.
- Deployment and rollback instructions.
- Known limitations and unresolved uncertainties.

![A pull request combines intent, implementation, verification, risk and rollback evidence.](images/essay-03/figure-07.webp)

_Figure 7 — The evidence-bearing pull request._

The pull request becomes a standardized unit of change accompanied by an assurance package.

Consider a hypothetical change to an onboarding workflow.

A conventional pull request might communicate:

> Simplified the onboarding configuration flow and added tests.

An evidence-bearing pull request would communicate:

```yaml
change:
  work_order: WO-2027-014
  risk_class: medium

  acceptance_evidence:
    onboarding_without_manual_configuration:
      status: passed
      artifact: integration-test-report

    existing_integration_compatibility:
      status: passed
      artifact: regression-test-report

    activation_event_instrumentation:
      status: passed
      artifact: telemetry-verification-report

  assurance:
    security_scan: passed
    dependency_check: passed
    architectural_constraints: passed

  deployment:
    strategy: staged_rollout
    rollback: disable_feature_flag

  limitations:
    - Enterprise SSO workflow unchanged
    - Outcome impact not yet established

  provenance:
    source_commit: '<commit-sha>'
    verification_run: '<ci-run-id>'
    policy_version: 'v3'
```

Eve’s WALL-E returns two artifacts to the person requesting a change. One is a merge request. The other is a running instance of the application in which the proposed behavior can be examined.

The distinction matters. A change that reaches review without a reproducible environment transfers part of the work of reconstructing that environment to the reviewer. Providing a working preview changes the cost of the next stage in the supply chain.

Lauren Tan’s account of the Grok Bot team illustrates the same dependency at a different stage. The team gave agents ways to exercise the application and correct errors before expanding the mechanisms that initiated work automatically.

Both examples illustrate an important property of a production system.

The economic value of improving one stage of production depends partly on the work it eliminates from subsequent stages.

An implementation that arrives with a reproducible environment, independently verifiable evidence, and a clearly defined acceptance criterion may require substantially less downstream effort than an otherwise identical implementation delivered without them.

The distinction between functional evidence and outcome evidence is important.

The pull request can establish that the intended intervention has been implemented and that its required verification checks have passed.

It cannot establish that the intervention improves customer activation until sufficient post-deployment evidence exists.

The evidence package must also be trustworthy.

An agent’s assertion that its own implementation is correct is not sufficient evidence of correctness.

Verification should rely on independently enforced checks, protected policies, reproducible results, and traceable artifacts wherever practical.

The same agent should not have unrestricted authority to modify the implementation, redefine the acceptance criteria, weaken the verification requirements, and authorize its own deployment.

Otherwise, the evidence-bearing pull request becomes a mechanism for manufacturing confidence rather than establishing it.

The analogy to containerization has limits.

Unlike a physical shipping container, a software change may interact unpredictably with its environment. Its contents cannot always be treated as interchangeable or independently verifiable.

Nevertheless, standardizing the evidence accompanying a change can reduce the coordination costs of moving that change through the production system.

**The future of code review may not be reviewing more code. It may be reviewing better evidence.**

---

## 9. Risk-adjusted autonomy

Not every software change warrants the same level of human oversight.

Changing the color of a button is different from modifying an authentication mechanism.

Adding an internal dashboard is different from migrating a production database.

Updating a reversible feature flag is different from altering a financial transaction system.

Yet many engineering organizations apply broadly similar review processes to changes with substantially different risk profiles.

When production capacity is constrained, this uniformity may be tolerable.

When production capacity becomes abundant, it creates unnecessary friction for low-risk work while potentially providing insufficient scrutiny for high-risk work.

A more scalable approach is risk-adjusted autonomy.

The amount of autonomy granted to an agent or production workflow should depend on the potential consequences of failure, the strength of available evidence, and the reversibility of the change.

| Risk class | Example                                                   | Potential controls                                                |
| ---------- | --------------------------------------------------------- | ----------------------------------------------------------------- |
| Low        | Isolated, reversible interface change                     | Automated verification and policy-based integration               |
| Medium     | Customer-facing workflow modification                     | Expanded regression checks, staged rollout, targeted human review |
| High       | Authentication, financial logic, sensitive data migration | Mandatory specialist review and explicit authorization            |
| Critical   | Irreversible or safety-critical operation                 | Independent assurance and tightly controlled execution            |

The classifications are illustrative. Every organization must define its own policies according to its architecture, obligations, and tolerance for risk.

A simplified economic model can help explain the rationale.

The expected total cost of a change can be represented as:

$$
C_{expected} =
C_{production}
+
C_{assurance}
+
p_{failure} \times I_{failure}
$$

Where:

- `C_expected` represents the total expected economic cost of the change, including its residual failure risk.
- `C_production` represents the cost of producing the change.
- `C_assurance` represents the cost of verifying, reviewing, and governing the change.
- `p_failure` represents the probability of failure after applying the relevant controls.
- `I_failure` represents the expected economic impact of failure, conditional on failure occurring.

Additional assurance is economically justified when its expected reduction in failure-related losses exceeds its cost, subject to mandatory safety, security, and regulatory requirements.

Consider two hypothetical changes.

|                                             | Low-risk change | High-risk change |
| ------------------------------------------- | --------------: | ---------------: |
| Impact of failure                           |          $1,000 |         $500,000 |
| Initial failure probability                 |              2% |               2% |
| Initial expected loss                       |             $20 |          $10,000 |
| Failure probability after additional review |            0.5% |             0.5% |
| Expected loss avoided                       |             $15 |           $7,500 |

A $500 additional review would be difficult to justify for the first change on these assumptions.

It would be economically attractive for the second.

Real-world risk estimation is considerably more difficult. Failure probabilities are uncertain, losses may be correlated, and catastrophic consequences cannot always be adequately represented through expected monetary values.

Nevertheless, the model illustrates why uniform assurance processes are economically inefficient.

The goal of risk-adjusted autonomy is not to eliminate human oversight.

It is to concentrate human judgment where its marginal value is greatest.

---

## 10. The ability to stop the production line

One of the most important ideas associated with the Toyota Production System is the ability to identify abnormalities and interrupt production before defective output continues downstream.

The Andon system provides a mechanism for making production problems visible and escalating them.

Its deeper significance is organizational.

The production system should be capable of responding to evidence that something is wrong.

In an AI-native engineering organization, this capability becomes essential.

Autonomous agents can produce changes rapidly.

Automated systems can integrate and distribute those changes rapidly.

Failures can therefore propagate rapidly as well.

The same mechanisms that increase production capacity can increase the speed at which errors reach customers.

A mature code supply chain requires explicit interruption mechanisms.

A failed regression test prevents integration.

An unauthorized architectural change triggers escalation.

An unexpected increase in error rates halts a rollout.

A violated business guardrail pauses an experiment.

An anomaly in a financial workflow requires investigation before additional changes proceed.

The production system must have the ability to stop itself.

This principle applies beyond technical correctness.

A feature may function exactly as specified while producing undesirable economic consequences.

A change intended to increase customer activation may increase support costs or reduce long-term retention.

A technically successful implementation may invalidate the underlying business hypothesis.

An outcome-driven code supply chain must therefore respond to both operational and economic evidence.

It must be capable of interrupting the production of technically correct but economically undesirable software.

---

## 11. Measuring the code supply chain

An organization cannot systematically improve a production system whose constraints it cannot observe.

Historically, engineering organizations have used measures such as deployment frequency, change lead time, change failure rate, and recovery time to understand aspects of software delivery performance.

These measures remain valuable.

However, a code supply chain organized around outcomes requires visibility across a broader lifecycle.

In Essay I, I introduced three distinct measures of engineering latency:

- Feature Time to Code Complete.
- Feature Time to Ship.
- Feature Time to Validated Outcome.

These measures correspond to different boundaries within the production system.

![Three clocks measure time from prioritization to code completion, delivery and outcome evidence.](images/essay-03/figure-08.webp)

_Figure 8 — The three clocks of software production._

Let:

- `t_0` represent the point at which an intervention is prioritized for execution.
- `t_c` represent the point at which its implementation is complete.
- `t_s` represent the point at which it reaches its intended initial audience.
- `t_v` represent the point at which sufficient evidence exists to evaluate its intended outcome.

Then:

$$
FTTCC = t_c - t_0
$$

$$
FTTS = t_s - t_0
$$

$$
FTTVO = t_v - t_0
$$

Where:

- `FTTCC` represents Feature Time to Code Complete, the elapsed time between prioritization and implementation completion.
- `FTTS` represents Feature Time to Ship, the elapsed time between prioritization and delivery to the intended initial audience.
- `FTTVO` represents Feature Time to Validated Outcome, the elapsed time between prioritization and the availability of sufficient evidence to evaluate the intended outcome.

The three measures capture implementation latency, delivery latency, and learning latency.

They also allow us to examine the differences between these stages.

$$
\text{Post-implementation latency} = FTTS - FTTCC
$$

$$
\text{Post-delivery learning latency} = FTTVO - FTTS
$$

Where:

- `Post-implementation latency` represents the elapsed time between implementation completion and delivery to the intended initial audience.
- `Post-delivery learning latency` represents the elapsed time between delivery and the availability of sufficient evidence to evaluate the intended outcome.

These are simplified definitions for an intervention following a sequential lifecycle. Progressive delivery, overlapping experiments, and continuous changes may require more granular event models.

Consider an intervention that previously required ten days to implement, five additional days to reach customers, and twenty additional days to evaluate.

Now suppose AI reduces implementation time from ten days to one day, while the remaining stages remain unchanged.

| Measure                           | Before AI | After AI |
| --------------------------------- | --------: | -------: |
| Feature Time to Code Complete     |   10 days |    1 day |
| Feature Time to Ship              |   15 days |   6 days |
| Feature Time to Validated Outcome |   35 days |  26 days |

Implementation latency declines by 90%.

Delivery latency declines by 60%.

Learning latency declines by approximately 26%.

Each measure tells a different story about the same technological improvement.

The organization should therefore instrument the transitions within the code supply chain.

How long does work wait before specification?

How long does implementation take?

How much time is spent waiting for review?

How many review cycles occur?

How long do completed changes wait for deployment?

How long does it take to obtain meaningful evidence after deployment?

Which stages contain the greatest variability?

Where does work repeatedly return to earlier stages?

The objective is not to establish another collection of engineering performance metrics.

It is to make the production system observable enough to identify and address its constraints.

Speed must also be evaluated alongside quality and economic guardrails.

An organization that reduces delivery latency while increasing incidents, escaped defects, or customer churn has not necessarily improved its production system.

The objective is to reduce the time required to deliver and evaluate valuable interventions without compromising the properties that make those interventions valuable.

---

## 12. A reference architecture for AI-native engineering

The preceding concepts suggest an architecture for software production that differs substantially from the conventional development workflow.

At its foundation is an outcome registry.

This registry establishes the economic objectives, success criteria, constraints, and hypotheses that guide the allocation of production resources.

A work-order system translates these objectives into bounded interventions.

An orchestration layer assigns work to human engineers, local agents, cloud-based agents, or combinations of these resources.

A verification layer establishes the evidence required to evaluate each implementation.

A policy engine determines whether that evidence is sufficient for integration or whether additional authorization is required.

A delivery layer manages progressive deployment, feature flags, rollback mechanisms, and operational guardrails.

An observation layer collects operational telemetry and product evidence.

Finally, an evaluation layer translates the resulting evidence into subsequent decisions.

The architecture can be represented as a closed-loop system:

```mermaid
flowchart TD
    A["Economic objectives"] --> B["Outcome registry"]
    B --> C["Work orders and specifications"]
    C --> D["Human and AI orchestration"]
    D --> E["Implementation"]
    E --> F["Automated verification"]
    F --> G["Risk and authorization policies"]
    G --> H["Integration and progressive delivery"]
    H --> I["Operational and product telemetry"]
    I --> J["Outcome evaluation"]
    J --> K["Scale / Iterate / Terminate"]
    K --> B
```

_Figure 9 — The AI-native code supply chain_

Many of the components necessary to construct such a system already exist.

Issue trackers can represent work orders.

Version control systems can preserve specifications, changes, and evidence.

Continuous integration systems can enforce verification requirements.

Policy engines can govern permissions and risk classifications.

Feature flag systems can manage progressive delivery.

Observability platforms can monitor operational health.

Product analytics and experimentation platforms can evaluate business consequences.

Autonomous agents can interact with these systems under bounded permissions.

The challenge is not necessarily the invention of every individual component.

It is the integration of these components into a coherent production architecture.

Historically, continuous integration and continuous delivery industrialized important portions of software production.

The next frontier is connecting those capabilities to economic intent and empirical feedback.

The code supply chain is the production architecture through which Outcome-Driven Development can operate.

---

## 13. Where the industrial analogy breaks

Software is not manufactured in the same way as automobiles, shipping containers, or consumer electronics.

Much of software engineering involves discovering solutions to problems that have not previously been solved in precisely the same way.

The variability is intrinsic.

Two features of comparable estimated size may have radically different implementation requirements.

A seemingly straightforward change may reveal a fundamental architectural problem.

An experiment may invalidate the assumptions underlying an entire project.

A research initiative may generate enormous economic value without producing a deployable artifact.

This means that industrial production principles must be applied carefully.

The objective is not to eliminate all variability from software development.

Some variability represents discovery.

Nor should engineers be treated as interchangeable production resources whose contribution can be measured by the number of standardized units they complete.

The objective is to reduce avoidable variability in the processes surrounding discovery and production.

Waiting for an available reviewer is different from investigating an unfamiliar technical problem.

Repeatedly correcting preventable regressions is different from discovering that a product hypothesis was incorrect.

Manually performing the same verification process is different from developing a novel method of establishing correctness.

The former categories may represent opportunities for standardization.

The latter may represent economically valuable uncertainty.

An effective code supply chain should make this distinction explicit.

It should industrialize what can be industrialized while preserving the capacity for exploration, creativity, and human judgment.

---

## 14. Predictions for the next five years

If the economic and organizational mechanisms described in this essay are directionally correct, I would expect several developments.

First, engineering organizations will increasingly treat AI agents as production resources operating within explicit orchestration and governance systems, rather than merely as individual productivity tools.

Second, machine-readable specifications and standardized work orders will become more important as interfaces between human intent and autonomous execution.

Third, automated assurance will become a major area of engineering investment. The capacity to generate trustworthy evidence will become increasingly important relative to the capacity to generate code.

Fourth, human review will become more differentiated according to the risk, complexity, and reversibility of software changes.

Fifth, engineering productivity measurements will increasingly emphasize end-to-end flow, delivery latency, learning latency, and economic impact rather than implementation activity alone.

Sixth, the number of concurrent production workstreams will increase, making work-in-progress management and bottleneck identification increasingly important.

Finally, engineering organizations that redesign their production systems around AI-enabled execution will outperform otherwise comparable organizations that introduce AI primarily as a coding assistant.

These predictions are conditional.

If autonomous agents remain unreliable across substantial categories of engineering work, if automated verification fails to improve sufficiently, or if organizational integration costs remain prohibitive, the transformation may proceed more slowly.

Some organizations may also discover that their primary constraints lie outside engineering altogether.

The important question is not whether every organization adopts an identical architecture.

It is whether organizations can establish a production system capable of transforming increasingly abundant execution capacity into reliable economic value.

---

## 15. From theory to practice

### Follow one change through the supply chain

Select three recent changes of a similar kind. Use their existing records to reconstruct the path from request to verified behavior. For each, identify when someone had to stop because a necessary input was missing. Distinguish waiting time from the minutes someone spent resolving the interruption.

Choose one recurring interruption. Suppose reviewers repeatedly ask how to reproduce the state in which a defect occurs. Give the next change a reusable test fixture and a short command that recreates the relevant state with synthetic data.

Ask the next authorized reviewer to reproduce the behavior using the supplied material. Record whether the reviewer succeeded, how long it took, and whether the author had to intervene.

Allow up to three ordinary changes or five working days for this first comparison. Keep the fixture if reviewers can reproduce the relevant state independently and the reduction in setup effort plausibly justifies maintaining it. Revise it if it merely transfers the same work to the author. If no comparable review occurs, report the reproduction test separately and leave the throughput question open.

---

## Conclusion

The history of industrial production repeatedly demonstrates that increasing the capacity of an individual production resource is not equivalent to increasing the productivity of the system in which that resource operates.

Containerization transformed the interfaces through which goods moved.

Lean production transformed the management of flow, inventory, and quality.

Industrial electrification transformed the architecture within which production occurred.

Artificial intelligence may create a comparable opportunity in software engineering.

The capacity to produce code is expanding.

The capacity to specify, verify, integrate, distribute, and evaluate that code must expand with it.

This requires a shift in how engineering organizations understand their own function.

The engineer is no longer exclusively a producer of code.

The engineering organization is no longer exclusively a collection of human implementation resources.

Together, they participate in a production system that coordinates human judgment, autonomous execution, assurance, and empirical feedback.

The purpose of that system is not to maximize the quantity of software produced.

It is to maximize the rate at which economically valuable outcomes can be safely discovered and delivered.

**When code becomes abundant, the architecture through which it becomes value becomes the competitive advantage.**

---

### Further reading

- W. Edwards Deming, _Out of the Crisis_ (1986).
- John D. C. Little, _A Proof for the Queuing Formula: L = λW_ (1961).
- Eliyahu Goldratt and Jeff Cox, _The Goal_ (1984).
- Taiichi Ohno, _Toyota Production System: Beyond Large-Scale Production_ (English edition, 1988).
- Marc Levinson, _The Box: How the Shipping Container Made the World Smaller and the World Economy Bigger_ (2006).
- Donald Reinertsen, _The Principles of Product Development Flow_ (2009).
- Jez Humble and David Farley, _Continuous Delivery_ (2010).
- Nicole Forsgren, Jez Humble, and Gene Kim, _Accelerate_ (2018).
- Ron Kohavi, Diane Tang, and Ya Xu, _Trustworthy Online Controlled Experiments_ (2020).

---

### About the cover

**Plate III — The Architecture of Production.** Industrial assembly line.

A mechanical conveyor transports standardized components through successive stages of fabrication, finishing, and inspection.

The apparatus illustrates how abundant implementation capacity must be integrated into a coordinated production system capable of delivering reliable software.

**Red accent:** the inspection point where assurance enters the production process.

---

_This essay is part of The Economics of AI-Native Execution, an ongoing inquiry into the relationship between intelligence, production, and economic value._

### Empirical evidence

Appendix A — Evidence from Industry collects the case studies, counterevidence, and open questions behind the ten essays in The Economics of AI-Native Execution.

_Previous: [The Falling Marginal Cost of Software — When Code Stops Being Scarce](02-the-falling-marginal-cost-of-software.md)._

_Next: [The Economics of Engineering Quality — Balancing Production and Assurance in the AI Era](04-the-economics-of-engineering-quality.md)._

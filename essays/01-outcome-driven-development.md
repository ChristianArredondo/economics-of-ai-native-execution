# Outcome-Driven Development: What Facebook Knew Before AI

_Why the development philosophy of the world’s most productive engineering organizations is becoming a necessity for everyone._

![A convex lens focuses parallel rays on a single red point.](../brand/covers/plate-01.webp)

**The Economics of AI-Native Execution — Part I: The Economics of Software Production (Essay I)**

---

For much of the history of software engineering, the fundamental constraint was our ability to build software.

Engineering talent was expensive. Implementation was slow. Technical complexity limited what organizations could accomplish within a given period of time.

Entire development methodologies emerged to address these constraints. We developed increasingly sophisticated approaches to planning, architecture, testing, delivery, and engineering management.

But some companies encountered a different problem.

Facebook, Google, Amazon, and a handful of other technology companies reached a level of engineering capacity where implementation was no longer always the primary bottleneck. They could build an extraordinary number of things. The harder question was determining which of those things were worth building.

Their response was to industrialize experimentation.

In 2014, Facebook introduced [PlanOut](https://arxiv.org/abs/1409.3174), a domain-specific language for designing and deploying online experiments. Experimentation was becoming embedded in the engineering infrastructure itself, rather than being treated as a separate product management activity.

Engineers could implement competing hypotheses, expose them to different populations of users, measure their impact, and make decisions based on empirical evidence.

Facebook was not merely optimizing how it built software. It was optimizing how it discovered what software created value.

I believe this distinction is fundamental to understanding what happens next.

Artificial intelligence is democratizing the execution capacity that was previously concentrated among the world’s most sophisticated engineering organizations.

A small team can increasingly operate with implementation capabilities that would have required a substantially larger organization only a few years ago.

But the methodologies governing how most software teams operate were designed for a world in which implementation capacity was scarce.

That assumption is beginning to break down.

What Facebook experienced in part as a consequence of exceptional engineering scale, the rest of the industry may soon experience as a consequence of artificial intelligence.

This is why I believe we need to elevate a different development philosophy: **Outcome-Driven Development (ODD).**

The fundamental unit of software development should no longer be the feature, the ticket, or even the experiment.

It should be the outcome.

Not because outcomes were previously unimportant, but because the economics of software development increasingly demand it.

## 1. Software engineering was designed around scarcity

Development methodologies do not emerge in a vacuum. They are responses to the constraints under which organizations operate.

When engineering capacity is scarce, it makes economic sense to invest heavily in planning, coordination, prioritization, and implementation efficiency.

Consider some of the practices that have defined modern software engineering:

- Sprint planning and capacity estimation.
- Story points and engineering velocity.
- Detailed product requirements documents.
- Backlog refinement and prioritization.
- Cross-functional resource allocation.
- Quarterly feature roadmaps.

Many of these practices exist, at least in part, to manage the allocation of limited execution capacity.

An organization has more ideas than engineers capable of implementing them. Management must therefore decide which ideas deserve the scarce resource of engineering time.

This scarcity also influenced the evolution of technical methodologies.

Test-Driven Development (TDD) provides a disciplined approach to implementation correctness. Domain-Driven Design (DDD) provides a framework for managing domain complexity. Behavior-Driven Development (BDD) helps align software behavior with stakeholder expectations.

These methodologies address important problems. They will continue to do so.

But none of them, by itself, establishes whether the software being developed creates meaningful economic value.

A system can be beautifully architected, thoroughly tested, perfectly aligned with its domain model, and commercially irrelevant.

Historically, this distinction was partially obscured by the difficulty of implementation itself. Shipping a complex feature was a meaningful accomplishment because shipping was hard.

As implementation becomes easier, shipping becomes a less meaningful proxy for success.

## 2. The democratization of engineering abundance

Facebook’s experimentation culture was enabled by an unusual combination of capabilities: engineering talent, deployment infrastructure, extensive instrumentation, and a massive user population.

In 2014, researchers at Facebook and Stanford published [Designing and Deploying Online Field Experiments](https://doi.org/10.1145/2566486.2567967), describing an experimentation language called PlanOut. The system separated experimental design from application implementation, enabling teams to conduct increasingly sophisticated experiments across a shared production environment.

Facebook had effectively industrialized the process of acquiring evidence about product decisions.

Most software companies could not replicate that environment.

A small startup could not afford to dedicate multiple engineering teams to competing implementations of the same feature. A mid-sized company might spend an entire quarter delivering a single major initiative.

Experimentation was constrained by the cost of producing the experiments themselves.

AI changes this equation.

An engineer who previously spent two weeks implementing a hypothesis might increasingly be able to implement it in a day. A small team might be able to explore several competing solutions within the time previously required to deliver one.

The exact productivity multiplier is uncertain and will vary significantly by task, organization, and system complexity. But the structural implication does not depend on a particular multiplier.

If implementation capacity grows faster than the ability to identify and validate valuable opportunities, the bottleneck moves.

Early evidence of this transition is already emerging.

Between January and October 2026, [Linear reported](https://linear.app/data/code-review) a 153% increase in monthly merged pull requests, while the number of human contributors increased by approximately 22%. The company also described an increasing willingness to implement competing alternatives before committing to a particular product direction.

As implementation becomes less expensive, working software can increasingly serve as an instrument of investigation.

The ability to acquire and interpret the resulting evidence becomes correspondingly more important.

This is the important parallel between Facebook and the AI-native engineering organization.

|                    | Traditional software organization | Facebook-era Big Tech         | AI-native organization  |
| ------------------ | --------------------------------- | ----------------------------- | ----------------------- |
| Execution capacity | Relatively scarce                 | Abundant within leading firms | Increasingly accessible |
| Primary constraint | Implementation                    | Discovery and experimentation | Judgment and validation |
| Unit of work       | Feature                           | Experiment                    | Outcome                 |
| Development focus  | Delivery                          | Empirical optimization        | Value creation          |
| Success criteria   | Software shipped                  | Hypothesis validated          | Outcome achieved        |

Facebook’s operating environment was exceptional.

AI is making aspects of that environment increasingly accessible.

What was once a methodology enabled by exceptional engineering resources may become a methodology demanded by ordinary competitive conditions.

## 3. The new bottleneck in software engineering

Consider a simplified model of software innovation.

An engineering organization has three fundamental capacities:

- **Discovery capacity:** Its ability to identify valuable problems and formulate hypotheses.
- **Execution capacity:** Its ability to implement potential solutions.
- **Validation capacity:** Its ability to determine whether those solutions create value.

The throughput of validated initiatives is bounded by the weakest of these capacities.

```text
Validated innovation throughput <= min(
    Discovery capacity,
    Execution capacity,
    Validation capacity
)
```

For simplicity, assume each capacity is expressed in comparable initiatives per month.

Consider a hypothetical engineering team:

| Capacity                                | Before AI | After AI |
| --------------------------------------- | --------: | -------: |
| Hypotheses identified per month         |        30 |       30 |
| Hypotheses implementable per month      |        10 |       50 |
| Hypotheses reliably evaluable per month |        20 |       20 |
| Validated initiative throughput ceiling |        10 |       20 |

Implementation capacity has increased fivefold, but the upper bound on validated innovation throughput has only doubled.

Further increases in implementation capacity, without corresponding improvements in discovery or validation, produce diminishing returns.

The organization has solved one bottleneck only to expose another.

![Execution rises from 10 to 50 initiatives per month. Validation capacity stays at 20, so the throughput ceiling doubles from 10 to 20.](images/essay-01/figure-01.webp)

_Figure 1 — The shifting bottleneck: a conceptual comparison of discovery, execution, and validation capacity before and after AI adoption._

This is an application of a familiar principle from the Theory of Constraints: improving a non-bottleneck does not necessarily improve the throughput of the overall system.

Yet much of the industry’s current discussion around AI-assisted software development focuses almost exclusively on execution.

We measure lines of code generated, pull requests merged, tickets completed, and time saved.

These are measures of production capacity.

They are not necessarily measures of value creation.

An organization that can generate ten times more software without improving its ability to identify and validate valuable opportunities has not necessarily become ten times more valuable.

It may simply have become ten times more capable of producing the wrong software.

## 4. The economics of building the wrong thing

The marginal cost of implementing software is only one component of its total economic cost.

Every feature introduced into a production system potentially creates additional obligations:

- Maintenance and operational costs.
- Security and compliance exposure.
- Increased architectural complexity.
- Customer support requirements.
- Additional cognitive load for users.
- Constraints on future product decisions.

AI can reduce the cost of generating code without proportionally reducing these downstream costs.

This creates a potentially dangerous asymmetry.

The easier it becomes to introduce software into a system, the more discipline an organization needs around deciding whether that software should exist.

A useful conceptual model for evaluating an engineering initiative is:

```text
Expected Net Value =
    Probability of Success × Expected Incremental Value
    - Implementation Cost
    - Lifecycle Cost
    - Expected Risk Cost
    - Opportunity Cost
```

AI reduces portions of the cost side of this equation.

It does not automatically increase the probability of success or the incremental value generated.

Those variables depend on customer understanding, business judgment, hypothesis quality, and the ability to validate assumptions.

Furthermore, as competitors gain access to similar implementation capabilities, cheaper execution becomes less of a durable competitive advantage.

The relative advantage shifts toward organizations that make better decisions about what to execute.

This is why I believe the next major frontier in software engineering is not simply improving developer productivity.

It is improving the efficiency with which engineering capacity is converted into business value.

## 5. Introducing Outcome-Driven Development

I define Outcome-Driven Development as:

> A software development philosophy in which measurable business or product outcomes are the primary unit of planning, execution, validation, and accountability.

The distinction is subtle but consequential.

In conventional software development, an engineering initiative often begins with a proposed solution.

In outcome-driven development, it begins with a desired change in the state of the business or the experience of its customers.

Consider a B2B SaaS company experiencing poor customer activation.

A conventional engineering initiative might be defined as:

**Build a new onboarding experience.**

The requirements could include:

- A redesigned onboarding wizard.
- A progress indicator.
- Automated reminder emails.
- Contextual product recommendations.

The initiative is considered complete when these requirements have been implemented and deployed.

An outcome-driven initiative would instead be defined as:

**Increase seven-day customer activation from 35% to 55% without increasing customer support costs or negatively affecting retention.**

The proposed onboarding redesign is no longer the objective. It is one hypothesis about how to achieve the objective.

The distinction matters because the optimal solution might not be an onboarding redesign at all.

It might involve removing unnecessary configuration steps, improving the quality of imported data, changing the default product experience, or eliminating a feature that creates confusion.

The outcome remains constant while the implementation is allowed to change.

| Dimension           | Conventional development  | Outcome-Driven Development |
| ------------------- | ------------------------- | -------------------------- |
| Starting point      | Proposed solution         | Desired outcome            |
| Unit of work        | Feature or ticket         | Outcome                    |
| Requirements        | Functional specification  | Outcome specification      |
| Implementation      | Predetermined deliverable | Testable hypothesis        |
| Acceptance criteria | Functional correctness    | Evidence of impact         |
| Roadmap             | Portfolio of features     | Portfolio of outcomes      |
| Accountability      | Delivery                  | Value creation             |
| Completion          | Production deployment     | Outcome evaluation         |

ODD does not eliminate the need for features, tickets, or technical specifications.

It changes their position in the hierarchy of engineering decisions.

They become instruments for achieving outcomes rather than objectives in themselves.

### Impact-sized roadmapping

One of the peculiarities of conventional software planning is that organizations often invest more effort in estimating the cost of an initiative than estimating its value.

Engineering teams develop sophisticated mechanisms for sizing implementation complexity, estimating delivery timelines, and allocating capacity.

Yet the expected business impact of an initiative is frequently left underspecified.

We size the work, but we do not always size the impact.

In an outcome-driven organization, both dimensions should be considered explicitly.

Every meaningful roadmap initiative should have an articulated theory of value, an estimate of its potential impact, an assessment of confidence in that estimate, and an understanding of its expected lifecycle cost.

Consider the following illustrative engineering investment portfolio:

Illustrative estimates, assuming benefits and costs are measured over the same one-year period.

These estimates will necessarily be imperfect. Their purpose is not to manufacture financial precision, but to make the assumptions underlying engineering investment decisions explicit.

A more sophisticated prioritization model would also account for confidence, time to impact, strategic importance, dependencies, and risk.

As implementation becomes cheaper, the number of economically plausible initiatives expands.

Prioritization therefore becomes increasingly important, not less.

The roadmap evolves from a schedule of deliverables into a portfolio of investments, each competing for organizational attention, execution capacity, and validation resources.

Product and engineering leadership increasingly resemble capital allocators.

Their responsibility is not simply to ensure that engineering resources are utilized.

It is to ensure that those resources are allocated toward the highest-value opportunities available to the organization.

## 6. Beyond TDD, DDD, and BDD

Outcome-Driven Development is not intended to replace existing technical methodologies.

It operates at a different level of abstraction.

| Methodology                 | Fundamental question                                    |
| --------------------------- | ------------------------------------------------------- |
| Test-Driven Development     | Does the implementation satisfy its expected behavior?  |
| Domain-Driven Design        | Does the software accurately model the problem domain?  |
| Behavior-Driven Development | Does the system behave as stakeholders expect?          |
| Outcome-Driven Development  | Does the system produce the intended real-world impact? |

An outcome-driven organization can, and often should, employ all of these methodologies.

The difference is that technical correctness is necessary but insufficient.

A feature can pass every unit test, satisfy every acceptance criterion, and conform to an excellent domain model while failing to improve the business or customer experience.

Conversely, an intervention that improves a short-term business metric while introducing unacceptable security, reliability, or architectural risks is also insufficient.

ODD treats technical excellence as both an enabler of sustainable value creation and a constraint within which optimization occurs.

![The desired outcome guides hypotheses and interventions. DDD, BDD and TDD govern implementation within security, reliability and maintainability constraints.](images/essay-01/figure-02.webp)

_Figure 2 — The hierarchy of development objectives: business outcomes guide hypotheses and product interventions, while domain modeling, behavioral specifications, testing, security, and reliability govern their implementation._

As AI agents become increasingly capable of executing technical methodologies, humans may spend less time directly implementing them.

But organizations will still need to determine which outcomes those agents should pursue and under what constraints.

> TDD helps establish whether software works as intended.

> ODD helps establish whether what was intended was worth doing.

## 7. Outcomes as first-class engineering artifacts

If outcomes are to become the fundamental unit of software development, they should become first-class artifacts within the engineering process.

Today, engineering organizations maintain repositories of code, technical specifications, tickets, test suites, and deployment configurations.

An outcome-driven organization should also maintain explicit specifications of the outcomes its software is intended to produce.

Consider the following illustrative outcome specification:

```yaml
id: activation-2027-01

objective: Improve new customer activation

owner: product-engineering

metric:
  name: seven_day_activation_rate
  baseline: 0.35
  target: 0.55
  direction: maximize

population:
  segment: new_customers

guardrails:
  - metric: customer_support_cost_per_account
    max_relative_increase: 0.05

  - metric: thirty_day_retention
    max_relative_decrease: 0.02

  - metric: p99_api_latency_ms
    maximum: 200

hypotheses:
  - id: H1
    description: Reduce initial configuration friction

  - id: H2
    description: Improve time to first meaningful result

  - id: H3
    description: Provide contextual onboarding guidance

validation:
  method: randomized_controlled_experiment
  minimum_duration_days: 30
  sample_size: determined_by_power_analysis

budget:
  maximum_engineering_days: 10

decision:
  on_success: scale
  on_inconclusive: collect_more_evidence
  on_failure: revise_or_terminate
```

This is not intended as a production-ready specification or universal schema. It illustrates how business intent could be represented in a form that both humans and AI systems can reason about.

The specification establishes:

- What outcome the organization wants to achieve.
- How success will be measured.
- Which constraints must be respected.
- Which hypotheses are worth investigating.
- How much capacity should be allocated.
- What evidence will inform subsequent decisions.

The implementation itself is deliberately underspecified.

An engineer or AI agent is given a problem space, an objective, and constraints rather than a predetermined set of instructions.

### A hierarchy of engineering artifacts

Treating outcomes as first-class engineering artifacts does not mean eliminating conventional implementation artifacts.

Instead, it means establishing an explicit hierarchy between them.

An outcome specification defines the desired change in the state of the business. A hypothesis describes a potential mechanism for achieving that change. A work order translates that hypothesis into an accountable execution commitment.

A single outcome may generate multiple hypotheses. Each hypothesis may require multiple work orders, and each work order may generate multiple software changes.

This creates traceability between the code being introduced into a system and the economic objective that justified its existence.

![Two hypotheses generate three work orders. Deployment evidence feeds back into the original outcome specification.](images/essay-01/figure-03.webp)

_Figure 3 — The hierarchy of ODD artifacts. Business intent flows downward into execution, while empirical evidence flows back into organizational decision-making._

The work order is particularly important in an AI-native engineering organization.

It provides a lightweight contract between the organization and the individual responsible for execution, establishing intent, ownership, constraints, expected impact, and the definition of delivery without necessarily prescribing every implementation decision.

The objective is not to introduce another layer of administrative overhead.

It is to ensure that increasingly abundant execution capacity remains connected to explicit organizational intent.

The amount of specification required should be proportional to the complexity, risk, and economic significance of the work.

This is an important architectural distinction for agentic software development.

An AI coding agent that receives a feature specification is optimizing for implementation.

An AI coding agent operating within an outcome specification can participate in a broader process of hypothesis generation, implementation, measurement, and iteration.

The latter requires more than access to a codebase. It requires access to the systems through which business value is observed.

Product analytics, experimentation platforms, customer feedback, financial metrics, and operational telemetry become increasingly important components of the engineering stack.

## 8. From continuous delivery to continuous value discovery

One of the major accomplishments of modern software engineering was the industrialization of software delivery.

Continuous Integration and Continuous Delivery reduced the friction between writing software and deploying it into production.

But deployment is not the end of the value creation process.

It is the point at which many assumptions about the software can begin to be evaluated.

The conventional development lifecycle can be represented as:

```text
Requirements
    -> Design
    -> Implementation
    -> Testing
    -> Deployment
```

An outcome-driven lifecycle extends this process:

```text
Define Outcome
    -> Form Hypothesis
    -> Implement Intervention
    -> Validate Technical Correctness
    -> Deploy Experiment
    -> Measure Impact
    -> Evaluate Evidence
    -> Scale, Iterate, or Terminate
```

![The team defines an outcome, tests an intervention and evaluates its impact before scaling, revising the hypothesis or stopping.](images/essay-01/figure-04.webp)

_Figure 4 — The ODD lifecycle: a closed-loop engineering system in which observed outcomes inform subsequent hypotheses and implementation decisions._

The important change is the introduction of a feedback loop that connects the engineering process to the state of the business.

### The three clocks of software engineering

In an outcome-driven engineering organization, we should distinguish between three fundamentally different measures of time:

- **Feature Time to Code Complete (FTTCC):** The elapsed time between prioritizing an initiative and completing its implementation.
- **Feature Time to Ship (FTTS):** The elapsed time between prioritizing an initiative and making it available to its intended initial audience.
- **Feature Time to Validated Outcome (FTTVO):** The elapsed time between prioritizing an initiative and obtaining sufficient evidence to evaluate its intended outcome.

Each measures a different layer of organizational capability.

FTTCC measures implementation latency.

FTTS measures delivery latency.

FTTVO measures learning and validation latency.

![Three intervals begin at prioritization and end at code completion, delivery and outcome evaluation respectively.](images/essay-01/figure-05.webp)

_Figure 5 — The three clocks of software engineering. AI can dramatically compress implementation latency without proportionally compressing delivery or validation latency. Outcome-driven organizations must distinguish between these three clocks._

Historically, these measures were more closely coupled in organizations where implementation represented a substantial portion of the overall development lifecycle.

AI is beginning to decouple them.

An organization may reduce implementation time by an order of magnitude while experiencing only marginal improvements in delivery or validation time.

Consider the following hypothetical example:

Implementation became ten times faster, but the organization’s ability to reach an evidence-based decision improved by considerably less.

This is because the remaining constraints — organizational alignment, code review, deployment, customer adoption, and evidence collection — do not necessarily improve at the same rate.

An outcome-driven organization should therefore optimize not merely for how quickly software can be written, but for how quickly it can convert an identified opportunity into a validated economic decision.

This does not mean minimizing validation time at the expense of statistical rigor or customer safety. Some outcomes require substantial observation periods that cannot responsibly be compressed.

The ultimate measure of engineering efficiency is not how quickly an organization produces code.

It is how efficiently it converts engineering investment into value and learning.

Facebook’s experimentation infrastructure was an early manifestation of this principle.

The opportunity presented by AI is to automate increasingly large portions of the loop.

An outcome-driven engineering system could eventually integrate:

- Business objectives and outcome specifications.
- Product analytics and customer feedback.
- AI planning and coding agents.
- Automated testing and security validation.
- Feature flags and deployment infrastructure.
- Experimentation and causal inference systems.
- Business impact evaluation.

Humans would retain responsibility for defining objectives, evaluating tradeoffs, establishing constraints, and approving consequential decisions.

AI would provide increasingly abundant capacity for exploring and implementing potential interventions.

The result would be an engineering organization that is not merely capable of continuously delivering software, but increasingly capable of continuously discovering how to create value.

## 9. Why ODD is not simply A/B testing

There is an important limitation to the Facebook analogy.

AI can democratize implementation capacity, but it cannot automatically democratize statistical power.

Facebook’s massive user population allowed it to evaluate many product changes through controlled experiments. A B2B SaaS company with 30 enterprise customers does not operate under the same conditions.

Running an A/B test is not always practical, statistically meaningful, or even appropriate.

Outcome-Driven Development must therefore be broader than experimentation in the narrow statistical sense.

Different outcomes require different forms of evidence.

| Context                    | Potential validation approach                            |
| -------------------------- | -------------------------------------------------------- |
| Consumer application       | Randomized controlled experiments                        |
| Enterprise SaaS            | Paid pilots, design partnerships, staged rollouts        |
| Early-stage startup        | Customer discovery and willingness-to-pay tests          |
| Internal business software | Operational efficiency measurements                      |
| Infrastructure             | Cost, latency, availability, and capacity benchmarks     |
| Security engineering       | Threat modeling, control validation, and risk assessment |
| Long-term innovation       | Leading indicators and staged investment decisions       |

These methods do not all provide the same strength of causal evidence. An observed improvement after a deployment, for example, is not necessarily proof that the deployment caused it.

The rigor of validation should be proportional to the uncertainty, cost, and consequences of the decision.

The principle is not that every engineering initiative must be subjected to an A/B test.

The principle is that every meaningful engineering initiative should have an explicit theory of value and an appropriate mechanism for evaluating it.

## 10. The changing role of the software engineer

The adoption of ODD has implications beyond the development lifecycle.

It changes what organizations should expect from engineers.

Historically, functional specialization was an economically rational response to the complexity of building software.

Product managers identified requirements. Designers translated those requirements into experiences. Engineers implemented them. Analysts evaluated their performance.

These boundaries allowed individuals to specialize in different components of a costly and complex production process.

AI may reduce some of the execution constraints that made such specialization necessary.

An engineer with sufficient product judgment and domain expertise can increasingly participate in customer discovery, design, implementation, analytics, and experimentation.

The most valuable engineers may therefore be those capable of owning outcomes across these traditional functional boundaries.

Their responsibilities increasingly resemble those of a founder:

- Understanding customer problems.
- Identifying economically valuable opportunities.
- Allocating limited resources.
- Making technical and commercial tradeoffs.
- Executing through human and AI capabilities.
- Evaluating results and adapting strategy.

This does not mean every engineer must become a product manager, nor does it eliminate the need for deep technical specialization.

It means that the ability to connect technical decisions to real-world outcomes becomes increasingly valuable as implementation capacity becomes more abundant.

The role evolves from implementing solutions to owning problems.

However, outcome ownership should not be confused with guaranteeing a particular result.

Customer behavior, market conditions, and competitive dynamics are not entirely within the control of an individual engineer.

An outcome owner is accountable for the quality of the hypotheses pursued, the rigor of their execution, the evaluation of the resulting evidence, and the decisions made in response.

A well-designed experiment that invalidates a hypothesis can be a successful engineering investment if it prevents a substantially larger misallocation of resources.

There are three legitimate conclusions to an outcome-driven experiment:

An organization that rewards only positive experimental results will eventually incentivize predictable initiatives, selective reporting, and risk avoidance.

An organization that rewards disciplined value discovery can encourage individuals to pursue ambitious opportunities while remaining accountable for how organizational resources are allocated.

Outcome ownership does not mean guaranteeing a particular result. It means accepting responsibility for pursuing the outcome, evaluating the evidence, and making the appropriate subsequent decision.

This has potentially profound implications for organizational design, individual productivity, compensation, and the distribution of economic value among employees.

Those implications deserve their own discussion, which I will explore in subsequent essays.

## 11. The failure modes of Outcome-Driven Development

An outcome-driven methodology is not without risks.

In fact, some of its failure modes become more dangerous when paired with highly capable AI systems.

### Goodhart’s Law

When a measure becomes a target, it can cease to be a useful measure.

An organization that optimizes engagement without appropriate constraints might create an addictive but ultimately harmful product.

An AI agent optimizing conversion might discover manipulative patterns that increase short-term revenue while damaging customer trust.

Metrics are imperfect representations of objectives. They should not be confused with the objectives themselves.

### Short-termism

Not all valuable engineering work produces immediately measurable business outcomes.

Architectural investments, security improvements, research, and foundational infrastructure can create substantial long-term value without generating immediate revenue.

An outcome-driven organization must account for different time horizons and recognize the value of preserving future optionality.

### Causal attribution

Business outcomes are influenced by many factors outside the control of an engineering team.

Market conditions, sales activity, pricing changes, seasonality, and competing initiatives can all affect observed metrics.

Outcome evaluation requires intellectual honesty about uncertainty and causality.

### Excessive experimentation

The ability to generate more experiments does not mean that running more experiments is always desirable.

Experiments consume customer attention, operational capacity, and analytical resources. Concurrent interventions can also interact with one another, making their effects difficult to isolate.

Validation capacity must be managed as deliberately as implementation capacity.

### The offense-defense imbalance

AI introduces an asymmetry into the software development lifecycle.

The capacity to produce software can increase substantially faster than the capacity to verify, govern, deploy, and maintain it.

I think of these two capabilities as offense and defense.

Offense represents the organization’s ability to generate and implement potentially valuable interventions.

Defense represents its ability to ensure that those interventions are correct, secure, reliable, maintainable, and aligned with organizational constraints.

Every meaningful increase in offensive capacity must be accompanied by sufficient defensive capacity.

![A widening gap opens between the assurance capacity required by rising production and the capacity available without redesign.](images/essay-01/figure-06.webp)

_Figure 6 — The offense-defense imbalance. When software production capacity grows faster than assurance capacity, organizations accumulate risk. AI-native engineering requires complementary investments in offense and defense._

Otherwise, the organization does not necessarily become more productive. It becomes more capable of introducing unverified changes into increasingly complex systems.

Historically, human code review and manual quality assurance could serve as meaningful defensive mechanisms because software production was constrained by human implementation capacity.

As that constraint weakens, defensive mechanisms must increasingly become automated, evidence-driven, and proportional to risk.

This does not mean abandoning human oversight. It means allocating human judgment to the changes and decisions where it creates the greatest value.

If implementation becomes cheap but maintenance remains expensive, organizations may also accumulate complexity faster than ever before.

Reliability, security, maintainability, and architectural coherence must therefore remain explicit constraints on the pursuit of business objectives.

Outcome-Driven Development must optimize for sustainable value creation, not merely the speed at which interventions can be introduced.

The goal is not maximum software production.

The goal is maximum sustainable economic impact.

### Optimizing the existing business at the expense of discovering new ones

Some of the most important innovations emerge from exploring opportunities that cannot yet be represented by a reliable metric.

A rigid interpretation of ODD could discourage fundamental research or ambitious product bets.

The methodology must accommodate exploratory work, uncertainty, and learning as legitimate outcomes.

ODD should not become a system for blindly maximizing measurable quantities.

It should become a system for making better decisions about the allocation of engineering capacity.

## 12. Is Outcome-Driven Development actually new?

No, not in its underlying principles.

Many of the ideas described here already exist across several established disciplines:

- Lean Startup and validated learning.
- Outcome-Driven Innovation.
- Hypothesis-driven development.
- Evidence-based product management.
- Objectives and Key Results.
- Online controlled experimentation.
- Continuous delivery and observability.

Facebook and other leading technology companies have practiced many of these principles for years.

The argument is not that the software industry has been unaware of the importance of outcomes.

The argument is that the relative economics of software development are changing sufficiently to make outcomes the dominant organizing principle.

Previously, an organization could be relatively successful by being exceptionally good at implementing predetermined requirements.

In an environment where implementation capacity is increasingly accessible, that advantage becomes less differentiated.

Organizations must become exceptionally good at determining which requirements are worth implementing in the first place.

What changes is not the existence of the methodology.

What changes is the competitive cost of failing to adopt it.

## 13. Outcome-Driven Development is recursive

The principles of Outcome-Driven Development should not be limited to the products an engineering organization builds.

They should also apply to the organization itself.

Engineering practices are, fundamentally, hypotheses about how an organization should operate.

Sprint planning is a hypothesis.

Code review policies are hypotheses.

Organizational structures, deployment processes, meeting cadences, and AI adoption strategies are all hypotheses about how resources can be organized to produce better outcomes.

Yet organizations frequently adopt these practices without applying the same empirical discipline they apply to their products.

![Parallel feedback loops apply outcome-driven development to customer problems and organizational practices.](images/essay-01/figure-07.webp)

_Figure 7 — Outcome-Driven Development is recursive. The engineering organization should apply the same empirical discipline to improving its own operating model that it applies to improving its products._

An outcome-driven organization should establish a baseline, identify its primary constraints, formulate hypotheses about how to improve them, introduce controlled interventions where practical, and evaluate the results.

Consider an organization attempting to improve its engineering execution through AI.

Rather than introducing AI tools across every team and subsequently attempting to measure their impact, it could approach the transformation in three phases:

1. **Establish the baseline.** Measure existing delivery latency, quality, organizational constraints, and relevant business outcomes.
1. **Improve engineering fundamentals.** Address existing inefficiencies and introduce proven product engineering practices independently of AI.
1. **Introduce AI-native capabilities.** Redesign workflows around AI-enabled execution and measure the incremental improvements.

These phases need not be strictly sequential. They can overlap, provided the organization makes a deliberate effort to distinguish the effects of different interventions.

Where practical, staggered rollouts, comparable teams, and controlled pilots can strengthen the evidence.

This is particularly important when adopting AI.

Organizations should distinguish between improvements attributable to better engineering fundamentals and improvements attributable to AI-native capabilities.

Otherwise, they risk attributing organizational gains to new technology when those gains may have resulted from correcting pre-existing inefficiencies.

The adoption of Outcome-Driven Development should itself be outcome-driven.

Its success should not be measured by how many teams adopt the methodology, how many outcome specifications are created, or how many AI agents are deployed.

It should be measured by whether the organization becomes more effective at converting engineering capacity into sustainable value.

A methodology that advocates empirical validation should be subject to empirical validation itself.

## 14. A prediction for the next five years

My hypothesis is that, as AI-assisted engineering matures, the most effective software organizations will increasingly exhibit several characteristics.

First, engineering roadmaps will shift from portfolios of features toward portfolios of measurable outcomes.

Second, product analytics and experimentation infrastructure will become more deeply integrated into engineering workflows and AI development environments.

Third, engineering performance will increasingly be evaluated through demonstrated business and customer impact rather than implementation throughput alone.

Fourth, smaller teams will be entrusted with broader ownership of business problems, enabled by increasingly capable AI systems.

Fifth, engineering organizations will increasingly distinguish between implementation latency, delivery latency, and outcome validation latency. Improvements in coding speed alone will become insufficient evidence of organizational productivity.

Sixth, organizations will develop increasingly sophisticated assurance infrastructure to accommodate AI-generated software. Automated evidence, risk-proportional review, and progressive deployment will become important complements to autonomous execution.

Finally, organizations that substantially increase their implementation capacity without improving their discovery, validation, and assurance capabilities will experience diminishing returns on their AI investments.

These are predictions, not inevitabilities.

AI may improve discovery and validation as rapidly as it improves implementation. Technical complexity may continue to impose substantial execution constraints. Some organizations may find that their primary bottleneck is distribution, regulation, customer adoption, or access to capital.

Nevertheless, I believe the direction of the shift is clear enough to warrant reconsidering the principles around which software engineering organizations operate.

We should not merely ask how AI allows us to execute our existing development processes faster.

We should ask whether those processes remain optimal under a fundamentally different set of economic constraints.

## Conclusion

For decades, software engineering has been concerned with overcoming the difficulty of building software.

We developed methodologies to manage complexity, improve correctness, coordinate teams, and accelerate delivery.

These were rational responses to a world in which implementation capacity was scarce.

Facebook and other leading technology companies offered an early glimpse into a different world: one in which engineering capacity was sufficiently abundant that the ability to identify and validate valuable interventions became a central competitive capability.

AI is making aspects of that world accessible to a much broader set of organizations.

But abundant execution capacity does not guarantee abundant value creation.

It creates a new imperative: to become more disciplined about the outcomes toward which that capacity is directed.

**Outcome-Driven Development is not a new idea. What is new is the economic environment that makes it necessary for everyone.**

AI is democratizing the conditions under which the world’s most sophisticated engineering organizations learned to operate.

The rest of the industry must now learn the same lessons.

The competitive advantage of the AI era may not be the ability to build software.

It may be the ability to determine what is worth building, and to prove that it was.

### Further reading

- Eytan Bakshy, Dean Eckles, and Michael S. Bernstein. [Designing and Deploying Online Field Experiments](https://arxiv.org/abs/1409.3174). 2014.
- Ron Kohavi, Roger Longbotham, Dan Sommerfield, and Randal M. Henne. _Controlled Experiments on the Web: Survey and Practical Guide_. 2009.
- Eliyahu M. Goldratt. _The Goal_. 1984.
- Frederick P. Brooks Jr. _The Mythical Man-Month_. 1975.
- Eric Evans. _Domain-Driven Design_. 2003.
- Kent Beck. _Test-Driven Development: By Example_. 2002.
- Eric Ries. _The Lean Startup_. 2011.
- Tony Ulwick. _What Customers Want_. 2005.
- Ronald Coase. _The Nature of the Firm_. 1937.

---

### About the cover

**Plate I — The Concentration of Value.** Optical focusing apparatus.

A convex lens concentrates numerous parallel rays into a single focal point.

The rays represent abundant execution capacity. The lens represents human judgment, directing that capacity toward a meaningful economic outcome.

**Red accent:** the focal point where execution translates into value.

---

_This essay is the first installment of The Economics of AI-Native Execution, a series exploring how artificial intelligence changes the economics of software engineering, organizational design, and human talent._

_Revision 1.1 — Expanded the practical foundations of Outcome-Driven Development to include impact-sized roadmapping, engineering artifact hierarchies, delivery and validation latency, the offense-defense principle, and the recursive application of ODD to engineering organizations themselves._

_Next: [The Falling Marginal Cost of Software — what happens when code stops being scarce?](02-the-falling-marginal-cost-of-software.md)_

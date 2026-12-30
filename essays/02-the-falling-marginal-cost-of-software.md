# The Falling Marginal Cost of Software

_When Code Stops Being Scarce_

![A rotary press produces sheets of varied patterns, with one sheet highlighted in red.](../brand/covers/plate-02.webp)

**The Economics of AI-Native Execution — Part I: The Economics of Software Production (Essay II)**

---

In 1865, the English economist William Stanley Jevons observed something counterintuitive about the relationship between technological efficiency and resource consumption.

Improvements in the efficiency of steam engines had made coal more economically useful. Yet rather than reducing Britain’s aggregate consumption of coal, these improvements helped expand its use.

As the cost of extracting useful work from coal declined, new applications became economically viable. Existing industries expanded. Entirely new industries emerged.

Greater efficiency did not necessarily produce less consumption.

It expanded the frontier of what was economically possible.

This phenomenon would eventually become known as the **Jevons paradox**.

More than a century and a half later, software engineering may be approaching a similar economic inflection point.

Artificial intelligence is reducing the cost of producing software. Applications that previously required teams of engineers can increasingly be developed by much smaller teams. Features that once required weeks of implementation can, under certain conditions, be produced in hours.

The immediate question is how much more productive software engineers will become.

The more interesting question is what happens to the economy when software itself becomes dramatically cheaper to produce.

Historically, reductions in the cost of production have not simply allowed humanity to produce the same things more efficiently.

They have changed what humanity produces, how production is organized, and where economic value accrues.

Software is unlikely to be an exception.

---

## 1. The two marginal costs of software

Software has always possessed an unusual economic characteristic: once developed, it can often be reproduced at a very low marginal cost.

Unlike physical goods, distributing an additional copy of a software application does not necessarily require manufacturing another physical product.

This characteristic helped create one of the most attractive business models in modern economic history.

A software company could invest substantial resources in developing a product and subsequently distribute that product to thousands or millions of customers, spreading its initial development costs across an expanding customer base.

The economics of software were therefore characterized by two very different costs:

- The cost of producing new software.
- The cost of reproducing existing software.

The second was already relatively low, although hosting, inference, support, and other operating costs remain meaningful.

The first remained substantial.

Building new functionality required engineering labor, product discovery, organizational coordination, testing, deployment, and ongoing maintenance.

The marginal cost of producing an additional unit of functionality was sufficiently high that organizations developed elaborate mechanisms for deciding which functionality deserved to exist.

Roadmaps, backlogs, sprint planning, engineering estimates, and prioritization frameworks were all, in part, mechanisms for allocating scarce production capacity.

AI introduces a potentially fundamental change to this economic structure.

It is not merely reducing the cost of distributing software.

It is reducing a significant component of the cost of creating it.

The first economic revolution of software was the reduction in the cost of reproduction.

The second may be the reduction in the cost of production.

---

## 2. The software that never existed

Consider a hypothetical regional logistics company.

The company has a recurring operational problem that could be addressed through a relatively straightforward software application.

Automating the workflow would generate approximately $20,000 in annual economic benefit.

Historically, developing a custom solution might have required an initial investment of $80,000, followed by approximately $10,000 in annual maintenance and operating costs.

Under these assumptions, the investment would require eight years to recover its initial cost.

For a small business operating under uncertainty, that is unlikely to be attractive.

The workflow therefore remains manual.

Not because software cannot solve the problem.

Not because the problem lacks economic value.

But because the cost of producing the software exceeds what the organization is willing to invest.

Now suppose AI-enabled development reduces the initial implementation cost to $8,000, while annual operating and maintenance costs remain unchanged.

|                             | Conventional development | AI-enabled development |
| --------------------------- | -----------------------: | ---------------------: |
| Annual economic benefit     |                  $20,000 |                $20,000 |
| Initial implementation cost |                  $80,000 |                 $8,000 |
| Annual recurring cost       |                  $10,000 |                $10,000 |
| Simple payback period       |                  8 years |             9.6 months |

_Hypothetical example, excluding discounting and uncertainty._

The underlying business problem has not changed.

The value of solving it has not changed.

What has changed is the economic feasibility of producing the solution.

The software moves from something that is technically possible but economically unattractive to something that is economically rational.

Now consider how many workflows, businesses, industries, and individual activities are characterized by similar economics.

Internal reporting systems.

Specialized operational dashboards.

Industry-specific compliance tools.

Custom financial reconciliation workflows.

Software for small businesses that cannot justify conventional development costs.

Personal applications that serve the needs of a single individual.

There is an enormous category of software that has never existed, not because humanity lacked the technical knowledge to build it, but because building it was economically unjustifiable.

AI may begin to unlock this latent demand.

At Eve, the opportunity appeared in an existing backlog. Small fixes competed with architectural work for engineers’ attention. In a March 2026 engineering account, Allen Deng describes delegating suitable tasks to a background agent. Eve attributed 22 percent of its monorepo’s merge requests to that agent.

The economic question is what happened to the marginal item in the backlog. Would the organization now undertake a repair that it had previously been willing to leave unresolved? The share of merge requests identifies the scale of adoption. Answering the economic question also requires the cost of bringing those repairs into service.

---

## 3. The expanding software production frontier

We can formalize this relationship through a simplified investment model.

For a proposed software initiative, its expected net present value can be expressed as:

$$
NPV_i =
-C_{i,0}
+
\sum_{t=1}^{T}
\frac{\mathbb{E}[B_{i,t}-O_{i,t}-R_{i,t}]}{(1+r)^t}
$$

Where:

- `NPV_i` represents the expected net present value of initiative i.
- `i` identifies the individual software initiative being evaluated.
- `t` represents an individual time period.
- `T` represents the expected economic lifetime of the initiative.
- `E` denotes the mathematical expectation over uncertain outcomes.
- `Σ` denotes the summation of discounted economic flows across periods.
- `C_{i,0}` represents the initial implementation cost.
- `B_{i,t}` represents the incremental economic benefit.
- `O_{i,t}` represents ongoing operating and maintenance costs.
- `R_{i,t}` represents expected losses associated with risk.
- `r` represents the discount rate.

An initiative becomes economically attractive when its expected return exceeds the organization’s investment threshold.

AI can move that threshold by reducing implementation costs.

It may also reduce discovery, validation, maintenance, and coordination costs, although these improvements need not occur at the same rate.

Consider an illustrative portfolio of software opportunities:

| Initiative                          | Present value of benefits | Conventional lifecycle cost | AI-enabled lifecycle cost |
| ----------------------------------- | ------------------------: | --------------------------: | ------------------------: |
| Enterprise CRM                      |                       $5M |                       $1.5M |                     $700K |
| Specialized industry platform       |                     $500K |                       $250K |                     $100K |
| Financial reconciliation workflow   |                      $80K |                       $120K |                      $35K |
| Department-specific dashboard       |                      $25K |                        $50K |                      $12K |
| Individual productivity application |                       $5K |                        $15K |                       $2K |

_Illustrative present-value estimates, not empirical measurements._

The first two initiatives were economically viable before AI.

The remaining three become viable only after their assumed production costs decline.

I think of this expanding set of economically viable applications as the **software production frontier**.

![Lower lifecycle costs expand the range of viable software investments.](images/essay-02/figure-01.webp)

_Figure 1 — The expanding software production frontier._

Historically, the frontier favored applications capable of generating sufficient economic value to justify substantial development costs.

This helped concentrate software production around large enterprises, broadly applicable products, and markets capable of supporting significant recurring revenue.

As the frontier expands, software becomes economically viable for progressively smaller markets, organizations, workflows, and individuals.

The consequences may be particularly significant in the long tail of economic activity.

A small manufacturer may develop software specific to its production process.

A medical practice may automate an unusual administrative workflow.

A construction company may build an application tailored to its particular operating model.

An individual may create software that no other person will ever use.

The relevant market for software may no longer need to consist of thousands of customers.

In some circumstances, a market of one may be sufficient.

---

## 4. Jevons paradox and the demand for software

The conventional intuition surrounding automation is that if a task becomes ten times more efficient, society will require approximately one-tenth as much labor to perform it.

This intuition assumes that demand remains constant.

History suggests that demand frequently responds to changes in the cost of production.

The economic concept underlying this relationship is the price elasticity of demand: the degree to which the quantity demanded responds to changes in price.

If the cost of producing software declines, and those savings translate into lower effective prices, the number of economically viable software applications may increase substantially.

Consider a simplified economy that produces 100 software initiatives annually at an average cost of $100,000 per initiative.

Total annual expenditure is $10 million.

Now suppose the cost per initiative declines by 90%.

| Demand expansion | Annual initiatives | Cost per initiative | Total expenditure |
| ---------------- | -----------------: | ------------------: | ----------------: |
| No expansion     |                100 |             $10,000 |               $1M |
| 5x expansion     |                500 |             $10,000 |               $5M |
| 10x expansion    |              1,000 |             $10,000 |              $10M |
| 20x expansion    |              2,000 |             $10,000 |              $20M |

![A 90% cost reduction and tenfold demand expansion leave spending at $10 million.](images/essay-02/figure-02.webp)

_Figure 2 — The economics of demand expansion._

A tenfold improvement in production efficiency does not necessarily imply a tenfold reduction in aggregate expenditure.

If demand expands sufficiently, aggregate expenditure may remain constant or even increase.

This is the economic intuition behind applying Jevons paradox to software production.

It is not a prediction that software demand must increase by any particular magnitude. Nor does Jevons paradox establish that aggregate software expenditure or engineering employment will necessarily rise.

Those outcomes depend on demand elasticity, market saturation, organizational constraints, substitution effects, and the distribution of productivity gains.

Nevertheless, there is a compelling reason to believe that demand for software is not fixed.

Software is a general-purpose mechanism for organizing information, automating processes, coordinating economic activity, and extending human capabilities.

The number of potential applications is extraordinarily large.

Historically, only a fraction of these applications could justify their production costs.

Reducing those costs may not simply allow us to produce today’s software more efficiently.

It may allow us to produce categories of software that have never previously existed.

The future may contain substantially more software, even if producing each individual application requires substantially less human labor.

---

## 5. From horizontal software to markets of one

The historical economics of software production have influenced the architecture of the software industry itself.

Developing software required significant upfront investment. Consequently, companies sought to distribute that investment across large customer populations.

Horizontal software emerged to address common problems across industries.

Customer relationship management.

Project management.

Accounting.

Communication.

Human resources.

The same product could serve thousands of organizations, allowing its development costs to be amortized across a large market.

As software markets matured, vertical software companies emerged to address the specialized requirements of particular industries.

Rather than building a generic CRM, a company could build a CRM specifically for dental practices, insurance agencies, or construction businesses.

The market became smaller, but the product became more relevant.

AI may extend this progression further.

![The minimum viable market shrinks from many industries to one workflow.](images/essay-02/figure-03.webp)

_Figure 3 — The increasing granularity of software._

The economically viable market may move from an industry to an organization, from an organization to a department, and from a department to an individual workflow.

This has potentially profound implications for the traditional build-versus-buy decision.

Historically, purchasing standardized software was often substantially cheaper than developing a customized alternative.

Organizations accepted imperfect workflows because the cost of eliminating those imperfections was too high.

If custom development becomes dramatically cheaper, that trade-off changes.

Some organizations may increasingly choose to build software tailored to their operating models rather than reorganizing their operating models around standardized software.

However, implementation cost is only one component of the build-versus-buy decision.

Commercial software providers also offer reliability, security, compliance, ongoing maintenance, interoperability, network effects, and institutional knowledge.

These capabilities do not disappear simply because customers can generate code.

The future is therefore unlikely to consist exclusively of custom software.

A more plausible outcome is a hybrid architecture in which standardized infrastructure and trusted platforms coexist with increasingly customized application layers.

The economic boundary between standardized and bespoke software moves.

It does not disappear.

---

## 6. The lesson of industrial electrification

When a new technology substantially improves production capacity, the first instinct is often to introduce it into existing production systems.

Industrial electrification provides an instructive historical example.

Many factories in the nineteenth century were organized around centralized sources of mechanical power.

A steam engine drove a system of shafts, belts, and pulleys that distributed power throughout the factory.

The architecture of the factory reflected the architecture of its power supply.

When electric motors became available, one approach was simply to replace the central steam engine with an electric motor.

The energy source changed.

The production system remained largely intact.

The more transformative opportunity emerged when individual machines could be powered independently.

Factories could increasingly organize machinery around the requirements of production rather than the physical constraints of mechanical power transmission.

Factory layouts, material flows, and production processes could be redesigned.

The economic historian Paul David explored this relationship in his 1990 essay, _The Dynamo and the Computer_, examining the importance of complementary organizational changes in realizing the productivity benefits of general-purpose technologies.

The lesson is not that every technology follows an identical historical trajectory.

It is that the architecture of production often reflects the constraints of the technology available when that architecture was established.

Removing a constraint creates an opportunity to redesign the architecture itself.

![Distributed motors allow factory layouts to follow production flow.](images/essay-02/figure-04.webp)

_Figure 4 — From centralized power to distributed production._

Software engineering organizations may be confronting a comparable transition.

Introducing an AI coding assistant into an existing engineering workflow is analogous to replacing a central steam engine with an electric motor.

An individual production step becomes more efficient.

But the surrounding system may remain organized around assumptions that no longer hold.

Requirements still pass through the same organizational handoffs.

Code still waits in the same review queues.

Deployment still follows the same release processes.

Product decisions still occur at the same cadence.

Engineering capacity may increase substantially while organizational throughput improves only marginally.

The larger opportunity is to redesign the production system around the new economics of execution.

**The greatest productivity gains from AI may not come from accelerating individual steps in the software development lifecycle. They may come from redesigning the lifecycle itself.**

---

## 7. Code generation is not software production

There is an important distinction between the cost of generating code and the cost of producing sustainable software.

The total economic cost of a software initiative can be decomposed into several components:

$$
C_{total} =
C_{discovery}
+
C_{implementation}
+
C_{integration}
+
C_{validation}
+
C_{operations}
+
C_{coordination}
+
C_{risk}
$$

Where:

- `C_{total}` represents the total incremental economic cost of the initiative over its evaluation horizon.
- `C_{discovery}` represents the cost of identifying and investigating the opportunity.
- `C_{implementation}` represents the cost of implementing the proposed intervention.
- `C_{integration}` represents the cost of integrating the implementation into existing systems.
- `C_{validation}` represents the cost of establishing technical correctness and evaluating economic outcomes.
- `C_{operations}` represents the cost of operating, maintaining, and supporting the resulting software.
- `C_{coordination}` represents the cost of aligning contributors, communicating requirements, and managing dependencies.
- `C_{risk}` represents expected economic losses associated with adverse events.

These costs respond differently to technological improvements.

Consider the following hypothetical software initiative:

| Cost component              | Conventional | AI-enabled |
| --------------------------- | -----------: | ---------: |
| Discovery and specification |         $15K |       $12K |
| Implementation              |         $40K |        $4K |
| Integration                 |         $10K |        $5K |
| Validation                  |         $10K |        $6K |
| Operations and maintenance  |         $20K |       $16K |
| Coordination and risk       |          $5K |        $5K |
| **Total**                   |    **$100K** |   **$48K** |

![Implementation costs fall 90% while total costs fall from $100,000 to $48,000.](images/essay-02/figure-05.webp)

_Figure 5 — The changing cost structure of software._

Implementation costs decline by 90%.

Total lifecycle costs decline by only 52%.

This resembles the intuition behind Amdahl’s law in computer science: the improvement achievable by accelerating one component of a system is constrained by the components that remain unchanged.

If implementation accounts for 40% of the total economic cost of producing software, eliminating implementation costs entirely would still leave 60% of the original costs, assuming all other components remain constant.

This is a simplified model. In practice, the components are interdependent.

Cheaper implementation can enable better experimentation, automated validation, and more efficient maintenance. It can also introduce additional complexity, integration costs, and security risks.

The important observation is that productivity improvements at one stage do not automatically translate into equivalent improvements across the entire production system.

In Essay I, I introduced the distinction between three measures of engineering latency:

- Feature Time to Code Complete.
- Feature Time to Ship.
- Feature Time to Validated Outcome.

These measures reflect different layers of organizational capability.

An organization can become extraordinarily efficient at producing code while remaining inefficient at deploying software, learning from customers, and generating economic value.

As implementation becomes cheaper, the relative importance of these remaining constraints increases.

The bottleneck migrates.

METR’s randomized study of experienced open-source developers illustrates why the boundary around that cost matters. On familiar repositories, the developers took 19 percent longer to finish assigned tasks when permitted to use early-2025 AI tools. A subsequent update described selection and measurement problems that limited conclusions about newer tools.

Generating another candidate solution can become cheaper while obtaining an acceptable implementation remains expensive. The economically relevant comparison includes the work required to evaluate, correct, integrate, and maintain the result.

---

## 8. The economics of overproduction

Industrial production offers another important lesson.

One of the central principles of the Toyota Production System is that producing more than is required creates waste.

Overproduction consumes resources, increases inventory, obscures problems, and introduces additional downstream costs.

This principle is particularly interesting when applied to software.

Software does not accumulate in warehouses.

It accumulates in codebases.

Every additional feature introduces some combination of maintenance obligations, architectural dependencies, security exposure, operational requirements, and cognitive complexity.

Even well-engineered software can contribute to aggregate organizational complexity.

Suppose an organization previously produced 100 features annually.

AI enables it to produce 1,000.

Assume that each new feature is individually well-designed and that the organization maintains its existing quality standards.

The organization may still accumulate substantially more complexity than before.

More interactions between components.

More dependencies.

More product behavior to understand.

More functionality to support.

More decisions that future engineers must account for.

I think of this phenomenon as **complexity debt**.

Unlike conventional technical debt, which is often associated with compromises in implementation quality, complexity debt can accumulate even when individual implementations are technically sound.

Its source is the aggregate burden of maintaining an expanding system.

The distinction is not absolute. Complexity debt and technical debt overlap, and software engineering literature has long examined the costs of unnecessary complexity.

What changes in an environment of abundant execution is the rate at which these costs can accumulate.

The economics of software production may therefore become increasingly asymmetric.

Creating software becomes cheap.

Owning software remains expensive.

An organization that maximizes its production capacity without considering the economic burden of what it produces may become less efficient over time.

This creates an interesting inversion.

As the ability to create software becomes more abundant, the ability to avoid creating unnecessary software becomes more valuable.

Deletion, consolidation, simplification, and restraint may become increasingly important forms of engineering contribution.

---

## 9. Where economic value accrues

When a previously scarce input becomes abundant, competitive advantage tends to migrate toward complementary resources that remain scarce.

Software implementation has historically been an important source of competitive differentiation.

An organization capable of building sophisticated software faster than its competitors possessed a meaningful advantage.

That advantage does not necessarily disappear with AI.

But if implementation capabilities become more broadly accessible, implementation alone becomes less sufficient as a source of durable differentiation.

The economic question becomes: what remains scarce?

### Distribution

Producing a product does not create demand for it.

Customer relationships, brand recognition, distribution channels, and access to markets may become relatively more valuable as the number of competing products increases.

### Proprietary information

Organizations with access to unique operational data, customer behavior, and domain-specific information may be able to produce more valuable software than competitors with access to equivalent development tools.

### Domain expertise

Understanding a business problem is different from implementing a solution.

Deep knowledge of an industry, its constraints, its customers, and its economic incentives can remain difficult to acquire even when software development becomes easier.

### Trust

Reliability, security, institutional credibility, and regulatory compliance are accumulated capabilities.

They cannot necessarily be reproduced at the same rate as software functionality.

### Network effects

Some products become more valuable as participation increases.

Replicating their functionality does not automatically replicate the network that makes them valuable.

### Judgment

Perhaps most importantly, organizations must decide which opportunities to pursue, which hypotheses to test, and which investments to abandon.

When execution capacity is scarce, much of the organizational challenge is obtaining sufficient capacity to pursue valuable opportunities.

When execution capacity becomes abundant, the challenge increasingly becomes identifying which opportunities deserve that capacity.

This suggests a shift in the relative sources of competitive advantage.

| Capability                       | Potential change in relative importance |
| -------------------------------- | --------------------------------------- |
| Routine implementation           | Declines                                |
| Specialized technical expertise  | Remains significant                     |
| Distribution and customer access | Increases                               |
| Proprietary information          | Increases                               |
| Domain expertise                 | Increases                               |
| Trust and assurance              | Increases                               |
| Judgment and capital allocation  | Increases                               |
| Ability to learn from the market | Increases                               |

These are directional hypotheses, not universal predictions.

AI may also improve discovery, judgment, and validation. Specialized technical expertise may become more valuable precisely because software systems grow more complex.

Nevertheless, the broader economic principle remains useful.

Competitive advantage is unlikely to reside indefinitely in a capability that becomes widely accessible.

---

## 10. The changing economics of company formation

The declining cost of software production also changes the economics of entrepreneurship.

Consider a hypothetical software business capable of generating $500,000 in annual recurring revenue.

Under conventional development economics, the market might be too small to support the engineering, product, and operational resources necessary to build and maintain the product.

If the same business can be operated by a much smaller team, its economic attractiveness changes.

Markets previously considered too small may become viable.

This could increase the number of profitable, specialized software businesses.

It may also reduce the amount of capital required to establish them.

However, lower barriers to entry create a corresponding competitive challenge.

If it becomes easier for one entrepreneur to enter a market, it becomes easier for others to enter the same market.

The cost of starting a software company may decline faster than the cost of establishing a defensible software company.

These are fundamentally different activities.

The former requires producing a product.

The latter requires establishing a sustainable mechanism for creating and capturing economic value.

AI may democratize company formation while intensifying competition for customers, distribution, trust, and differentiated information.

The result could be an economy containing substantially more software companies, many of which operate at smaller scales, while durable competitive advantage becomes increasingly dependent on assets beyond software implementation itself.

---

## 11. What happens to software engineering labor?

The distinction between software production and software engineering employment is important.

An increase in the amount of software produced does not necessarily imply an increase in the number of people employed to produce it.

A simplified model of aggregate engineering labor demand is:

$$
L = Q \times H
$$

Where:

- `L` is the aggregate quantity of human engineering labor.
- `Q` is the number of software initiatives produced.
- `H` is the average human engineering effort required per initiative.

If the human effort required per initiative declines by 90%, the number of initiatives must increase tenfold for aggregate human labor demand to remain unchanged.

| Expansion in software production | Human labor per initiative | Aggregate labor demand |
| -------------------------------- | -------------------------: | ---------------------: |
| 1x                               |            10% of baseline |        10% of baseline |
| 5x                               |            10% of baseline |        50% of baseline |
| 10x                              |            10% of baseline |       100% of baseline |
| 20x                              |            10% of baseline |       200% of baseline |

This model deliberately abstracts away from wages, skill composition, organizational changes, and the emergence of new categories of work.

Its purpose is to demonstrate that the relationship between productivity and employment is not mechanically determined.

The number of software engineers employed in the future will depend partly on how rapidly the demand for software expands relative to the decline in human labor required to produce it.

But aggregate employment is only one dimension of the transformation.

The composition of engineering work may change substantially.

Less time may be devoted to routine implementation.

More time may be devoted to problem discovery, architectural decisions, system integration, assurance, experimentation, and the orchestration of autonomous execution.

The relative economic contribution of different individuals may also change.

If an individual with exceptional judgment can direct substantially more execution capacity than was historically possible, the distribution of economic value among engineers may become increasingly uneven.

Alternatively, AI may democratize capabilities previously concentrated among exceptional individuals, compressing differences in productivity.

These competing possibilities deserve independent examination.

I will return to them in subsequent essays on individual leverage, human talent, and the economics of employment.

---

## 12. From scarce execution to scarce direction

In the first essay of this series, I argued that Outcome-Driven Development is becoming increasingly necessary because AI is democratizing the production conditions under which the world’s most sophisticated engineering organizations learned to operate.

The economic argument developed here explains why.

As the cost of producing software declines, the number of economically plausible interventions expands.

An organization may be able to pursue ten different approaches to improving customer activation where it previously had the capacity to pursue only one.

It may be able to build specialized applications for dozens of operational workflows that previously remained manual.

It may be able to introduce hundreds of product improvements annually.

But the expansion of possibilities creates a new allocation problem.

Which opportunities should be pursued?

Which hypotheses deserve investment?

Which software should be maintained?

Which experiments should be terminated?

Which capabilities contribute to durable competitive advantage?

The capacity to execute is only economically useful when it is directed toward valuable objectives.

This is why the falling marginal cost of software does not diminish the importance of product strategy, engineering leadership, or organizational judgment.

It may increase their importance.

The roadmap becomes less like a schedule for allocating scarce implementation capacity and more like a portfolio of investments competing for organizational attention, assurance capacity, and opportunities to learn.

The central managerial challenge shifts from maximizing the utilization of engineering resources toward maximizing the economic return generated by those resources.

**The ability to say no becomes more valuable as the ability to say yes becomes cheaper.**

---

## 13. Predictions for the next five years

If the economic mechanisms described in this essay are directionally correct, I would expect several developments over the coming years.

First, the quantity and diversity of software produced will expand substantially, including applications that serve very small markets, organizations, and individual workflows.

Second, the human implementation effort required for many categories of software will decline, although improvements in total lifecycle costs will be less uniform.

Third, the economic boundary between standardized commercial software and custom-developed software will shift, creating opportunities for increasingly specialized application layers.

Fourth, organizations that introduce AI into existing production systems without redesigning those systems will realize only a portion of the potential productivity gains.

Fifth, aggregate software complexity will become an increasingly important organizational concern. The ability to govern, consolidate, maintain, and retire software will become a more visible source of economic value.

Sixth, software companies will increasingly seek competitive differentiation through complementary assets such as distribution, proprietary information, trust, domain expertise, and network effects.

Finally, organizations will place greater emphasis on measurable outcomes and disciplined capital allocation as the number of economically plausible software investments expands.

These predictions are conditional.

If AI-enabled development does not produce sustained reductions in lifecycle costs, if demand for additional software proves relatively inelastic, or if organizational and regulatory constraints prevent the expansion of production, the transformation may be substantially more limited.

Similarly, if AI improves discovery, judgment, and validation as rapidly as it improves implementation, the migration of scarcity may follow a different trajectory.

The purpose of these predictions is not to establish inevitabilities.

It is to identify economic mechanisms that can be examined against subsequent evidence.

## 14. From theory to practice

### Reprice one deferred improvement

Choose a small improvement previously deferred because the expected benefit could not justify the effort. Recover the original estimate and the reason for deferral. If the original estimate is missing, record a range before beginning.

Set aside up to ninety minutes for a reversible implementation in an approved development environment. Include setup and verification in that allowance. Stop at the limit even if the result is incomplete.

Record the time spent, any incremental tooling cost, and the work still required for review, release, and maintenance. Compare that full estimate with the team’s original threshold for proceeding.

Suppose a frequent export problem costs support an estimated two hours each month. The team will accept a repair that recovers its human effort within three months. That leaves at most six hours for the repair, assuming it eliminates the problem and introduces no recurring work. If the prototype consumes one hour and review and rollout require another seven, the proposal still misses the threshold.

Reopen the item when conservative assumptions support it. Leave it deferred when even favorable assumptions fail. Where the range straddles the threshold, investigate the assumption most likely to change the decision. The exercise ends with a revised estimate and a disposition, usually within one to three working days.

---

## Conclusion

The history of technological progress is not simply a history of producing existing goods more efficiently.

It is a history of expanding what can be produced, reorganizing the systems through which production occurs, and changing the relative value of the resources involved.

The first revolution in software economics was the dramatic reduction in the marginal cost of reproduction.

The second may be the dramatic reduction in the marginal cost of production.

The implications extend beyond engineering productivity.

They affect which markets become economically viable, how companies are formed, how organizations allocate resources, which capabilities create competitive advantage, and how human talent contributes to economic value.

The world may not need less software.

It may need substantially more of it.

But it will increasingly need people and organizations capable of determining which software should exist.

**When everyone can build software, the ability to build software is no longer a sufficient competitive advantage.**

---

### Further reading

- William Stanley Jevons, _The Coal Question_ (1865).
- Ronald Coase, _The Nature of the Firm_ (1937).
- Gene Amdahl, _Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities_ (1967).
- Eliyahu Goldratt and Jeff Cox, _The Goal_ (1984).
- David Teece, _Profiting from Technological Innovation_ (1986).
- Frederick Brooks, _No Silver Bullet: Essence and Accidents of Software Engineering_ (1987).
- Paul David, _The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox_ (1990).
- W. Brian Arthur, _Increasing Returns and the New World of Business_ (1996).
- Carl Shapiro and Hal Varian, _Information Rules_ (1998).
- Taiichi Ohno, _Toyota Production System: Beyond Large-Scale Production_ (English edition, 1988).

---

### About the cover

**Plate II — The Expansion of Production.** Industrial rotary printing press.

A narrow stream of blank paper enters a printing press and emerges as an expanding collection of increasingly diverse printed sheets.

As the marginal cost of software production falls, a greater number and variety of applications become economically viable.

**Red accent:** a newly viable economic opportunity.

---

_This essay is part of The Economics of AI-Native Execution, an ongoing inquiry into the relationship between intelligence, production, and economic value._

### Empirical evidence

Appendix A — Evidence from Industry collects the case studies, counterevidence, and open questions behind the ten essays in The Economics of AI-Native Execution.

_Previous: [Outcome-Driven Development: What Facebook Knew Before AI](01-outcome-driven-development.md)._

_Next: [The Code Supply Chain — Engineering in an Age of Abundant Code](03-the-code-supply-chain.md)._

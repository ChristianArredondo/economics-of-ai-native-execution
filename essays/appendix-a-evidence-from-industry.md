# Appendix A — Evidence from Industry

*An empirical examination of the changing economics of software production*

![A comparison microscope brings two specimens into view, one marked with a red dot.](../brand/covers/plate-a.webp)

**The Economics of AI-Native Execution · Research Appendix · December 2026 edition**

---

In October 2026, Linear closed 1,182 pull requests without merging them. A year earlier, it had closed 251.

One reading of those figures is that the company had become considerably better at producing work it would eventually throw away.

There is another possibility. In its account of how engineering practices changed, Linear describes building several working versions of a feature so that colleagues can examine the tradeoffs before choosing an approach. Under those circumstances, the company might have obtained precisely what it wanted from an implementation by the time it discarded it.

The count alone cannot distinguish between the two explanations.

That difficulty runs through the ten essays in The Economics of AI-Native Execution. The introduction of AI into software production has made some changes unusually visible. We can count how many contributions an agent authors, how often a second engineer reviews them, and how many reach production. We have considerably less information about the decisions those contributions improved or the costs they imposed elsewhere.

This appendix examines five cases in which we can begin to make those distinctions. It will also keep a record of where the evidence falls short and where it gives us reason to reconsider the argument.

## 1. The nature and limitations of the evidence

Three questions recur throughout the series.

**What can the organization produce?** How much work can it undertake, and who can participate?

**What does that work cost?** How much time and money go into implementation, verification, coordination, maintenance, and recovery from mistakes?

**What changes as a consequence?** Does the work improve a customer outcome, reduce an operating cost, or resolve an uncertainty that affects a subsequent decision?

The available evidence is strongest on the first question. The distinction matters because an organization can increase its output while its cost per useful result rises.

| ID | Organization or study | Observation period / publication | Mechanism examined | Evidentiary character |
| --- | --- | --- | --- | --- |
| E01 | Facebook — PlanOut | 2014 | Infrastructure for systematic product experimentation | Published technical research with deployed field experiments |
| E02 | Eve — WALL-E | Published March 2026 | Agentic production, verification, and reusable knowledge | First-party engineering account |
| E03 | Grok Bot team — Lauren Tan, SpaceXSI | June–October 2026; conference talk in 2026 | Production and assurance at increasing scale | Practitioner presentation with internal metrics |
| E04 | Linear — Code review | January–November 2026 | Adaptation of review, participation, and exploratory production | Company-reported operational data |
| E05 | METR — Developer productivity | February–June 2025; follow-up February 2026 | Total task time and the limitations of AI-assisted productivity measurement | Randomized trial and qualified subsequent research |

These cases were selected for the economic questions they illuminate. They cannot establish how common the practices are across the industry.

The sources also differ in what they can establish. An engineering team can describe its own operating decisions in considerable detail. Establishing what would have happened under an alternative arrangement requires a credible comparison. The randomized study in A.5 supplies one for a particular population of developers, set of tasks, and generation of tools.

## 2. Industry observations

### A.1 — Facebook and the industrialization of experimentation

*Related essays · I, VI, IX, X*

Long before contemporary coding agents, Facebook faced a problem familiar to anyone who has tried to run a succession of product experiments. Each new idea required decisions about who would see which version, what behavior to observe, and how the experiment would coexist with others already underway.

In 2014, Eytan Bakshy, Dean Eckles, and Michael Bernstein described PlanOut, a language that allowed researchers to specify experimental designs separately from the application code. Their paper describes two large field experiments at Facebook and a way of managing experiments running in parallel.

Consider what becomes reusable under this arrangement. A team investigating a new product question can draw on infrastructure built to answer earlier ones. It still has to choose a meaningful outcome, construct an informative comparison, and interpret the result. Some of the engineering work required to conduct that comparison has already been done.

This is the historical starting point for Outcome-Driven Development. The practices described in Essay I were economically useful well before AI made it easier to generate alternative implementations.

The open question is how widely those economics now apply. A small company may be able to build five versions of a feature in an afternoon and still lack the traffic to distinguish their effects through a controlled experiment. For that company, observing a handful of customers attempt the task may be the more informative use of its next afternoon.

PlanOut documents a capability. The paper leaves open the return on Facebook’s investment in that capability and the conditions under which another organization should make a comparable one.

**Primary source:** Eytan Bakshy, Dean Eckles, and Michael S. Bernstein, [*Designing and Deploying Online Field Experiments*](https://doi.org/10.1145/2566486.2567967), WWW 2014. [Research record and abstract](https://ai.meta.com/research/publications/designing-and-deploying-online-field-experiments/), dated April 11, 2014.

### A.2 — Eve and the accumulation of organizational knowledge

*Related essays · II, III, IV, IX, X*

In March 2026, Allen Deng described a recurring problem at Eve. Straightforward fixes waited in the backlog while engineers attended to more demanding work. The company developed a background agent called WALL-E that could take a request through Slack, run the application in an isolated environment, exercise the change, and return a merge request with a working preview.

Eve attributed 22% of the merge requests in its monorepo to WALL-E. Of that subset, 53% reportedly reached a reviewable result without further human iteration. The distinction between the two percentages matters. Human beings still selected work, and the workflow included approval.

The most interesting part of the account concerns what happened after a task was finished.

In one example, a missing database migration led to a lengthy investigation of a test failure. The agent recorded a reminder in a repository instruction file so that a future session could avoid repeating the investigation.

An individual engineer might have acquired the same knowledge through experience. Once recorded alongside the code, the lesson became available to someone else performing a similar task. The potential return on the investigation extended beyond the original fix.

That is a modest example of what Essay X calls organizational capital. It also illustrates how such capital can depreciate. A change to the build process may leave the instruction obsolete. Every subsequent contributor who follows it then incurs a cost.

To estimate the value of this practice, I would want to know how often the same failure recurred, how much time the instruction saved, and what it cost to keep the guidance accurate. The share of merge requests written by the agent cannot answer those questions.

**Primary source:** Allen Deng, [*WALL-E at Eve: An Always-On Agent That Actually Ships*](https://www.eve.legal/engineering/wall-e-at-eve-an-always-on-agent-that-actually-ships), Eve Engineering, March 19, 2026.

### A.3 — Grok Bot and the economics of assurance

*Related essays · II, III, IV, VI, IX, X*

In her 2026 AI Engineer presentation, Lauren Tan described a choice that arises whenever an engineer leaves the same comment on successive code reviews. The engineer can continue correcting each occurrence, change the interface to make the error difficult to express, or write a check that catches it automatically.

The economics of that choice change with the frequency of the error. A correction that takes a minute may justify very little engineering investment when it occurs twice a year. The same correction repeated across hundreds of proposed changes can justify redesigning an interface.

Tan described months of work on architectural constraints and verification before the team expanded its use of automated task initiation and repair. The conference slide notes at 13:30–14:35 give two figures that belong alongside one another.

| Metric | Earlier observation | Later observation |
| --- | ---: | ---: |
| Monthly team merged PRs | 809 (June 2026) | 10,926 (October 2026) |
| Contributors with at least one PR that month | 15 (June) | 227 (October) |
| Cold launch latency | 2,304 ms (May comparison) | 1,395 ms (later measurement) |
| Window resizing latency | 3.0 ms | 6.9 ms |
| Idle memory usage | 488 MiB | 545 MiB |

The population contributing to the product grew faster than the number of merged changes. Someone who submitted one fix counts as a contributor alongside someone who worked on the client full time. Neither the aggregate count nor a simple division by contributors gives us a reliable estimate of labor productivity.

Tan also reported that the share of changes reverted had settled near 0.5%. A defect corrected in a subsequent pull request would escape that measure. The client performance data give a more direct view of some consequences for users. Cold launch time improved from 2,304 to 1,395 milliseconds in the comparison with May. Window resizing time increased from 3.0 to 6.9 milliseconds, and idle memory use rose from 488 to 545 MiB.

Essay IV argues that assurance can expand productive capacity. This account shows how engineers attempted to achieve that result. The economic assessment would also have to include the cost of building and operating the checks, the failures they missed, and the relative significance of the performance changes to customers.

**Primary source:** Lauren Tan, [*All Code Is Slop (Except Mine)*](https://www.youtube.com/watch?v=O_zcc6Xl12g), AI Engineer CODE 2026. [Conference presentation notes and transcript access](https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine). See 13:30–14:35 for throughput, contributor counts and performance; 15:31–16:06 for the order of automation. Notes and slide descriptions were reviewed, not the live video stream.

### A.4 — Linear and the reallocation of human attention

*Related essays · I, II, IV, V, VI, IX, X*

At Linear, the engineer responsible for a change increasingly found themselves reviewing an agent’s implementation. A second engineer would then review the same work. Both might use agents to help them.

The company had changed how it produced software while retaining a review process designed around an earlier division of labor.

In Code Review at Linear, the engineering team describes introducing an initial agent review and giving authors discretion to merge eligible changes themselves. Sensitive work, including changes to authentication and deployment configuration, continued to require an independent human reviewer.

| Metric | Earlier observation | Later observation |
| --- | ---: | ---: |
| Monthly PRs merged to master | 2,111 (January 2026) | 5,341 (October 2026) |
| Human authors in monthly comparison | 58 (January) | 71 (October) |
| Monthly merged PRs per human author (published series) | 36 (January) | 72 (October) |
| Monthly review requests per human author | 85 (June) | 54 (October) |
| Monthly PRs closed without merging | 251 (October 2025) | 1,182 (October 2026) |
| Merged PRs without an additional human reviewer | 14% (July) | 53% (October) |

The last row still includes review by the author. The decline in requests for additional review tells us something about how the company allocated attention. It leaves unanswered how many hours engineers spent examining more complex changes, supervising agents, or correcting problems after deployment.

Linear’s account also bears on an observation in Essay V. Between September and November, designers authored 525 merged pull requests. Contributors grouped under product and other roles authored another 61. Both groups received additional human review more frequently than engineers did. The ability to participate in implementation had crossed professional boundaries while the allocation of oversight continued to vary.

Then there are the 1,182 pull requests with which this appendix began.

Imagine that a team builds two versions of an onboarding flow. In the first, a customer has to invite a colleague before seeing the product. In the second, the customer can explore a populated example immediately. A short observation session reveals that a prospective buyer needs permission to invite a colleague and cannot proceed alone.

The team discards the first version. It also revises its assumptions about who can complete onboarding, changes its sales demonstration, and avoids extending the invitation requirement to another product.

This is a hypothetical example. Linear’s published figures cannot tell us how frequently anything like it occurred. They suggest a useful question for the next investigation. Which decisions changed because someone built the version that was eventually discarded?

**Primary source:** Tim Qi, Lukas Eipert, Maciek Pękala, and Dima Zaytsev, [*Code Review at Linear*](https://linear.app/data/code-review), 2026. See [the new review process](https://linear.app/data/code-review#the-new-way) and the subsequent discussion of reversibility and exploratory implementation.

### A.5 — METR and the limitations of AI-assisted productivity

*Related essays · II, IV, VI, IX, X*

In a randomized study published in July 2025, METR examined 16 experienced open-source developers working on 246 tasks in repositories they knew well. Researchers randomly assigned tasks to conditions in which developers could or could not use AI tools.

Before beginning, the developers expected access to AI to reduce completion time by 24%. After completing the work, they still estimated that it had saved them 20%.

Tasks took 19% longer when AI was permitted. The reported confidence interval ranged from 2% to 39% longer.

This result places a real constraint on the argument in Essay II. Even if generating a candidate solution becomes inexpensive, the developer still has to supply context, inspect the result, and integrate it into a working system. In this setting the overall time comparison favored the developers working without AI. The study does not isolate a single explanation for the slowdown.

The February 2026 follow-up illustrates a further difficulty. Some developers had become reluctant to participate if doing so meant working without AI. Others ran agents concurrently while attending to unrelated tasks. Both developments complicated attempts to measure the effect of newer tools. The researchers cautioned against drawing a firm estimate from the later results.

The original finding should remain in the record. It establishes that experienced developers can be systematically mistaken about the direction of a productivity change in their own work. That is an important reason to measure outcomes even when the people doing the work are confident that a new method is helping.

**Primary sources:** Joel Becker, Nate Rush, Beth Barnes, and David Rein, [*Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity*](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), July 10, 2025; [February 24, 2026 follow-up and revised experiment design](https://metr.org/blog/2026-02-24-uplift-update/).

## 3. The relationship between evidence and theory

The table below records how far the evidence in this edition reaches. Each row refers to the corresponding essay in The Economics of AI-Native Execution.

| Essay | Current assessment |
| --- | --- |
| I · Outcome-Driven Development | Facebook and Linear illustrate ways to evaluate alternatives. The return on wider adoption remains open. |
| II · The Falling Marginal Cost of Software | The evidence is mixed. Expanded output in several teams coexists with a measured slowdown in METR’s setting. |
| III · The Code Supply Chain | Eve and Grok Bot document shared production environments. Their net operating savings remain unmeasured here. |
| IV · The Economics of Engineering Quality | Grok Bot and Linear illustrate how verification and review can change with volume. The full costs of failure and prevention are missing. |
| V · The Rise of the Mini-Founder | Linear documents cross-functional authorship. The extent of delegated product authority remains unclear. |
| VI · Measuring Engineering in the AI Era | METR directly documents a gap between perceived and measured performance. The value of exploratory work requires evidence about subsequent decisions. |
| VII · The Power Law of Human Talent | No case here establishes the distribution of individual economic contribution. |
| VIII · Why Engineers Will Negotiate Like Professional Athletes | No case here directly examines employment guarantees, bargaining power, or negotiated buyouts. |
| IX · From AI-Assisted to AI-Native | Eve, Linear, and Grok Bot document changes to the way work is organized. Their separate contribution to performance remains uncertain. |
| X · The AI-Native Enterprise | The cases illustrate parts of the proposed operating model. Its effect on enterprise performance remains an open question. |

## 4. The emerging pattern

Eve and Linear describe two different ways of putting knowledge to work.

At Eve, an investigation leaves behind an instruction that may change what a future contributor does. At Linear, a working implementation can change what a team decides to pursue. One reduces the cost of repeating an activity. The other may eliminate the reason to repeat it at all.

The distinction becomes important when the same problem appears in both forms.

Suppose an engineering team receives a steady stream of requests to repair failed invitations. It can give an agent the context and tools required to resolve those requests quickly. It can also investigate why so many customers need to send invitations before they can use the product.

If the invitation is essential, reliable automation may be valuable. If customers can accomplish their objective without that step, removing it may eliminate a category of work the team has just become exceptionally good at performing.

The second decision requires evidence about customers. The first requires evidence about the production system. The organization needs to know when a finding in one should change the resources it commits to the other.

That is the connection between the opening and closing essays in this series. Outcome-Driven Development begins with a decision about a product intervention. At the scale of the enterprise, the same reasoning extends to the capabilities the organization chooses to build, maintain, and eventually retire.

## 5. Unresolved questions and future research

Three comparisons would materially change my assessment of the arguments in this series.

**Do the gains survive a complete accounting of costs?** I would like to see teams follow comparable changes from the initial request through a meaningful period of operation. That would include the time spent directing agents, reviewing changes, handling failures, and maintaining the infrastructure. If those costs consistently absorb the savings on implementation, the scope of the argument in Essay II would have to narrow.

**What happens to the attention that becomes available?** A team that reduces requests for independent review could use the time to investigate customer problems, address architectural weaknesses, or supervise a larger volume of routine work. Following that time into the next decision would help establish whether a change in process improved the allocation of resources.

**Who captures the gains?** Essays VII and VIII make the longest leap from the evidence assembled here. Even if an individual can direct much more productive activity, the value may depend heavily on the firm’s distribution, proprietary context, or verification systems. Evidence that the contribution travels with the individual would strengthen the bargaining argument. Evidence that the organization reproduces it readily after a departure would weaken it.

The employment hypothesis also requires direct evidence about terms. A large compensation package alone tells us little about who bears the cost if the company ends the relationship early. A useful comparison would examine guarantees, severance provisions, and buyout arrangements across otherwise similar roles and over time.

## Conclusion

There is one entry I would especially like to add to this appendix.

It would begin with a company that had made a particular class of work substantially cheaper. It would describe what the company did with the capacity it gained, which alternatives it considered, what evidence informed its choice, and what happened to the people who used the product.

A case in which the company made the wrong choice would be just as instructive.

For now, the available accounts tell us a great deal about how several organizations have changed the way they produce software. The most consequential part of the argument remains open.

**When an organization acquires the capacity to do more, how does it decide what deserves to be done?**

If your team has examined one of these questions, I welcome accounts of what you measured, what you expected, and what surprised you. A public source or an example you have permission to share is especially useful.

---

## About the cover

**Appendix A — The Examination of Evidence.** Comparison microscope.

Two observation stations enable the systematic examination and comparison of evidence.

The apparatus represents the empirical discipline underlying the framework. Its propositions remain open to investigation, comparison, falsification, and revision as new evidence emerges.

**Red accent:** the observation under examination, representing a specific empirical claim.

---

## Revision history

December 2026 — Initial edition. Five cases covering experimentation, production, assurance, review, and developer productivity.

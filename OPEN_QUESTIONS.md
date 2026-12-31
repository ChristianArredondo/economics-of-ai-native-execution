# Open questions

The debates this framework is meant to inform. Each entry poses a question, says why it matters
now and points to the essay sections that bear on it. Entries don't give answers; the discussion
happens in [GitHub Discussions](https://github.com/ChristianArredondo/economics-of-ai-native-execution/discussions).

**Status:** _Open_ means the essays don't address it yet. _Partly addressed_ means they inform it
but don't settle it. _Addressed_ links to the essay or playbook that does.

Have a question that belongs here? [Start a discussion](https://github.com/ChristianArredondo/economics-of-ai-native-execution/discussions).
For questions about evidence (does something actually happen, and how often?), see
[Appendix A, §5](essays/appendix-a-evidence-from-industry.md#5-unresolved-questions-and-future-research).

---

### Is Scrum dead?

Sprints, story points and backlog refinement were designed to ration scarce engineering time.
When implementation gets cheap, does the ceremony cost more than it saves, and what should replace
it?

- **Where the essays touch it:** practices built around scarcity
  ([Essay I, §1](essays/01-outcome-driven-development.md#1-software-engineering-was-designed-around-scarcity)),
  sprint planning as a hypothesis to test
  ([Essay I, §13](essays/01-outcome-driven-development.md#13-outcome-driven-development-is-recursive)),
  and planning as a way to allocate scarce production capacity
  ([Essay II, §1](essays/02-the-falling-marginal-cost-of-software.md#1-the-two-marginal-costs-of-software)).
- **Status:** Partly addressed

### How does the engineering manager role change in an AI-native world?

If implementation is no longer the scarce resource, what is an engineering manager for: assigning
and tracking work, or designing the system that turns execution into outcomes?

- **Where the essays touch it:** the changing role of management as individual ownership expands
  ([Essay V, §10](essays/05-the-rise-of-the-mini-founder.md#10-the-changing-role-of-management)),
  the shift from distributing tasks to removing systemic constraints
  ([Essay IX, §8](essays/09-from-ai-assisted-to-ai-native.md#8-the-changing-function-of-organizational-coordination)),
  and a prediction about management's economic role
  ([Essay IX, §10](essays/09-from-ai-assisted-to-ai-native.md#10-predictions-for-the-next-five-years)).
- **Status:** Partly addressed

### How does the Twelve-Factor App change in an AI-native world?

[The Twelve-Factor App](https://12factor.net/) set out how to build software-as-a-service that
deploys cleanly and scales: one codebase, explicit dependencies, configuration in the environment,
disposable processes, parity between development and production, and more. It was written for
human developers and operators. When agents write, test and operate much of the code, which factors
matter more, which matter less, and what's missing?

- **Where the essays touch it:** a change should arrive with a reproducible environment and
  evidence a reviewer can check
  ([Essay III, §8](essays/03-the-code-supply-chain.md#8-the-evidence-bearing-pull-request)),
  reproducible builds, production-like test environments, deployment automation and observability
  as reusable assurance capital
  ([Essay IV, §6](essays/04-the-economics-of-engineering-quality.md#6-quality-infrastructure-as-productive-capital)),
  architecture as what determines how much uncertainty each change carries
  ([Essay IV, §7](essays/04-the-economics-of-engineering-quality.md#7-architecture-as-a-mechanism-of-assurance)),
  and rollback and reversibility
  ([Essay IV, §10](essays/04-the-economics-of-engineering-quality.md#10-the-economics-of-reversibility)).
- **Status:** Partly addressed

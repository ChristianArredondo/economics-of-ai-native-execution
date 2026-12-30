# Fix it now, or file a ticket?

_The Economics of AI-Native Execution · Playbook_

**The question:** A small bug could be fixed in under an hour, often with an AI assistant. Should it go into the backlog to be triaged, or be fixed now?

**Why this has changed:** Backlogs and triage exist to ration scarce engineering time. When a fix takes days, queuing it makes sense. When it takes minutes, the process around the fix can cost more than the fix itself, and the bug stays in front of users the whole time it waits.

## The numbers that decide it

1. **Time to fix, including review and a test.** Not just the prompt.
2. **How long it would wait in the queue.** Check how long similar tickets actually waited.
3. **Who hits it while it waits:** pilot customers, new users, support.

## Quick math

|                | Queue it                                                                   | Fix now                                |
| -------------- | -------------------------------------------------------------------------- | -------------------------------------- |
| People time    | Filing + triage + prioritization + re-learning the context later + the fix | Fix + review + test + the interruption |
| Waiting        | Weeks to months                                                            | Hours to days                          |
| Users affected | Everyone who hits it while it waits                                        | Few                                    |

_Illustration, replace with your own numbers:_ filing and triage take about 30 minutes of people time, and re-learning the context later takes another 30. That's close to the hour the fix itself takes, before counting the months users spend running into the bug.

Describe the benefits in the terms your team already uses to make decisions. For example, if you track top-line, mid-line and ground-level metrics, say which one each benefit moves: more revenue, more successful customer pilots, better usability. Whatever the terms, count each benefit once and label how sure you are:

- **Hours freed:** triage and coordination time no longer spent.
- **Problems avoided:** fewer users hitting the bug, for less time. This is an estimate.
- **Possible upside:** smoother pilots, better retention. Plausible but untested; don't rest the case on it alone.

## When to use the fast lane

Fix now only if all of these are true:

- [ ] Small and easy to undo
- [ ] A test can show it's fixed
- [ ] Not in a sensitive area: payments, authentication, data or security
- [ ] About an hour or less, including review

Leave a lightweight record, such as the pull request description or a short closed ticket, so the team keeps visibility without a triage meeting. Anything that fails the checklist goes through the normal queue.

## What can go wrong

- "One prompt" turns into hours of review, testing or rework.
- Quick fixes crowd out planned work.
- Regressions from changes nobody looked at closely.
- The team loses track of what changed.

## The smallest test

For two weeks, or the next 10 qualifying bugs, use the fast lane. For each bug, record the time spent including review, whether it caused a regression, what planned work it displaced, and how long a similar ticket usually waits.

**Stop or revise if** fast-lane fixes regress more often than normal changes, or take more than about 10% of planned capacity.

**What would reverse this:** the fixes routinely take far longer than an hour once review is included.

## Ask an AI assistant

> Using the "Fix it now, or file a ticket?" playbook from github.com/ChristianArredondo/economics-of-ai-native-execution, help me decide what to do with these bugs. For each one, check the fast-lane criteria, estimate the time to fix and the cost of waiting, and recommend fixing now or queuing it. Keep it to one page.
>
> [paste bugs]

**Want the full analysis?** Use the field guide [Is it worth the engineering time?](../field-guides/outcome-review.md).

**Background:** why backlogs exist ([Essay I, §1](../essays/01-outcome-driven-development.md#1-software-engineering-was-designed-around-scarcity)), when coordination becomes the main cost ([Essay V, §3](../essays/05-the-rise-of-the-mini-founder.md#3-when-coordination-becomes-the-dominant-cost)), the cost of delay ([Essay VI, §7](../essays/06-measuring-engineering-in-the-ai-era.md#7-the-economic-cost-of-delay)), and matching oversight to risk ([Essay III, §9](../essays/03-the-code-supply-chain.md#9-risk-adjusted-autonomy)).

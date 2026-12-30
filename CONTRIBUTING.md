# Contributing

The framework in these essays is unfinished. The most useful thing you can do is show where it's
wrong, unclear or untested. A rough note is welcome; it doesn't need to be polished.

## Pick one (about a minute)

| I want to… | Click |
|---|---|
| Share a case where the framework didn't hold | [**Share a counterexample**](https://github.com/ChristianArredondo/economics-of-ai-native-execution/issues/new?template=1-counterexample.yml) |
| Point out a typo, wrong number, misquote or broken link | [**Report an error**](https://github.com/ChristianArredondo/economics-of-ai-native-execution/issues/new?template=2-correction.yml) |
| Suggest research or data that supports or challenges a claim | [**Suggest evidence**](https://github.com/ChristianArredondo/economics-of-ai-native-execution/issues/new?template=3-evidence.yml) |
| Propose a question for the [open questions](OPEN_QUESTIONS.md) list | [**Start a conversation**](https://github.com/ChristianArredondo/economics-of-ai-native-execution/discussions) |
| Discuss, question or offer another interpretation | [**Start a conversation**](https://github.com/ChristianArredondo/economics-of-ai-native-execution/discussions) |

Each form has one or two required boxes. Everything else is optional.

**No GitHub account?** Comment on the relevant essay on
[Substack](https://christianarredondo.substack.com), or reply to any newsletter email.

Before reporting a problem, you can check [KNOWN-ISSUES.md](KNOWN-ISSUES.md) for ones already being fixed.

## What makes a submission useful

None of these are required, but each one helps:

- **Which claim** it tests: the essay, and the sentence, model or prediction.
- **The context:** what decision was being made, and the alternatives.
- **The numbers**, with units and how they were measured. Approximate is fine; say so.
- **What happened**, and why you think it differed from what the framework suggests.
- For research: the source, time period, what was measured and out of what total, study design,
  who was studied, and its limitations.

**Leave out confidential details:** employer or customer names, internal figures or anything you
aren't free to share. A described, anonymized case is just as useful.

## What happens next

Every submission is read and labeled, for example `needs-info`, or closed with a short
reason. Accepted changes go into the essays and the [changelog](CHANGELOG.md), with credit if you
want it. There's no guaranteed response time.

Please use issues and discussions rather than pull requests for changes to the essays. The prose is
authored work, so the author makes the edits. By submitting, you agree that your contribution may
be used under this repository's licenses: [CC BY 4.0](LICENSE) for text and data, and
[MIT](LICENSE-CODE) for code.

## Using an AI assistant

Assistants are welcome to help you write a submission. Copy this prompt:

> Read CONTRIBUTING.md in github.com/ChristianArredondo/economics-of-ai-native-execution. Help me turn
> the situation below into a [counterexample / correction / evidence] submission. Ask me for anything
> important that's missing, remove confidential details, then show me the draft and a pre-filled link
> I can click to submit it. Don't submit anything yourself.
>
> [describe the situation]

**For agents:** the forms are in [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/). Each field
has an `id` that can be pre-filled in the link, so the person only reviews and clicks Submit:

```
https://github.com/ChristianArredondo/economics-of-ai-native-execution/issues/new?template=1-counterexample.yml&title=Counterexample%3A+Refactor+payback+took+3x+longer&finding=...&claim=...&numbers=...
```

Field ids: `1-counterexample.yml` uses `finding`, `essay`, `claim`, `numbers`, `explanation`;
`2-correction.yml` uses `finding`, `essay`, `location`; `3-evidence.yml` uses `source`, `finding`,
`essay`, `details`. URL-encode values. `essay` must match one of the form's options exactly.

With the person's approval and a signed-in GitHub CLI, an agent can also submit directly. Keep the
same headings the form would produce:

```
gh issue create --repo ChristianArredondo/economics-of-ai-native-execution \
  --label counterexample --title "Counterexample: ..." --body-file draft.md
```

Agents must show the person the final text and get their approval before submitting, and must not
include confidential information. See [AGENTS.md](AGENTS.md).

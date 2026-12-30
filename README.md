# The Economics of AI-Native Execution

**As AI makes it easier to build, how do we get better at creating value?**

A collection of ten essays exploring how artificial intelligence changes the economics of software production, the organization of work, and the distribution of economic value.

The essays work toward a practical framework for engineers, leaders, and organizations to rethink the way they work, decide what to build, allocate resources, and measure whether their efforts create value.

This is an ongoing research project and an open invitation to dialogue. The framework will evolve as new evidence emerges. Critiques, counterexamples, empirical findings, and alternative interpretations are welcome.

## Essays

Originally published on [Substack](https://christianarredondo.substack.com); each entry in
[`catalog.json`](catalog.json) links to its original post (`published_url`) and its archive copy
(`archive_url`).

### Part I — The Economics of Software Production

|     | Essay | Economic principle | Central question |
| --- | --- | --- | --- |
| I | [Outcome-Driven Development: What Facebook Knew Before AI](essays/01-outcome-driven-development.md) | Direction | What should we build? |
| II | [The Falling Marginal Cost of Software](essays/02-the-falling-marginal-cost-of-software.md) | Abundance | What becomes economically possible? |
| III | [The Code Supply Chain](essays/03-the-code-supply-chain.md) | Coordination | How should production be organized? |
| IV | [The Economics of Engineering Quality](essays/04-the-economics-of-engineering-quality.md) | Assurance | How do we sustain trustworthy production? |

### Part II — The Economics of Human Contribution

|     | Essay | Economic principle | Central question |
| --- | --- | --- | --- |
| V | [The Rise of the Mini-Founder](essays/05-the-rise-of-the-mini-founder.md) | Ownership | Who owns the economic outcome? |
| VI | [Measuring Engineering in the AI Era](essays/06-measuring-engineering-in-the-ai-era.md) | Measurement | How do we know whether we created value? |
| VII | [The Power Law of Human Talent](essays/07-the-power-law-of-human-talent.md) | Amplification | How is contribution distributed? |
| VIII | [Why Engineers Will Negotiate Like Professional Athletes](essays/08-why-engineers-will-negotiate-like-professional-athletes.md) | Value capture | Who captures the value created? |

### Part III — The AI-Native Enterprise

|     | Essay | Economic principle | Central question |
| --- | --- | --- | --- |
| IX | [From AI-Assisted to AI-Native](essays/09-from-ai-assisted-to-ai-native.md) | Transformation | How should we change the way we work? |
| X | [The AI-Native Enterprise](essays/10-the-ai-native-enterprise.md) | Allocation | How should the organization direct its resources? |

### Research

|     | Essay | Economic principle | Central question |
| --- | --- | --- | --- |
| A | [Appendix A — Evidence from Industry](essays/appendix-a-evidence-from-industry.md) | Evidence | How do we know whether the framework holds? |

## Make a decision

Short, practical guides for decisions teams face again and again. Each fits on one page and includes a prompt for your AI assistant.

| Facing this?                                                   | Use                                                                                                    |
| -------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| A small bug: fix it now, or put it in the backlog?             | [Fix it now, or file a ticket?](playbooks/fix-now-or-ticket.md)                                        |
| Anything else: refactor, automate, buy a tool, build a feature | [Is it worth the engineering time?](field-guides/outcome-review.md), the full one-page decision review |

## Also here

- [Open questions](OPEN_QUESTIONS.md): the debates the framework is meant to inform, such as whether Scrum still makes sense and how the engineering manager role changes.
- [Glossary](GLOSSARY.md): key terms such as Outcome-Driven Development, the three clocks (FTTCC, FTTS, FTTVO) and the assurance gap, quoted from their source essays.
- [`catalog.json`](catalog.json): titles, paths, figures, and covers for every work.

## Repository layout

```
essays/            one Markdown file per work; figures in essays/images/essay-NN/,
                   cover plates in essays/images/covers/
field-guides/      practical guides drawn from the essays
playbooks/         one-page guides for recurring decisions
OPEN_QUESTIONS.md  debates the framework informs, linked to the relevant essays
GLOSSARY.md        key terms, quoted from and linked to their source sections
AGENTS.md          notes for AI agents reading, citing or maintaining this repo
llms.txt           plain-text map of the repo for AI assistants and crawlers
catalog.json       machine-readable index of the works
edition.json       series title for this edition and the baseline it derives from
import-sha256.json checksums of the baseline import (provenance; never refreshed)
tools/             maintenance scripts
LICENSE            CC BY 4.0: essays, guides, data and cover plates
LICENSE-CODE       MIT: scripts and workflows
```

Run the checks (Python 3.10+, no dependencies). GitHub also runs both on every push and pull request.

```
python3 tools/check_edition.py
python3 tools/check_glossary.py
```

The first confirms every imported file matches the baseline apart from the series title and any
revisions, moves and removals declared in `edition.json`. The second confirms every glossary quotation
still appears word for word in the essay section it links to. `tools/check_import.py` verifies the original baseline
only, so it passes on the baseline commit and fails once the edition diverges, by design.

## Citation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25799932.svg)](https://doi.org/10.5281/zenodo.25799932)

Use **Cite this repository** in the sidebar on GitHub for APA or BibTeX, or see
[`CITATION.cff`](CITATION.cff). The DOI always resolves to the latest version; each release on
[Zenodo](https://doi.org/10.5281/zenodo.25799932) also has its own.

## Contribute

The framework is unfinished, and the most useful contribution is showing where it's wrong, unclear or untested.

- [**Share a counterexample**](https://github.com/ChristianArredondo/economics-of-ai-native-execution/issues/new?template=1-counterexample.yml): a case where the framework didn't hold
- [**Report an error**](https://github.com/ChristianArredondo/economics-of-ai-native-execution/issues/new?template=2-correction.yml): typos, numbers, quotes or links
- [**Suggest evidence**](https://github.com/ChristianArredondo/economics-of-ai-native-execution/issues/new?template=3-evidence.yml): research that supports or challenges a claim
- [**Start a conversation**](https://github.com/ChristianArredondo/economics-of-ai-native-execution/discussions): questions and other interpretations

No GitHub account? Comment on [Substack](https://christianarredondo.substack.com) or reply to any newsletter email.
More in [CONTRIBUTING.md](CONTRIBUTING.md); problems already being fixed are in [KNOWN-ISSUES.md](KNOWN-ISSUES.md).

## Author and license

Written by [Christian Arredondo](https://www.linkedin.com/in/christianarredondo1/).

The essays, glossary, field guides, playbooks, catalog data and cover plates are licensed under
[CC BY 4.0](LICENSE): you may share and adapt them, including commercially, as long as you credit
*The Economics of AI-Native Execution* and link to the source. The code in `tools/` and
`.github/workflows/` is under the [MIT License](LICENSE-CODE). Material quoted or cited from other
sources remains under its owners' terms.

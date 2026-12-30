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

| | Essay | Question |
|---|---|---|
| I | [Outcome-Driven Development: What Facebook Knew Before AI](essays/01-outcome-driven-development.md) | What evidence would justify the next intervention? |
| II | [The Falling Marginal Cost of Software](essays/02-the-falling-marginal-cost-of-software.md) | Does lifecycle value now exceed cost? |
| III | [The Code Supply Chain](essays/03-the-code-supply-chain.md) | Which stage limits throughput? |
| IV | [The Economics of Engineering Quality](essays/04-the-economics-of-engineering-quality.md) | Where does assurance pay for itself? |

### Part II — The Economics of Human Contribution

| | Essay | Question |
|---|---|---|
| V | [The Rise of the Mini-Founder](essays/05-the-rise-of-the-mini-founder.md) | Who owns the outcome and the decision rights? |
| VI | [Measuring Engineering in the AI Era](essays/06-measuring-engineering-in-the-ai-era.md) | Where does time to evidence accumulate? |
| VII | [The Power Law of Human Talent](essays/07-the-power-law-of-human-talent.md) | How could amplification change the distribution of contribution? |
| VIII | [Why Engineers Will Negotiate Like Professional Athletes](essays/08-why-engineers-will-negotiate-like-professional-athletes.md) | How do alternatives affect the available surplus? |

### Part III — The AI-Native Enterprise

| | Essay | Question |
|---|---|---|
| IX | [From AI-Assisted to AI-Native](essays/09-from-ai-assisted-to-ai-native.md) | Which workflow boundary should change? |
| X | [The AI-Native Enterprise](essays/10-the-ai-native-enterprise.md) | Which portfolio best uses constrained capacity? |

### Research

- [Appendix A — Evidence from Industry](essays/appendix-a-evidence-from-industry.md): which claims are supported, limited, or unresolved.

## Also here

- [Glossary](GLOSSARY.md): key terms such as Outcome-Driven Development, the three clocks (FTTCC, FTTS, FTTVO) and the assurance gap, quoted from their source essays.
- [Outcome Review field guide](field-guides/outcome-review.md): a before-and-after review for one engineering decision.
- [Cover plates and brand kit](brand/README.md).
- [`catalog.json`](catalog.json): titles, paths, figures, and covers for every work.

## Repository layout

```
essays/            one Markdown file per work; figures in essays/images/essay-NN/
field-guides/      practical guides drawn from the essays
GLOSSARY.md        key terms, quoted from and linked to their source sections
AGENTS.md          notes for AI agents reading, citing or maintaining this repo
brand/             cover plates (covers/) and the original brand kit (kit/)
catalog.json       machine-readable index of the works
edition.json       series title for this edition and the baseline it derives from
import-sha256.json checksums of the baseline import (provenance; never refreshed)
tools/             maintenance scripts
```

Check the current edition (Python 3.10+, no dependencies):

```
python3 tools/check_edition.py
```

This confirms every imported file matches the baseline apart from the series title and any
revisions declared in `edition.json`. `tools/check_import.py` verifies the original baseline
only, so it passes on the baseline commit and fails once the edition diverges, by design.

## Citation

Cite as: Arredondo, C. (2026). *The Economics of AI-Native Execution* (Version 1.0).
https://christianarredondo.substack.com

Machine-readable metadata is in [`CITATION.cff`](CITATION.cff).

## Contribute

The framework is unfinished, and the most useful contribution is showing where it's wrong, unclear or untested.

- [**Share a counterexample**](https://github.com/ChristianArredondo/economics-of-ai-native-execution/issues/new?template=1-counterexample.yml): a case where the framework didn't hold
- [**Report an error**](https://github.com/ChristianArredondo/economics-of-ai-native-execution/issues/new?template=2-correction.yml): typos, numbers, quotes or links
- [**Suggest evidence**](https://github.com/ChristianArredondo/economics-of-ai-native-execution/issues/new?template=3-evidence.yml): research that supports or challenges a claim
- [**Start a conversation**](https://github.com/ChristianArredondo/economics-of-ai-native-execution/discussions): questions and other interpretations

No GitHub account? Comment on [Substack](https://christianarredondo.substack.com) or reply to any newsletter email.
More in [CONTRIBUTING.md](CONTRIBUTING.md); problems already being fixed are in [KNOWN-ISSUES.md](KNOWN-ISSUES.md).

## Author and license

Written by [Christian Arredondo](https://www.linkedin.com/in/christianarredondo1/). License terms for the prose, artwork, data, and code have
not been chosen yet; until they are, all rights are reserved.

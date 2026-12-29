# The Economics of Execution

**When AI makes implementation cheaper, what becomes worth doing?**

Ten essays and a research appendix by Christian Arredondo on how AI changes what software
teams build, how they verify it, and who captures the value. Cheaper code can make
previously marginal work worth doing. Verification, coordination, scarce judgment, and the
time it takes to observe an outcome can still limit the return.

> Series title under review. This repository currently holds the baseline edition as published.

## Essays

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

- [Outcome Review field guide](field-guides/outcome-review.md): a before-and-after review for one engineering decision.
- [Cover plates and brand kit](brand/README.md).
- [`catalog.json`](catalog.json): titles, paths, figures, and covers for every work.

## Repository layout

```
essays/            one Markdown file per work; figures in essays/images/essay-NN/
field-guides/      practical guides drawn from the essays
brand/             cover plates (covers/) and the original brand kit (kit/)
catalog.json       machine-readable index of the works
import-sha256.json checksums of the baseline import (provenance; never refreshed)
tools/             maintenance scripts
```

Verify the baseline import (Python 3.10+, no dependencies):

```
python3 tools/check_import.py
```

## Feedback

Counterexamples, corrections, and reports of where an argument fails are welcome.
A reporting channel will be added before public release.

## Author and license

Written by Christian Arredondo. License terms for the prose, artwork, data, and code have
not been chosen yet; until they are, all rights are reserved.

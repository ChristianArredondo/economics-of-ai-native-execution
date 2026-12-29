# Brand guidelines

## Identity
**Name:** The Economics of Execution

**Positioning:** An inquiry into the relationship between intelligence, production, and value, spanning economics, technology, industrial history and organizational theory.

**Working book subtitle:** How Abundant Intelligence Reshapes Work, Organizations, and Value.

**Personality:** Intellectual, analytical, first-principles, technically precise, historically informed, forward-looking, curious, ambitious, restrained and timeless. AI is the catalyst, not the visual identity.

**Art direction:** Industrial Modernism — historical scientific copperplate engraving meets Swiss modernist composition and contemporary systems architecture. Physical apparatus should embody abstract economic principles through its operation, not merely decorate an article.

## Palette
| Token | Hex | Role |
|---|---|---|
| Parchment | #F3EFE5 | Primary canvas |
| Graphite | #202A35 | Primary ink, neutral structures |
| Oxide red | #B63D2F | Critical variable, transformation, constraint or focal outcome |
| Steel blue | #344D63 | Execution, systems and processes |
| Warm gray | #A59B89 | Baselines, construction lines, secondary elements |

Approximate cover balance: 70% parchment, 15% graphite, 7% red or less, 5% steel blue, 3% warm gray. These are visual heuristics, not quotas; Plate I uses far less red. Preserve a single meaningful red focal element. Use graphite for small text; warm gray is not intended for low-contrast body text. Never encode information by color alone.

## Typography
| Role | Family | Suggested web default |
|---|---|---|
| Headlines | Newsreader | 48px / 1.08, medium |
| Body | Source Serif 4 | 19px / 1.65, regular |
| UI/navigation | Inter | 14px / 1.4, medium |
| Technical labels/code | IBM Plex Mono | 12px / 1.5, regular |

Suggested responsive headline: clamp(32px, 5vw, 56px). Reading measure: 68 characters. Use sentence case for headings; uppercase with modest tracking for series identifiers and plate numbers. Use italic serif for subtitles. Fallbacks: Georgia, system sans-serif, system monospace. Fonts are not bundled; obtain from their official distributions and retain applicable licenses.

## Cover architecture
- Landscape 16:9; target web export 1920 × 1080, with 1200 × 630 social crop tested separately.
- One dominant apparatus, ample negative space, fine engraved lines and subtle construction geometry.
- Artwork master contains no lettering, logos or borders. Optional publishing overlay adds series name, plate number and short caption using IBM Plex Mono; full essay title stays in HTML.
- Keep essential content away from edges; inspect social crop and thumbnail before publishing.
- Number plates with Roman numerals, independent of future book chapter numbering.

## Technical visual language
Plates: metaphorical engraved illustrations. Figures: quantitative charts and economic models. Schematics: precise geometric system diagrams. All share palette and type, but charts need not imitate engraving. Use direct labels, units, readable legends, solid/dashed distinctions, and clear captions. Label hypothetical data explicitly; do not imply empirical results. Use warm gray for historical baselines, steel blue for processes, graphite for neutral elements, oxide red for critical insights. Use chapter/essay-local figure identifiers (e.g. Fig. 01.2); maintain stable asset IDs when manuscript order changes.

## Publication architecture
Essays develop theory; Research examines evidence; Field Notes document application; The Book synthesizes the work. Preserve the identity across all four without tying it permanently to ten essays.

## Print and accessibility
Keep editable vector masters for diagrams and highest-resolution originals for artwork. Target 300 ppi at final print size; confirm with publisher. Test grayscale, line legibility and contrast; use labels and patterns as redundant encodings. Keep typography separate from artwork. Record provenance, generation method and rights status; confirm publication rights and publisher requirements before commercial print. Provide descriptive alt text. Do not upscale and call it native resolution.

# UI spec: task delegability, within-task split

## Audience and job

Readers who know human-AI decision research, the paper's authors among them. In under a minute they should learn what the 2019 delegability survey asked, what it found, what we reproduced on a 50-task cohort, and what our within-task split adds. Then they should be able to pick one framework factor, see our value beside the paper's in each survey, and export that comparison.

## Direction

- Product: a short study page and one factor bench for the delegability survey data.
- Character: exact, quiet, paper-like.
- World: a printed survey form and its tally sheet. Respondents mark one level on a scale from "human only" to "AI only", and the tally lives in columns of figures.
- Moment: the dot rows in the bench, the only place with colour.
- Signature: a hollow ring for every paper value and a filled dot for every value we measured, used the same way in prose chips and in the chart.

## Type pairing

Iowan Old Style (system serif on macOS, fallback Georgia) for headings at weight 500, Avenir Next (fallback system sans) for text at 400 and 500, Menlo (fallback ui-monospace) with tabular figures for every number. Scale 1.25 from a 17px base: 17, 21, 27, 33.

## Palette with contrast

Declared in palette.json, checked by `prt contrast` (18 of 18 pairs pass).

- Light: page #fbfaf7, raised surface #f2eee8, text #1f1b24 (16.22 on page), muted #57515d (7.34), accent plum #591659 (11.95), axis and paper ring #857e8b (3.76, ui).
- Dark: page #17141a, surface #211d25, text #ece8ef (15.07), muted #b5aeba (8.45), accent #dcaadc (9.4), axis #837b89 (4.48, ui).
- The accent is used for our measured values, the primary button and focus. Nothing else carries colour.

## Spacing

4px grid. Steps 4, 8, 12, 16, 24, 32, 48, 64. Section gap 48, inside a group 8 to 16. Page edge 24 on phone, 32 on wider screens, text column max 44rem, bench max 68rem.

## Layout archetype

Split first screen: the question, the finding with its denominator, the control result and one action on the left; one saved factor case (machine ability in the personal survey, ours beside the paper's) on the right. Below it the factor bench at full width: factor picker, survey switch, the chart, an evidence list and the export. Then closed disclosures: the paper, our extension, reproduction, methods and limits, evidence, sources and licences. Everything stacks into one column below 52rem and at 200% text.

## Signature visualisation

Paired dot rows on one shared correlation axis from minus to plus. One row per survey (personal, expert) for the selected factor. The paper value is a hollow ring, our cohort value is a filled plum dot, a thin line joins them so the gap reads as distance. A zero line marks no association. Compare mode adds a second factor's rows in muted grey. Values print beside each mark in the figure font. The chart sits in a labelled scroll region with an SVG title and a text table equivalent.

## Control states

Buttons and radio chips 44px tall, 8px radius. Default: hairline border, text colour. Hover: surface step. Pressed or selected: accent fill with page-coloured label and aria-pressed or checked. Focus: 3px accent outline, 2px offset. Disabled: muted text, no border change.

## Motion

One user-started step-through that walks the factor picker across the four factors, 1.6 s each, then stops. Pause and reset are always available. It pauses when the tab is hidden. Under reduced motion the play control is hidden and all four factors are listed at once in the table. No load animation.

## Copy tone

Plain statements, numbers with denominators, sentence case labels, no exclamation marks, no hype. Every number comes from claims.json. Headings name the setting they describe (cohort, survey, all tasks).

## References used

1. unslop signs and passes (Damir Sokolovsky, CC BY 4.0, commit 620163e): quiet chrome, one accent, sentence-case labels, one chart with one highlight. Informed the palette and the decision to keep the first screen free of a second chart.
2. The paper's own Table 2: a factor list with one correlation per survey. Informed the factor picker and the two-row chart.
3. Cleveland dot plots: position on a common scale reads more accurately than bar length. Informed the dot-and-ring encoding.
4. Printed survey forms: rules, columns, a serif heading. Informed the type pairing and the hairline rules.
5. The /ui skill's spacing and type scale (4px grid, 1.25 ratio). Its floating toolbar and theme widgets are left out because the package standard defines this page's controls.

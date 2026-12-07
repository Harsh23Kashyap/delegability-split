# Unslop review

Method: the signs list and passes from unslop by Damir Sokolovsky (CC BY 4.0, commit 620163e). Three screenshots were viewed as images: desktop light, tablet at 200% text and phone at 250% text, all from qa/screenshots/.

## Direction

- Product: a short study page and one factor bench for the task delegability survey data.
- Character: exact, quiet, paper-like.
- World: a printed survey form and its tally sheet.
- Moment: the dot rows in the bench chart.
- Signature: a hollow ring for a paper value and a filled dot for our value, used in the saved case and in the chart.

## Signs found and fixed

- Copy, spacing: disclosure summaries were flex containers, so the spaces around the figure spans collapsed ("the50-task"). Summaries are list items now.
- Copy, spacing: the saved-case labels had the same collapse ("Ours, 50 -task cohort"). The label text sits in its own span now.
- Type: automatic hyphenation split words like "low-er" and "dele-gation" at desktop width. Hyphenation is manual now.
- Layout at 250% text: factor chips and the compare select ran past the phone width, and the saved-case labels were squeezed beside their marks. Chips wrap, the select fills its column, the marks are inline and the page edge is 1rem on phones.
- Layout at 200% text: the chart was sized in rem, so the scroll region showed only the left two ticks. It now has a fixed 640px minimum width and fits a tablet at 200% text.
- Copy at 250% text: the select option "No second factor" was cut off. It reads "None" now; the label above it says "Compare with".
- Layout shift: results replacing the loading line pushed the footer (Lighthouse CLS 0.25 on mobile). The main column now reserves the viewport height.

## Signs checked and not present

No gradients, glows, glass cards, emoji, sparkle icons, pill badges, uppercase tracked labels, exclamation marks, hype words, pulsing or entrance animation. One accent (plum) appears only on our values, the selected chips, the two primary actions and focus. The chart has one series colour plus a muted second factor.

## Left as is

- Chart labels are SVG text and do not grow with the page text size; at 250% on a phone the chart scrolls sideways inside its labelled region. The table under the chart carries the same values at full text size.
- The saved-case panel leaves empty space below it on wide screens. It stays short on purpose, so the bench below is the one rich element.

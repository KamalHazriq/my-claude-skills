---
title: One chart leads the dashboard
use_when: Building or fixing a dashboard, admin or report page where all cards look equal and nothing stands out
say: My dashboard looks flat. Make one chart lead
get: One big chart that answers the main question, and small ones around it
source: https://github.com/heydamir/unslop
author: "Damir Sokolovsky (@heydamir), CC BY 4.0. Found through @agenticbypunit"
added: 2026-12-27
builds_with: design-dna
---

Four equal cards with four equal charts tell people nothing about where to look. Give one chart most of the space, shrink the rest to plain numbers, and use colour on the one bar that matters.

## Recipe

1. Ask what decision this page helps with. The chart that answers it becomes the big one.
2. Put three or four small number cards in a row on top: label, number, change. No mini charts inside them.
3. Give the main chart at least two thirds of the width. Next to it goes a list or a small table, never a second chart.
4. Make every bar grey. Colour only the one people should see: today, the best month or the problem.
5. Say what each change is compared with: "+12% vs last month", not "+12%!!".
6. Use one number format everywhere, with digits of equal width, so columns line up.
7. Use the page name as the title. "Revenue, December" helps, "Welcome back!" does not.

## Values

| What | Value | From |
|---|---|---|
| Sidebar | 240 to 280 px wide | written |
| Page padding | 24 to 32 px, content stops at 1440 to 1600 px | written |
| Number cards | 3 or 4 in a row, same height | written |
| Number | 28 to 32 px, weight 500 | written |
| Label | 13 to 14 px, normal sentence | written |
| Main chart | at least 2/3 of the width, 280 to 360 px high | written |
| Rows in menus and tables | 32 to 36 px, 40 to 44 for touch | written |
| Dark colours | page #141415, card #19191b, text #ededed, quiet text #a1a1a6 | written |
| Up and down on dark | #4cc38a and #e5484d | written |

## Code

```css
.dash{ display:grid; gap:16px; grid-template-columns:repeat(3,1fr) }
.main{ grid-column:span 2; min-height:320px } .side{ grid-column:span 1 }
.num{ font-size:30px; font-weight:500; font-variant-numeric:tabular-nums }
.bar{ fill:#3a3a3e } .bar.now{ fill:var(--accent) }
@media (max-width:720px){ .dash{ grid-template-columns:1fr 1fr } .main,.side{ grid-column:1/-1 } }
```

## Watch out

- Do not fill the page with made-up numbers like $123,456. Use real or believable ones.
- Red and green alone are not enough for colour-blind people. Add a plus, a minus or an arrow.
- Empty, loading and error states need a design too. Most dashboards are first seen empty.

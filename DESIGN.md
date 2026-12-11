---
name: "Abbas Beik Maddah"
description: "A bilingual portfolio résumé for an Oracle APEX and web developer."
colors:
  canvas: "#f6f7fb"
  paper: "#fff"
  ink: "#122443"
  muted: "#465775"
  line: "#c8d2e4"
  wash: "#e8efff"
  blue: "#2240c8"
  blue-deep: "#1731a8"
  on-blue: "#f1f5ff"
  blue-label: "#d3ddff"
  night: "#132449"
typography:
  name-persian:
    fontFamily: "Vazirmatn, Tahoma, sans-serif"
    fontSize: "clamp(3rem, 7.3vw, 6rem)"
    fontWeight: 870
    lineHeight: 1.05
    letterSpacing: "-.033em"
  name-english:
    fontFamily: "Sora, Vazirmatn, sans-serif"
    fontSize: "clamp(2.8rem, 6.3vw, 5.85rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-.033em"
  section-title:
    fontSize: "clamp(2.06rem, 4vw, 3.55rem)"
    fontWeight: 840
    lineHeight: 1.18
    letterSpacing: "-.033em"
  entry-title:
    fontSize: "clamp(1.29rem, 2.16vw, 1.88rem)"
    fontWeight: 800
    lineHeight: 1.35
  body:
    fontFamily: "Vazirmatn, Tahoma, sans-serif"
    lineHeight: 1.65
rounded:
  control: "6px"
  figure: "11px"
  hero: "15px"
spacing:
  action-gap: ".65rem"
  small-gap: "1rem"
  project-padding: "1.6rem"
components:
  hero-panel:
    backgroundColor: "{colors.blue}"
    textColor: "{colors.paper}"
    rounded: "{rounded.hero}"
  button-primary:
    backgroundColor: "{colors.blue}"
    textColor: "{colors.paper}"
    rounded: "{rounded.control}"
    padding: ".65rem 1.08rem"
  button-primary-on-dark:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.blue-deep}"
    rounded: "{rounded.control}"
    padding: ".65rem 1.08rem"
  button-outline-on-dark:
    backgroundColor: "transparent"
    textColor: "{colors.paper}"
    rounded: "{rounded.control}"
    padding: ".65rem 1.08rem"
  language-current:
    backgroundColor: "{colors.blue}"
    textColor: "{colors.paper}"
    rounded: "{rounded.control}"
  project-pricing-figure:
    backgroundColor: "{colors.night}"
    textColor: "{colors.on-blue}"
    rounded: "{rounded.figure}"
  research-metrics:
    textColor: "{colors.blue-deep}"
---

# Design System: Abbas Beik Maddah

## Overview

**Creative North Star** — Architectural portfolio spread

A large typeset name leads into a cobalt spread with a studio portrait. The rest of the résumé uses ink-blue type, pale surfaces, and fine rules to give the work and research a clear reading order.

**Key Characteristics**

- Portrait and introduction share one blue panel.
- Project entries pair concise copy with illustrated evidence.
- Persian RTL and English LTR follow the same hierarchy.
- Print follows a compact A4 layout.

## Colors

Cobalt identifies the hero and the current language. Deep blue carries links, supporting labels, and research values. Paper and pale blue keep the long sections readable. Ink and muted blue distinguish headings from supporting copy. Night blue anchors the contact band and provides a background for figures.

## Typography

Vazirmatn sets the body in both languages. In English, Sora also sets the name, hero lead, section titles, and wordmark. Section titles use weight 840 in Persian and 800 in English. Body copy runs at a 1.65 line height, with a 58ch measure for the hero introduction and a 64ch measure for project descriptions.

## Layout

The main shell is capped at 1200px with gutters of at least 2.5rem on each side. The gutters shrink to 1.6rem at 920px and 1rem at 650px. The first work entry spans the two-column work grid. At 650px the masthead navigation moves to a second row and the hero, work, experience, research, and contact layouts stack. A4 print uses 12mm block and 13mm inline margins.

## Elevation & Depth

Use fills and 1px rules to establish sections. The two panels inside the HR illustration use `0 7px 17px #213b7830` to make the overlapping layers legible.

## Shapes

The hero clips the portrait and copy into a single 15px frame. Project and research figures use 11px corners. Buttons and language controls use 6px corners.

## Components

- **Buttons** use a minimum height of 46px. On the hero and contact bands, the primary action uses paper and the outline action uses a pale border. Their hover fills are wash and deep blue respectively.
- **Language switch** uses 44px square targets. The current locale has a cobalt fill and white text. The other locale takes a wash fill on hover.
- **Project index** links to the work entries. The targeted entry uses the wash fill, and the active index link uses a thicker underline.
- **Project figures** pair a pale HR illustration, a night-blue pricing flow, and a quiz image. The mineral figure uses a photograph.
- **Research metrics** put tabular figures above muted labels in a three-column grid with 1px dividers.
- **Keyboard focus** uses a 3px outline with a 4px offset. Use cobalt on light surfaces and the on-blue token in the hero and contact bands.

## Do's and Don'ts

### Do

- **Do** use logical inline borders and spacing so rules follow the reading direction.
- **Do** honor reduced-motion preferences for scrolling and transitions.

### Don't

- **Don't** use the illustration shadow on résumé sections.
- **Don't** carry the screen imagery and navigation into print.

# Javier Pastor Serrano · Portfolio

**[japthor.github.io/portfolio.html](https://japthor.github.io/portfolio.html)**

Personal portfolio of Javier Pastor Serrano, programmer with 6+ years building interactive experiences, currently working on Monopoly GO! at Scopely.

## What's inside

- **Work**: 14 projects across Scopely, Voodoo, Kwalee and Super Mega Team, each with its own dialog (screenshot, highlights, store and video links). Every project has a shareable link, for example [#monopoly-go](https://japthor.github.io/portfolio.html#monopoly-go).
- **Experience and Education**: a timeline that lights up as you scroll.
- **About**: skills grouped by area.
- **Contact**: email, phone on request, LinkedIn and references.
- **CV**: one-page PDF in [`cv/`](cv/Javier_Pastor_Serrano_CV.pdf).

## How it's built

Plain HTML, CSS and JavaScript, no frameworks and no runtime dependencies.

- One page (`portfolio.html`) generated from a single data file by a small Python script, kept in a private repo along with the CV source.
- Responsive from 320px to wide desktop screens, with layouts that scale smoothly between breakpoints.
- Accessible: semantic markup, keyboard navigation (dialogs with arrow keys and Esc), visible focus, screen reader labels, readable contrast, and gentler animation when reduced motion is requested.
- Fast: self-hosted subset font, responsive WebP images, inline SVG icon sprite, lazy loading.
- Validated with the W3C HTML validator and checked with axe.

## Structure

```
portfolio.html   the site
css/site.css     styles, one block per section
js/site.js       navigation, dialogs, scroll effects
images/          project art (WebP) and link preview image
fonts/archivo/   Archivo font subset (OFL licence)
cv/              CV in PDF
index.html       redirects to portfolio.html
404.html         not found page
```

## Credits

[Archivo](https://fonts.google.com/specimen/Archivo) font (SIL Open Font License) · [Phosphor](https://phosphoricons.com) icons (MIT). Game artwork and company logos belong to their owners.

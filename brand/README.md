# The Bridge Lane Labs look: green screen

*State: working draft (Deke chose it on 2026-12-19)*

Bridge Lane Labs looks like an old-school green screen terminal: dark background, glowing phosphor-green text, a typewriter font, faint scanlines. Lots of AI-made sites land on black and gold, and we want to look like ourselves instead.

Every Bridge Lane Labs project with a screen uses this look: websites, apps, bots, dashboards and video graphics. (Protected Profits Targets is separate and keeps its own look.)

## Colours

| Name | Hex | Use it for |
|---|---|---|
| Screen | `#020803` | The page background |
| Panel | `#061a0c` | Cards, boxes, the inside of anything raised |
| Line | `#12401f` | Borders and dividers |
| Phosphor | `#39ff6a` | Headings, links, buttons, the one thing to look at |
| Text | `#c9ffd6` | Body text |
| Dim | `#6fbf88` | Secondary text, labels, hints |

Buttons are "inverse video": a phosphor block with screen-coloured text. A warning is the same inverse block, blinking three times and then still. We don't use red or gold.

## Fonts

- **VT323** for titles and big labels: a font copied from old terminals.
- **IBM Plex Mono** for everything else: a clean monospace that stays readable for long text.

Both are free on Google Fonts.

## Touches

- **Glow:** headings get `text-shadow: 0 0 12px rgba(57,255,106,.5)`.
- **Scanlines:** a faint repeating stripe over the page (see `theme.css`).
- **Cursor:** a blinking block `█` after a prompt or a title being typed.
- **Matrix rain:** only on full-screen video cards (intro, starting soon, end card), never behind text people need to read.
- **The lane line:** the dashed line from the Bridge Lane name stays, drawn in phosphor green.

## Using it in a project

Copy [`theme.css`](theme.css) into the project and load it before the project's own styles. It sets the colours as CSS variables, the fonts, and the scanlines, so a page picks up the look with almost no other changes.

Keep it readable. Body text is never pure phosphor on a long page (it tires the eyes), and every page still needs to pass a contrast check.

## Open questions

- Does the Dent Lines app follow this look, or only its website? (Its job is lighting up dents, so its colours there do real work.)
- Do we want a light version for printing?

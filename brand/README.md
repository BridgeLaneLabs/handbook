# The Bridge Lane Labs look: green screen

*State: working draft (Deke chose it on 2026-12-19)*

Bridge Lane Labs looks like an old-school green screen terminal: dark background, glowing phosphor-green text, a typewriter font, faint scanlines. Lots of AI-made sites land on black and gold, and we want to look like ourselves instead.

Every Bridge Lane Labs project with a screen uses this look: websites, apps, bots, dashboards and video graphics. Two projects keep their own look: Protected Profits Targets, and Dent Lines, which shares Gulf racing colours (powder blue and orange) with Darr Dent Repair.

## Logo and icon

*Decided by Deke on 2026-12-19: this is the logo and icon for everything in the Bridge Lane Labs universe.*

The logo is a phosphor-green drawing of Richard "Zuppy" Zupsic's night photo of the Fort Duquesne Bridge and downtown Pittsburgh, with the moon as a star, on the Screen colour. It's the last frame of our video intro.

| File | Use it for |
|---|---|
| [`logo/bll-logo-green.svg`](logo/bll-logo-green.svg) | The master. Use it anywhere that takes SVG |
| [`logo/bll-logo-1920x1080.png`](logo/bll-logo-1920x1080.png) | Video end cards, thumbnails, slides |
| [`logo/bll-icon-1024.png`](logo/bll-icon-1024.png) | Profile pictures: YouTube, Discord server, GitHub org, social accounts |
| [`logo/bll-icon-512.png`](logo/bll-icon-512.png) | App icons, favicons (scale down from here), video watermark |
| [`logo/youtube-banner-2560x1440.png`](logo/youtube-banner-2560x1440.png) | YouTube channel banner |

Keep it green on the dark Screen colour. Don't recolour it gold, put it on white, or stretch it. Dent Lines and Protected Profits Targets keep their own logos.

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
- **No matrix rain.** Deke wants plain green screen, not a Matrix tribute. Keep effects to glow, scanlines and the cursor.
- **The lane line:** the dashed line from the Bridge Lane name stays, drawn in phosphor green.

## Using it in a project

Copy [`theme.css`](theme.css) into the project and load it before the project's own styles. It sets the colours as CSS variables, the fonts, and the scanlines, so a page picks up the look with almost no other changes.

Keep it readable. Body text is never pure phosphor on a long page (it tires the eyes), and every page still needs to pass a contrast check.

## Open questions

- Do we want a light version for printing?

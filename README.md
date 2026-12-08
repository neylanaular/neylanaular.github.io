# Academic homepage

A spacious, photographic academic homepage: cool stone tones, generous
whitespace, Instrument Serif/Sans typography, and field photographs. No build
step, no dependencies.

## Design notes

- **Palette** — cool stone ground, soft ink, moss accent, and a mustard signal
  used sparingly. Light/dark theme respects system preference and remembers
  your choice.
- **Type** — [Instrument Serif](https://fonts.google.com/specimen/Instrument+Serif)
  for the name and titles, [Instrument Sans](https://fonts.google.com/specimen/Instrument+Sans)
  for body and navigation.
- **Layout** — full-bleed photographic moments, sticky section labels, and an
  open two-column section grid that collapses on small screens.
- **Motion** — soft hero settle, scroll reveal, and underline hover states;
  all disabled under `prefers-reduced-motion`.

## Files

| File         | Purpose                                   |
| ------------ | ----------------------------------------- |
| `index.html` | Page content and structure                |
| `styles.css` | All styling and theming (CSS variables)   |
| `main.js`    | Theme toggle, sticky header, scroll reveal |
| `assets/photos/` | Field photographs used as visual interludes |

## Running it

It's a static site — just open `index.html`, or serve the folder:

```bash
python3 -m http.server 8000
# then visit http://localhost:8000
```

## Making it yours

- Replace writing in `index.html` as needed.
- Swap photographs in `assets/photos/` for your own analog scans.
- Adjust colours in the `:root` / `[data-theme="dark"]` blocks in `styles.css`.

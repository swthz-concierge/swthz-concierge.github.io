# SWTHZ look: Quiet Precision Soft

One source for the look of every SWTHZ staff and member page. Dusk is the default; Daylight is the switch.

- `src/tokens.css`: the colors, shadows and fonts. Change a value here and rebuild to change it everywhere.
- `src/hub.css`: Manager Hub, availability, the Hub site and the EOS / closing checklist app (they share one set of names).
- `src/checklist.css`: the shift checklist page.
- `src/help.css`: the front desk help page.
- `src/suite.css`: the member Concierge page (Dusk only).
- `build.py`: stamps tokens plus one layer into a page, between two markers just before `</head>`.

    python3 build.py hub path/to/Index.html path/to/out.html
    python3 build.py suite suite.html out.html --dusk-only

The block is replaced on every run, so rebuilding is safe. Removing the block returns a page to its earlier look.
Nothing here changes scripts, links, keys or QR codes. The Command Center keeps its own copy in its `public/` folder.

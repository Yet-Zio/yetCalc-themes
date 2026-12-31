# Adding a theme

## The file

Put your theme in a folder of its own: `themes/<id>/theme.json`. The id is what the folder is called. It may have the letters a-z, digits and
hyphens, for example `harbor-night`.

```json
{
  "name": "Harbor Night",
  "author": "Your name or nickname",
  "contact": "https://example.org/you",
  "description": "Deep blue water with warm lamps",
  "license": "CC0-1.0",
  "version": "1.0",
  "background": "#0D1520",
  "keypad": "#13202F",
  "box": "#1B2B3D",
  "pressed": "#2A4057",
  "text": "#E6EDF5",
  "secondaryText": "#9DB0C4",
  "accent": "#F2B66D",
  "clear": "#7FC8D9",
  "equals": "#A8601F",
  "equalsText": "#FFFFFF"
}
```

| Entry | Meaning |
| --- | --- |
| `name` | Shown in the list, 40 characters at most. No other theme may have it |
| `author` | Your name or nickname |
| `contact` | Optional: a web address that starts with `https://`, or an email address. Everyone can see it |
| `description` | Optional: one sentence |
| `license` | One of `CC0-1.0`, `CC-BY-4.0`, `CC-BY-SA-4.0`, `MIT`, `Apache-2.0`, `GPL-3.0-only`, `GPL-3.0-or-later`, `Unlicense` |
| `version` | Raise it when you change the theme |
| `background` | Behind everything. A dark color makes a dark theme, a light color a light theme |
| `keypad` | Behind the keys |
| `box` | Input fields, cards and menus |
| `pressed` | Keys while they are pressed, and selected items |
| `text` | What you type, and most text |
| `secondaryText` | The live result, descriptions and small icons |
| `accent` | The keys, titles, buttons and switches |
| `clear` | The AC key |
| `equals` | The circle of the = key |
| `equalsText` | The = sign itself |

The lines with `//` from the template of the app can stay in the file.

## Before you open a pull request

1. Import the file in the app and look at the calculator, the converter and the settings. The app makes colors that are hard to read
   lighter or darker, and tells you when it does. Better choose such colors again, so that everyone gets what you planned.
2. Use your own colors and your own name for the theme. Please do not use names of brands, films or games.

   You can adapt a well-known theme if its license allows it. Then name its author followed by `(adapted for yetCalc)`, link to the project in
   `contact`, use its license, and add the license text with its copyright line to `licenses/`. Themes without a clear license cannot be added.
3. If you have Python, run `python scripts/catalog.py check`. Otherwise the check runs in your pull request.

Only add files in the folder of your theme, and a license text for an adapted theme. `index.json` and `stats.json` are updated after your pull request is merged, and the theme appears in the
app shortly after that.

## Changing or removing a theme

Open a pull request that changes the file and raises its `version`, or one that deletes the folder. Themes of other people are only changed
with their consent.

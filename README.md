# yetCalc themes

Color themes for [yetCalc](https://github.com/Yet-Zio/yetCalc), a free and open source calculator for Android. In the app, open
Settings > Appearance > Community themes to look at them and install them with one tap.

## Add your theme

1. In yetCalc, open Settings > Appearance > Save a template. You get a file with all colors and explanations.
2. Change the colors, import the file in the app and try it.
3. Add the file here as `themes/<your-theme>/theme.json` and open a pull request.

[CONTRIBUTING.md](CONTRIBUTING.md) has the details. You can do all of it in the browser, without installing anything.

## What is in this repository

| Path | Contents |
| --- | --- |
| `themes/<id>/theme.json` | One theme: its colors, name, author, contact, description and license |
| `index.json` | The list that the app loads. A workflow writes it, please do not edit it by hand |
| `stats.json` | How often each theme was downloaded. Also written by the workflow |
| `scripts/` | The check for pull requests, and the scripts behind the two files above |

Each entry of `index.json` has the `id`, the `file`, its `sha256` hash, `name`, `author`, `contact`, `description`, `license`,
`version`, the day it was `added`, the number of `downloads` and the `colors`. The app only installs a file that has the right hash.

## How popular themes are counted

The app does not report what you install. It loads theme files from the [release](https://github.com/Yet-Zio/yetCalc-themes/releases) of this
repository, and GitHub counts the downloads of release files. Once a day, a workflow copies these numbers to `index.json`. The numbers only
say how often a file was downloaded, not by whom.

## License

Every theme has the license that is named in its file. Solarized, Dracula, Nord, Gruvbox, Catppuccin, One Dark, Tokyo Night and Rosé Pine belong to their
authors, who are named in the files. Their copyright notices are in [licenses](licenses). These are adaptations and not made or approved by the
original projects. Everything else in this repository is under [CC0 1.0](LICENSE).

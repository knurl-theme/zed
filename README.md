# Knurl for Zed

Mid-century modernism for the working desk. A theme for [Zed](https://zed.dev), in light and dark.

<a href="https://knurl-theme.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/poster-dark.webp">
    <img src="docs/screenshots/poster-light.webp" alt="Zed in Knurl Poster">
  </picture>
</a>

## Install

Download [`knurl.json`](https://raw.githubusercontent.com/knurl-theme/zed/main/themes/knurl.json) into `~/.config/zed/themes`:

```sh
mkdir -p ~/.config/zed/themes && curl -fsSL https://raw.githubusercontent.com/knurl-theme/zed/main/themes/knurl.json -o ~/.config/zed/themes/knurl.json
```

Then choose a light and a dark theme in your Zed settings. Zed follows your system between them.

```json
"theme": {
  "mode": "system",
  "light": "Knurl Poster Light",
  "dark": "Knurl Poster Dark"
}
```

## Details

- **Themes.** Poster, Brass, Enamel or Patina. Each theme's main color is used for keywords, links and selection. The rest of the window is gray.
- **Code.** Keywords, functions, types, strings and numbers each have a color of their own. Comments, parameters and properties are gray, and nothing is bold or italic.
- **Contrast.** Code stays readable on the current line, selections, search matches and diffs. The build checks it.

## Develop

Edit the files in `src` and run `python3 build.py`. The colors come from the [Knurl palette](https://github.com/knurl-theme/palette), so change them there. GitHub rebuilds the theme from the palette and publishes the release.

## License

[MIT](LICENSE)

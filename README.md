# Apple Design Principles

An agent skill for designing and reviewing interfaces for Apple platforms (iOS, iPadOS, macOS, tvOS, iPhone Duo and games), based on Apple's Human Interface Guidelines.

**Up to date as of December 2026**, based on the latest Human Interface Guidelines at that time.

A detector script scans your project first, so only the guidance that applies gets loaded.

## Before and after

![The same app screen before and after applying the skill's rules](docs/before-after-screen.png)

<details>
<summary>More: a menu bar, buttons, a form, an alert, a tab bar and a segmented control</summary>

![Components before and after applying the skill's rules](docs/before-after-components.png)

</details>

These are illustrative mockups drawn from the rules in this skill, not recorded agent output.

## What's inside

- `SKILL.md`: the workflow (detect, design, review)
- `references/`: summaries covering platforms, foundations, patterns, components, inputs and technologies
- `scripts/detect_features.py`: finds which references a project needs

Pages and sections only about watchOS or visionOS are out of scope.

## Install

```bash
npx skills add amitpatharkar/apple-design-principles
```

Or copy this folder into the skills directory of any AI coding agent that supports `SKILL.md` files. The reference files also work as plain documentation.

To run the detector yourself:

```bash
python3 scripts/detect_features.py path/to/project --text "what you want to build"
```

## Contributing

Issues and pull requests are welcome. Write guidance in your own words; don't paste text or images from Apple's site. Contributions are released under the same CC0 dedication.

## License

[CC0 1.0](LICENSE): public domain dedication. Use it for anything, no credit needed.

This covers the work in this repository only. The underlying guidelines belong to Apple. Apple and its product names are trademarks of Apple Inc. This is an unofficial project, not affiliated with or endorsed by Apple.

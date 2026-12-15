> [!WARNING]
> Test-Branch – serves exclusively as evidence for DD-13.

# Test-Branch: DD-13 – Shared design rules

This branch is maintained by [Gizem Söylemez](https://github.com/sophialenz46/Yuni/blob/main/docs/contributors/Gizem-Söylemez.md) and compares two different ways of handling shared design values for the Design Decision [DD-13: Shared design rules](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-13.md): a central color variable in `colors.css` versus fixed values in every page CSS file. 

The tests were carried out on this branch only; `main` and the project database were not changed. 

## Test Setup

- Chose the main color variable `--color-accent1` (coral pink, used for buttons and links) as test case
- Checked where the variable is used: 21 lines in 11 CSS files
- Made the same color change to `rgb(120, 80, 200)` (purple) in both options and measured the effort by comparing how many files and lines had to be edited. 

## Option 1: Values per page (no central variable)

The variable `var(--color-accent1)` was replaced by the fixed value `rgb(235, 130, 126)` in all page CSS files. Then the main color was changed. 

| Test | Result |
|---|---|
| Replace the variable by fixed values | 11 files, 21 lines changed |
| Change the main color | 11 files, 21 lines changed |

## Option 2: Central variable in `colors.css`

The variable was restored and the same color change was made only in `colors.css`.

| Test | Result |
|---|---|
| Change the main color | 1 file, 1 line changed |
| All pages show the new color | Successful |

## Comparison 

| | Central variable | Values per page |
|---|---|---|
| Changed files | 1 | 11 |
| Changed lines | 1 | 21 |
| Risk of missing a place or inconsistent values | none | high |

## Sources

- [MDN - Using CSS custom properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties)
- [HWR - Full Stack Web Development Notebook - Introduction to HTML and CSS - Section 3.0](https://hwrberlin.github.io/fswd/html-css.html#3-css)
- [HWR - Full-Stack Web Development GitHub Repository - Branch "sqlalchemy" - Example of central variables usage ](https://github.com/hwrberlin/fswd-app/blob/sqlalchemy/static/css/colors.css)

## Commit References

- [Replace the color variable accent1 with fixed values in all CSS files](https://github.com/sophialenz46/Yuni/commit/38c0c2bde957e4f5279b0194fdd76ac9c11ee71c)
- [Change the main color without variable in all 11 CSS files](https://github.com/sophialenz46/Yuni/commit/8c99fa737c440fb60b5150d7510a0d297b8b6802)
- [Restore the color variable accent1 in all CSS files](https://github.com/sophialenz46/Yuni/commit/cdea70ed9a288c577c11af3a350d47b25e025a26)
- [Align spaces after the restoration with main](https://github.com/sophialenz46/Yuni/commit/bc553fea7f827809e9f9ac38fbc56d6740f57ab5)
- [Change the main color centrally in colors.css](https://github.com/sophialenz46/Yuni/commit/5630cbabd9d646132b1ae7af030c41e6a131fbdb)

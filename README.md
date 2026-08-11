<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Evo-Cucei" src="assets/banner-light.svg" width="100%">
</picture>

# `.github` — organization defaults

</div>

This repository is the **control room** of the [Evo-Cucei](https://github.com/Evo-Cucei)
organization. GitHub reads it automatically: the files here render on the
organization profile and are inherited by every repository that does not define
its own version.

## What is in here

| Path | What GitHub does with it |
| :-- | :-- |
| `profile/README.md` | Rendered as the **organization profile page** at `github.com/Evo-Cucei` |
| `CONTRIBUTING.md` | Linked from the "Contributing" prompt on every issue and PR |
| `CODE_OF_CONDUCT.md` | Shown in every repository's community profile |
| `SECURITY.md` | Powers the **"Report a vulnerability"** flow org-wide |
| `ISSUE_TEMPLATE/*.yml` | Issue forms offered in every repository (blank issues stay enabled) |
| `PULL_REQUEST_TEMPLATE.md` | Pre-fills the description of every pull request |
| `workflow-templates/` | Appears under **Actions → New workflow** for all repositories |
| `templates/CITATION.cff` | Copy into each repo so it renders "Cite this repository" |
| `assets/` | Logos and banners, referenced by raw URL from the profile |

> Defaults only apply where a repository is silent. Any repo can override any of
> these by shipping its own copy — that is the intended escape hatch, not a workaround.

## A note on the tone of these defaults

The profile page is a shop window: nobody has to *do* anything with it, so it can
be as elaborate as we like. Everything else here sits between a person and their
first contribution, so it is deliberately loose:

- **Blank issues are enabled.** A form must never be the reason someone stays quiet.
- **The PR checklist is short**, and the research-grade part is folded into a
  `<details>` block that most PRs can ignore.
- **`CONTRIBUTING.md` opens with six git commands**; every convention lives
  behind a collapsible section further down.
- **CI warns about a missing `CITATION.cff`, it does not fail.** A red X over a
  metadata file teaches nobody anything.

If you tighten any of this later, tighten it when a real problem shows up — not
in advance.

## Assets

| File | Use |
| :-- | :-- |
| `assets/banner-dark.svg` / `banner-light.svg` | Animated profile banner, theme-aware via `<picture>` |
| `assets/make_banner.py` | Regenerates both banners — edit here, never edit the SVGs by hand |
| `assets/evo-cucei-logo.png` | Original organization logo (also the org avatar) |
| `assets/udg-cucei-light.png` / `-dark.png` | UDG / CUCEI institutional lockup, light and dark variants |

```bash
python3 assets/make_banner.py   # after changing the palette, wording or layout
```

The banners animate with pure CSS inside the SVG (no scripts, so GitHub's image
proxy serves them fine) and honour `prefers-reduced-motion`.

> [!IMPORTANT]
> **The banners will not appear in VS Code's Markdown preview.** That preview
> blocks SVG images by default, and `profile/README.md` additionally points at
> `raw.githubusercontent.com` URLs that only resolve once this repo is pushed.
> Neither affects GitHub. To check a banner locally, open the `.svg` file
> directly in VS Code or in a browser.

## Before this goes public

- [x] Contact address set in `CODE_OF_CONDUCT.md` and `SECURITY.md`
- [ ] Enable **Discussions** at the organization level (referenced across these files)
- [ ] Add ORCID and profile links in `profile/README.md` and `templates/CITATION.cff`
- [ ] Upload `assets/evo-cucei-logo.png` as the organization avatar
- [ ] Set the org description and website in organization settings

## Editing the profile

`profile/README.md` renders with GitHub-flavored Markdown: HTML is limited to a
safe subset, there is no CSS, and images must be absolute `raw.githubusercontent.com`
URLs (relative paths do not resolve on the profile page). Mermaid diagrams,
`<picture>` theme switching, `<details>` and alert blockquotes all work — most
other tricks do not. Preview changes in a branch before merging to `main`.

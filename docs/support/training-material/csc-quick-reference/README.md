---
search:
  boost: 0.1
---

# CSC Quick Reference

Contact: @attesillanpaa @JMuff22 @joonas-somero

This folder contains the source of the "CSC Quick Reference" as well as old copies of the PDF and of earlier sources. The current PDF is published in Allas, see [Publishing the PDF](#publishing-the-pdf). Old copies are kept but this may change in the future.

## Source file in repository

The source of the quick reference is the Markdown file `index.md`, found in the repository under _[docs/support/training-material/csc-quick-reference/](https://github.com/CSCfi/csc-user-guide/tree/master/docs/support/training-material/csc-quick-reference)_. The same file is used for two outputs:

* **Web page.** The file is built as part of Docs CSC like any other page, at `/support/training-material/csc-quick-reference/` (it is listed in `not_in_nav` in `properdocs.yml`). This README is excluded from the site with `exclude_docs`. The two-column layout uses Material's grid (`<div class="grid" markdown>`), with one inner `<div markdown>` per column.
* **PDF.** The file is converted with [Pandoc](https://pandoc.org/). The page settings (paper size, margins, font, link colours) are in the YAML block at the top of the file. The Lua filter `pdf.lua` turns the grid into two LaTeX columns and adds the "Updated" date at the bottom.

When editing, keep the content in plain Markdown that both Python-Markdown and Pandoc understand. In particular, avoid raw LaTeX in the file itself, and avoid backslash escapes and backslash line breaks that Python-Markdown would show as literal backslashes.

## Quick reference modal

The hook `hooks/quick_reference` captures the rendered page and adds it to every page of the site as a modal dialog (`overrides/partials/quick-reference-dialog.html`). To open the dialog from a page, link to `#csc-quick-reference`, for example as a button:

```markdown
[Show CSC Quick Reference](#csc-quick-reference){ .md-button }
```

Link to other Docs CSC pages with ordinary relative Markdown links, such as `[FAQ](../../faq/index.md)`, never with `https://docs.csc.fi/...` URLs (the build tests reject those). The hook rewrites the relative links so that they work in the dialog on every page, and `pdf.lua` turns them into full `https://docs.csc.fi/...` URLs, shown as the link text, in the PDF.

## Building the PDF

In this folder, run:

```bash
pandoc index.md --lua-filter=pdf.lua -o csc-quick-reference.pdf
```

This needs Pandoc and a LaTeX distribution (for example TeX Live) with the `multicol`, `helvet` and `geometry` packages.

## Publishing the PDF

The PDF linked from Docs CSC is not served from this repository. It is in Allas, in the `docs-files` bucket (write access with project 2001659):

<https://a3s.fi/docs-files/training-material/csc-quick-reference.pdf>

**Whenever you change `index.md`, also build the PDF again and upload it to Allas**, replacing the old object. Otherwise the web page and the dialog will show different content than the PDF. For example, after `allas-conf project_2001659`:

```bash
rclone copyto csc-quick-reference.pdf allas:docs-files/training-material/csc-quick-reference.pdf
```

Check the result by opening the URL above. The old address `/img/csc-quick-reference/csc-quick-reference.pdf` redirects there (see `redirect_maps` in `properdocs.yml`).

## Older sources

`csc-quick-reference.tex` (LaTeX) and the Word document (`.docx`) are earlier sources of the quick reference. They are no longer the primary source and may be out of date.

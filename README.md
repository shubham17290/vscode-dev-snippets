# VS Code Dev Snippets

12 production-ready **HTML snippets** for Visual Studio Code — boilerplate,
SEO meta tags, navbar, hero section, card, contact form, table, footer and
more. Type the prefix in an HTML file, press `Tab`, and fill in the
placeholders.

> Scope today: **HTML only.** CSS/JavaScript collections are on the roadmap,
> one language at a time — they don't exist yet, so this README doesn't
> pretend they do.

## Snippets

| Prefix | Snippet | Description |
|---|---|---|
| `html5` | HTML5 Boilerplate | Complete HTML5 boilerplate |
| `seo` | SEO Meta Tags | Production-ready SEO meta tags |
| `layout` | Complete Website Layout | Complete responsive website layout |
| `navbar` | Responsive Navbar | Responsive semantic HTML navbar |
| `hero` | Hero Section | Responsive hero section |
| `card` | Responsive Card | Responsive reusable card component |
| `form` | Professional Contact Form | Professional responsive contact form |
| `table` | Responsive Table | Professional responsive HTML table |
| `footer` | Professional Footer | Professional responsive footer |
| `css` | Advanced CSS Link | Advanced CSS stylesheet link |
| `script` | Professional Script Tag | Professional JavaScript script tag |
| `scriptjs` | JavaScript Script | Insert JavaScript file |

Snippets use tabstops and placeholders throughout, choice placeholders where
options exist (form method GET/POST, script defer/async/module), and
`${CURRENT_YEAR}` in the footer/layout.

## Install

This extension is **not on the VS Code Marketplace yet**. Two ways to use it
today:

### Option A — user snippets (quickest)

```bash
git clone https://github.com/shubham17290/vscode-dev-snippets.git
```

1. In VS Code, open the Command Palette (`Ctrl+Shift+P` / `Cmd+Shift+P`) and
   run **Snippets: Configure User Snippets**, then choose **html**.
2. Paste the contents of `snippets/html.json` from the cloned repo into the
   `html.json` file that opens. If you already have HTML user snippets,
   merge the entries into your existing object instead of replacing it.
3. Save, open any `.html` file, type a prefix like `html5` and press `Tab`.

### Option B — run/package as an extension

```bash
git clone https://github.com/shubham17290/vscode-dev-snippets.git
cd vscode-dev-snippets
code .
```

- Press `F5` to launch an Extension Development Host with the snippets
  loaded, or
- package a `.vsix` and install it:

```bash
npm install -g @vscode/vsce
vsce package
code --install-extension vscode-dev-snippets-0.1.0.vsix
```

## Repository structure

```
vscode-dev-snippets/
├── package.json                  # Extension manifest (contributes.snippets)
├── snippets/
│   └── html.json                 # All 12 HTML snippets
├── scripts/
│   └── validate_snippets.py      # Snippet validation (run before PRs)
├── .github/
│   ├── ISSUE_TEMPLATE/           # Bug report + snippet request
│   └── PULL_REQUEST_TEMPLATE.md
├── .vscodeignore
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE                       # MIT
└── README.md
```

## Validate

```bash
python3 scripts/validate_snippets.py
```

Checks that `package.json` parses, every contributed snippet path exists,
each snippet file is valid JSON with `prefix`/`body`/`description`, and no
prefix is duplicated.

## Contributing

New snippets and fixes are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
Please keep prefixes short and descriptive, and run the validator before
opening a PR.

## License

[MIT](LICENSE) © 2026 Shubham Maurya

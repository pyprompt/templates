# PyPrompt templates

The demo projects PyPrompt offers at the end of its home screen's Projects, and the packages its Add Dependency sheet suggests. Each demo is a repository PyPrompt clones into a new project when you tap **Add Project**, so its files, textures and models live there, not in the app.

PyPrompt reads the **latest release** of this repository: its `templates-v1.zip` asset holds [`templates.json`](templates.json) and the `images` folder, at the zip's top level. The app downloads the zip only when the latest release's tag has changed, and keeps the last one for offline use.

```json
{
  "version": 1,
  "templates": [
    {
      "title": "Solar System",
      "summary": "A 3D solar system demo with the Sun and eight textured planets in animated orbits.",
      "repo": "pyprompt/solarsystem",
      "ref": "v0.1.0",
      "color": "indigo",
      "image": "images/solarsystem.png",
      "symbol": "globe.europe.africa",
      "requires": "2.5.1"
    }
  ],
  "packages": [
    {
      "name": "view_effects",
      "title": "View Effects",
      "summary": "Metal view effects for PyPrompt: Wind, Burn and Ripple, wrapped around any view.",
      "repo": "pyprompt/view-effects",
      "ref": "v0.1.0",
      "color": "orange",
      "symbol": "sparkles",
      "requires": "2.5.1"
    }
  ],
  "suggested": [
    { "name": "rich", "summary": "Render rich text, tables, progress bars, syntax highlighting, markdown" }
  ]
}
```

| Field | |
| --- | --- |
| `title` | The name shown. |
| `summary` | One line under the title, on its landing page. Copy the project's `pyproject.toml` `description`, which the app shows once the project is added. |
| `repo` | `owner/name` on GitHub, or an HTTPS clone address. |
| `ref` | The tag, branch or commit to check out. Pin a tag, so a template keeps matching the app versions it was written for. |
| `color` | Optional: a colour name such as `indigo`, or a hex such as `#EBC282`, as in a project's `[tool.pyprompt]`. |
| `image` | Optional: a PNG or JPEG in this repository, such as `images/solarsystem.png`, about 256 px. |
| `symbol` | Optional: an SF Symbol name, shown when there's no `image`. |
| `requires` | Optional: the lowest PyPrompt version that runs it; older versions hide it. |

### `packages`

Git packages from `pyprompt/*` repositories, shown under **PyPrompt** at the top of Add Dependency while the project doesn't have them yet. Adding one writes `<name> @ git+https://github.com/<repo>@<ref>` to the project's dependencies. Every field of a template applies except `image`, plus:

| Field | |
| --- | --- |
| `name` | Optional: the package's name, as in its `pyproject.toml`; the repository's name without it. |

Make a package's repository public before listing it: a private one fails to clone.

### `suggested`

PyPI packages shown under **Suggested** in Add Dependency, in this order: each a `name` and a one-line `summary`, both shown as they are, with no lookup. List only packages with a pure-Python wheel, their dependencies' too. Without the key, or with an empty list, the section is left out.

`version` is the file's format; PyPrompt ignores a file whose version it doesn't know.

## Publishing

The `Update templates` workflow publishes it: daily, by hand (Actions → Update templates → Run workflow), and on every push to `main` that changes `templates.json` or `images`. It runs [`update.py`](update.py), which moves each demo and package to its repository's newest version tag and copies that tag's `pyproject.toml`: `description` as `summary`, and `[tool.pyprompt]`'s `name` as `title`, `color`, `icon` as `symbol` when it's an SF Symbol, and the version in `requires-version = ">=…"` as `requires`. When a demo's new version needs a newer PyPrompt than the listed one, it gets an entry of its own below it, and older versions of PyPrompt keep the one they can run. If anything changed, it commits, zips `templates.json` and `images` into `templates-v1.zip`, and publishes a release with a date tag, such as `2026.12.15`. Every installed PyPrompt picks it up at its next launch.

A version tag is `v1.2.3`; alphas such as `v1.2.3a1` are left alone. To ship a demo's alpha with a new PyPrompt, add a second entry for its repository after the first, with the alpha as its `ref`: PyPrompt 2.6.0 and later show only the last one they support, older versions the one before. The workflow keeps that `ref` until `v1.2.3` is tagged, then removes the second entry.

So a demo's or a package's new version is only a new tag in its own repository (`v0.2.0`); a new demo or package, an image, or a change to `suggested` is a commit here. A change to the file's format ships `templates-v2.zip` beside `templates-v1.zip`, so older apps keep working.

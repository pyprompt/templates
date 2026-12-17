# PyPrompt templates

The demo projects PyPrompt offers at the end of its home screen's Projects. Each one is a repository PyPrompt clones into a new project when you tap **Add Project**, so its files, textures and models live there, not in the app.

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

`version` is the file's format; PyPrompt ignores a file whose version it doesn't know.

## Publishing

The `Update templates` workflow publishes it: daily, by hand (Actions → Update templates → Run workflow), and on every push to `main` that changes `templates.json` or `images`. It runs [`update.py`](update.py), which moves each demo to its repository's newest version tag and copies that tag's `pyproject.toml`: `description` as `summary`, and `[tool.pyprompt]`'s `name`, `color` and `requires`. If anything changed, it commits, zips `templates.json` and `images` into `templates-v1.zip`, and publishes a release with a date tag, such as `2026.12.15`. Every installed PyPrompt picks it up at its next launch.

So a demo's new version is only a new tag in its own repository (`v0.2.0`); a new demo, an image or a symbol is a commit here. A change to the file's format ships `templates-v2.zip` beside `templates-v1.zip`, so older apps keep working.

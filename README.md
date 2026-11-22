# PyPrompt templates

The project templates PyPrompt offers on its home screen besides the built-in App and Package. Each one is a repository PyPrompt clones into a new project, so its files, textures and models live there, not in the app.

PyPrompt reads [`templates.json`](templates.json) from this repository's default branch:

```json
{
  "version": 1,
  "templates": [
    {
      "title": "Solar System",
      "symbol": "globe.europe.africa",
      "summary": "USD planets moved by a scenes system",
      "repo": "pyprompt/solarsystem",
      "ref": "pyprompt-1.2",
      "requires": "1.2"
    }
  ]
}
```

| Field | |
| --- | --- |
| `title` | The name shown, and the new project's name. |
| `symbol` | An SF Symbol name. |
| `summary` | One line under the title. |
| `repo` | `owner/name` on GitHub, or an HTTPS clone address. |
| `ref` | The tag, branch or commit to check out. Pin a tag, so a template keeps matching the app versions it was written for. |
| `requires` | The lowest PyPrompt version that runs it; older versions hide it. |

`version` is the file's format; PyPrompt ignores a file whose version it doesn't know.

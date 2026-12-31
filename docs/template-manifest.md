# The template manifest

`.template-manifest.yml` says which version of the stack a repository is on and which
modules it took. An upgrade agent reads it first.

```yaml
template_version: "0.1.0"   # the version this repository is on
modules:                    # module name -> the version it was adopted at
  setup: "0.1.0"
```

Keep that plain shape: the tests read it with a pattern and no YAML package. The version equals
`version` in `package.json`, and a module's name is the file name of its doc.

A copy of the whole stack is born with every module. A repository that takes only some lists only those,
and drops the docs of the others.

## Renaming a copy

- `name` and `description` in `package.json`;
- `title` in `site/site.json`;
- the examples in `games/`: delete those you do not want, and take a 2D one out of `workspace.blood`;
- `README.md`;
- in `compound.yaml`, what the repository takes from this stack.

## How an upgrade flows

The agent selects the entries of `docs/changelog/` that are newer than the version and name `all` or
a module the repository lists. It applies them in order on a new branch, runs each Verify, raises
`template_version` and opens a pull request. [The whole way](changelog/README.md).

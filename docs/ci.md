# CI Sample Gate

Run the same local gate used by GitHub Actions and GitLab CI:

```sh
make ci
```

The `ci` target composes:

```sh
make fortifications
make sample-gate
```

The sample gate reads directories under `samples/`, validates that each sample
has an `input.txt`, and writes rendered artifacts under
`build/sample-rendered/`.

The failure policy is strict by default:

```sh
make sample-gate MAX_FAILURES=0
```

Use a higher threshold only for exploratory local runs.

`.gitlab-ci.yml` is active in this repository. `docs/github-actions-ci.yml`
contains the equivalent GitHub Actions workflow, kept as a copyable reference so
the pattern can be reviewed without requiring GitHub workflow write scope from
the publisher.

Both CI definitions upload `build/sample-rendered/` as an artifact, so reviewers
can inspect the last rendered state without committing generated files.

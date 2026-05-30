# CI Sample Gate PoC

This tiny repository demonstrates a reusable CI pattern for projects that need
the same fast sample-validation gate in GitHub Actions, GitLab CI, and local
developer workflows. The GitHub Actions workflow is included as a reusable
example at `docs/github-actions-ci.yml`, and GitLab CI consumes the same entry
point from `.gitlab-ci.yml`.

The important part is that both CI systems call one Makefile target:

```sh
make ci
```

That target runs:

- lightweight repository fortifications
- a fast sample gate
- artifact generation under `build/sample-rendered/`

See `docs/ci.md` for the policy and reproduction details.

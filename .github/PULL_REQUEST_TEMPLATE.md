## What changes, and why

<!-- Two or three lines. Link the issue if there is one. -->

## Checks

- [ ] `python3 -I -m unittest discover -s tests_readme`
- [ ] New functionality has a test in `tests_readme/`, added in this pull request
- [ ] `python3 -I scripts/validate.py`
- [ ] `ruff format --check . && ruff check .`
- [ ] I did not edit `person.jsonld` by hand: it is a capture of the site, replaced only by a new capture with `capture.json` updated
- [ ] No secret, token, personal path or e-mail address in the diff, beyond what the site already publishes

By contributing you agree that your contribution is licensed under the terms in `LICENSE`.

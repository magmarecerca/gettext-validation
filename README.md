# Gettext Validation Action

A tool to validate that gettext translation files are translated at 100% and with no errors.

## Usage example

```yaml
name: Validate translation files
on:
  workflow_dispatch:

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Validate .po files
        uses: magmarecerca/gettext-validation@v2
        with:
          folder: ./
```
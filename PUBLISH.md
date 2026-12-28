# First release

1. Register a PyPI account, verify email and enable two-factor authentication. Add a pending GitHub publisher at https://pypi.org/manage/account/publishing/ for project `tidyfields-catalog`, owner `mltomato`, repository `tidyfields-catalog`, workflow `publish.yml`, environment `pypi`.
2. Run **Publish Python catalog** from main in GitHub Actions. Confirm https://pypi.org/pypi/tidyfields-catalog/0.1.1/json contains the MCP ownership marker.
3. Run **Publish MCP listing** from main. Verify `io.github.mltomato/tidyfields-catalog` at https://registry.modelcontextprotocol.io. This step may be retried independently of Python publication.
4. For subsequent npm releases, configure a GitHub trusted publisher in package settings. Use owner `mltomato`, repo `tidyfields-catalog`, workflow `npm-stage.yml`, no environment and only stage permission. Configure when a new release is ready, as unused connections expire after two days.
5. Increment node/package.json for new releases. Run Verify and stage npm releases from main. The default verifies only. Select stage to request owner review. Approve the correct version in npm Staged Packages, then check npm view tidyfields-catalog version. Never resubmit a pending version.

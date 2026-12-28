# First release

1. Register a PyPI account, verify email and enable two-factor authentication. Add a pending GitHub publisher at https://pypi.org/manage/account/publishing/ for project `tidyfields-catalog`, owner `mltomato`, repository `tidyfields-catalog`, workflow `publish.yml`, environment `pypi`.
2. Run **Publish Python catalog** from main in GitHub Actions. Confirm https://pypi.org/pypi/tidyfields-catalog/0.1.1/json contains the MCP ownership marker.
3. Run **Publish MCP listing** from main. Verify `io.github.mltomato/tidyfields-catalog` at https://registry.modelcontextprotocol.io. This step may be retried independently of Python publication.
4. For the first npm release, register and verify your account and enable 2FA. In a trusted local terminal at the repository root run the commands below. Check the username and package availability before publishing. Stop if another owner has taken the name.

```sh
npm login
npm whoami
npm view tidyfields-catalog
npm publish ./downloads/0.1.0/tidyfields-catalog-0.1.0.tgz --access public
npm view tidyfields-catalog@0.1.0 version
```

Never commit registry credentials or paste them into chat. These workflows are manual. A successful build alone does not imply a registry release.

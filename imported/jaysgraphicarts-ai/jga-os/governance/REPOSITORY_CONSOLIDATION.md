# JGAOS Repository Consolidation Record

## Canonical identity

- GitHub account: `jaysgraphicarts-ai`
- Administrative email target: `jgaos2026@gmail.com`
- Canonical repository: `jaysgraphicarts-ai/jga-os`

The email address must be added and verified in GitHub account settings before it can become the primary account email or a verified commit identity.

## Consolidation model

`jga-os` is the monorepo and publication spine. Existing repositories remain intact until their content and history are imported, scanned, validated, and tagged.

```text
jga-os/
├── apps/
├── platform/
│   └── sovereign-stitch-core/
├── bricks/
│   └── sb688/
├── archive/
│   ├── desktop/
│   ├── projects/
│   └── connector-test/
├── evidence/
├── governance/
└── tools/
```

## Repositories owned by the connected account

| Source repository | Destination | Visibility | Treatment |
|---|---|---:|---|
| `jaysgraphicarts-ai/jga-os` | repository root | Public | Canonical spine |
| `jaysgraphicarts-ai/jga-sovereign-stitch-core-v4` | `platform/sovereign-stitch-core/` | Private | Import only after secret scan |
| `jaysgraphicarts-ai/sb688` | `bricks/sb688/` | Public | Preserve tests and evidence |
| `jaysgraphicarts-ai/Projects` | `archive/projects/` then sort | Private | Inventory before migration |
| `jaysgraphicarts-ai/Desktop` | `archive/desktop/` then sort | Private | Treat as unclassified source material |
| `jaysgraphicarts-ai/gh-connector-test` | `archive/connector-test/` | Private | Retain only useful connector fixtures |

## Import gates

A source repository may be folded into the monorepo only when all gates pass:

1. No credentials, private keys, tokens, customer data, or local machine secrets are present.
2. Source branch and commit SHA are recorded.
3. Tests pass before and after relocation.
4. License and ownership are known.
5. Duplicate files are resolved deliberately, never by blind overwrite.
6. Public and private boundaries remain explicit.
7. An import manifest records file hashes and destination paths.
8. The source repository is archived only after the monorepo copy is verified.

## Account rules

- Use one GitHub identity for JGAOS work: `jaysgraphicarts-ai`.
- Use `jgaos2026@gmail.com` as the administrative and verified commit email after GitHub verification.
- Do not place passwords, API keys, recovery codes, PFX files, cluster secrets, or owner credentials in any repository.
- Keep production secrets in a secret manager or machine-local protected store.

## Status

Current consolidation state: `AUTHORIZED_NOT_YET_IMPORTED`

The canonical destination is locked. Source repositories have not been deleted or archived. No repository is considered merged until its import manifest and verification evidence are committed.

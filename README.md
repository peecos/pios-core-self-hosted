# PIOS Core Self-Hosted

[Dedicated product website](https://peecos.github.io/pios-core-self-hosted/) · [peecos umbrella](https://www.peecos.org/)

This repository contains the public PIOS Core Self-Hosted VM path. It provides
data-empty setup, packaging, validation, install, and verification materials
only.

The current published stable Starter is [v0.1.0](https://github.com/peecos/pios-core-self-hosted/releases/tag/v0.1.0),
released August 1, 2026, for local `arm64` QEMU/qcow2. Read its release notes for
the current artifact and verification boundary. Older candidate/provider notes
retain their original scope and date; provider imports have separate readiness
evidence. An `x86_64` release is not published in that release.

Start here:

1. Read `docs/install/pios-starter-disk-image.md` for the neutral Starter and
   Owner Bind boundary.
2. Read `docs/install/owner-agent-handoff.md`.
3. Review `docs/install/release-verification.md`.
4. Check provider status in `docs/install/provider-readiness-matrix.md`.
5. For local use, follow `docs/install/self-hosted-qemu-local-vm.md`.

Boundaries:

- no owner data is included;
- no private manifests are included;
- no private key material is included;
- Corebox is an optional, local-first companion release distributed alongside
  PIOS Starter; it is not embedded in the PIOS Starter Disk Image or required
  by the Core runtime;
- provider support is limited to what the readiness matrix explicitly states;
- AWS owners should normally use `https://github.com/peecos/pios-core-aws-template`.

## Open by Design

Use this path, study it, adapt it, operate it independently, or fork it. Code,
release tooling, and install materials use Apache-2.0. Independent
implementations and compatible services are welcome. Names and official
endorsement claims are handled separately only to prevent confusion.

See [OPENNESS.md](OPENNESS.md) for the plain-language guide and
[LICENSE](LICENSE) for the formal terms.

Want to help? See [peecos.org/get-involved](https://www.peecos.org/get-involved)
and [CONTRIBUTING.md](https://github.com/peecos/.github/blob/main/CONTRIBUTING.md).

## License and Attribution

Code, schemas, scripts, release tooling, and install documentation in this
repository are licensed under the Apache License 2.0.

Copyright (c) 2026 Valto Loikkanen / peecos.

The broader PIOS 2.0 framework documentation is published separately under
CC BY 4.0 in `https://github.com/peecos/pios`.

The names `peecos`, `PIOS`, `PIOS Core`, `Cotton`, and associated logos or
marks are not licensed under Apache-2.0. See `TRADEMARKS.md`.

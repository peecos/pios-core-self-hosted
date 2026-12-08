# Verify and extract PIOS Starter v0.1.0

This guide is for the stable arm64 QEMU release published August 1, 2026.
It covers download verification and extraction. Local boot configuration and
Owner Bind are separate steps. The historical rc1 guide describes a different
package and must not be used as this release's download procedure.

## Download the signed release

Use the [v0.1.0 release](https://github.com/peecos/pios-core-self-hosted/releases/tag/v0.1.0).
Download its assets together into a fresh directory, including the archive,
SHA256SUMS, SHA256SUMS.sig, public key, manifests and release notes.
Read the [stable release notes](../releases/v0.1.0/RELEASE-NOTES.md) and
[published release proof](../releases/v0.1.0/RELEASE-PROOF.md).

The archive is `pios-starter-v0.1.0-arm64.tar.zst`. Its SHA-256 is:

```text
be414ea8098a91aba4b12785368045c4acd742e9f8fad279affc546fc65cedae
```

Confirm the public key against the independently obtained canonical peecos key:
[repository public key](../release-keys/peecos-release-signing-key.pub) and
[fingerprint](../release-keys/peecos-release-signing-key-fingerprint.txt).
The expected public-key file SHA-256 is:

```text
0c33f7ed09c2dcf37399cdca72096c076156689d9a636f37730a3ea139891d0f
```

## Verify before extracting

Use OpenSSL 3.x for the Ed25519 signature. The macOS system LibreSSL may not
support these options; explicitly use your installed OpenSSL 3 executable.

```sh
openssl pkeyutl -verify -rawin -pubin \
  -inkey peecos-release-signing-key.pub \
  -in SHA256SUMS -sigfile SHA256SUMS.sig
sha256sum -c SHA256SUMS
```

On macOS use `shasum -a 256 -c SHA256SUMS` for checksums. Stop on any signature
or checksum failure. The displayed digest above is a cross-check, not a
substitute for signature verification.

## Extract and inspect

With tar and zstd support installed, from the verified download directory:

```sh
tar --zstd -xf pios-starter-v0.1.0-arm64.tar.zst
cd pios-starter-v0.1.0-arm64
sha256sum -c pios-starter-v0.1.0-arm64.qcow2.sha256
qemu-img info pios-starter-v0.1.0-arm64.qcow2
```

On macOS substitute `shasum -a 256 -c` for `sha256sum -c`.
The package contains README.md, release-manifest.json, the QCOW2 and its
checksum file. The image must be QCOW2 without a backing file, with SHA-256:

```text
621499be6b737cebaa72496ddab48b9ef9029cdef6d00913796a83292f91f3e8
```

## Before local boot

Read the signed release notes and the extracted package README and manifest
before preparing a local arm64 QEMU environment. Retain the verified original
image and use a separate working copy or overlay for boot. The published proof
covers neutral local boot; this guide does not establish new host compatibility
or supply an owner provisioning configuration. The release-bound orientation is
inside the image at `/opt/pios-core/docs/starter/`.

Some construction-time manifests retain candidate or not-published wording;
publication status comes from the stable GitHub release and its release proof.
This Core Starter is distinct from the Staff in a Box and Liquid golden images.
Owner binding, personal data, hosted endpoints and provider imports require
their own setup and acceptance.

# Security Policy

## Reporting a vulnerability

Please **do not open a public issue** for a security problem.

Use GitHub's private reporting on the affected repository:
**Security → Report a vulnerability**. If that is unavailable, email
**[diego.oliva@academicos.udg.mx](mailto:diego.oliva@academicos.udg.mx)**
with `[SECURITY]` in the subject.

Include what you found, how to reproduce it, and the impact you think it has.
We aim to acknowledge within **5 working days**. This is an academic group, not
a 24/7 security team — please be patient, and we will keep you updated.

## Scope

Most repositories here are research code: reference implementations,
experiments and notebooks, not hardened production services. Still worth
reporting:

- Leaked credentials, tokens or API keys in code or history
- Code that executes untrusted input (pickle loads, `eval`, unsafe deserialization)
- Vulnerable pinned dependencies in a package we publish
- Personal or sensitive data present in a committed dataset

Out of scope: theoretical weaknesses with no practical impact on this code, and
findings against third-party services we merely link to.

## If you leaked a secret in a commit

1. **Rotate the credential immediately.** Assume it is compromised — deleting
   the commit does not un-publish it.
2. Tell a maintainer so history can be scrubbed and the push protection settings reviewed.
3. Do not force-push over shared branches on your own.

## Supported versions

Unless a repository states otherwise, only the latest release on `main` receives
fixes. Repositories marked `status: archived` are preserved as published and are
**not** maintained — audit them before any production use.

<!-- The GitHub OIDC doc's evaluation (the collaborator's ask, 2026-11-28): docs.github.com/en/actions/concepts/security/openid-connect — evaluated against the trusted-publishing corpus the same sitting; a separate birth (the store's files born whole, never patch-mutated — the protected-surface guard's law). -->

# The GitHub OIDC doc — evaluated

VERDICT: THE SHAPE CONFIRMED — the doc's flow (the provider-side trust, the per-job token, the claim match) is the corpus's mechanism exactly; no custom machinery (the pypi-publish action owns the exchange; getIDToken() the custom-action path, never ours).

THE ENVIRONMENT LOAD-BEARING AT THE TOKEN: the sub claim carries repo:owner/repo:environment:pypi — the environment rides IN the cryptographically verifiable identity; PyPI's trust entry matches token-attested facts, never config-file claims.

ONE NEW DATUM (named, no action): repos created after 2026-07-15 carry the immutable subject format (owner/repository IDs, not names) — this repo (born 2026-11-26) qualifies; PyPI's name-based publisher entry resolves at registration; no composition change.

TWO SECTIONS PRICED NON-APPLICABLE: repository custom properties (ABAC — an org/enterprise-level feature; a personal repo's lane never ours); Dependabot OIDC (private-registry authentication; our publish the public index).

The doc's hardening pointer already priced in the composition: persist-credentials: false, the job-scoped id-token: write, the manual-approval environment.

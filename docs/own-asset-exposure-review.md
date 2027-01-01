# Own-asset exposure review with Censys

This page describes a defensive operating pattern for Censys: querying internet-wide scan data to see how assets the operator owns appear from the outside. It is
written for operators reviewing their own attack surface. It does not describe
how to investigate, probe, or collect information about systems belonging to
anyone else, and every example identifier in this cookbook is synthetic, using
reserved example domains and documentation address ranges.

## Authorization and scope record

Before any run, write down the scope in a record that a reviewer can audit
later. Name the assets in scope by identifier, the person or team that owns
them, the approver who authorized the review, the date range in which the
review may run, and the question the review is meant to answer. Authorization
to review one domain or address range does not extend to a subsidiary, a
vendor, a customer, or a similarly named organization; each needs its own
record. If ownership of an identifier cannot be established from the asset
register, registrar account, or cloud account, leave it out of scope until it
can. Keep the scope record with the results, because findings without their
authorization context cannot be shared, retained, or defended later.

## Building the own-asset inventory

Begin with the organization's own address ranges, cloud accounts, and domain list from the asset register, and query only for those identifiers. For each returned host, record the address, observed services, certificate names, observation timestamp, and the internal owner. The defensive value is the delta: a service visible externally that the asset register says should be internal, or a certificate naming a system nobody claims, is a finding to route to its owner, not a curiosity to collect.

## Rate limits and source etiquette

Public sources and APIs are shared infrastructure with published limits.
Configure conservative request rates, honor provider quotas and terms, cache
results instead of re-querying, and stop when a source signals throttling
rather than retrying aggressively. API keys belong in the operator's secret
store, never in this repository, in shell history shared with others, or in
result files; record only that a keyed source was enabled and who owns the
key. Schedule recurring reviews at a cadence the sources can sustain, and
prefer a complete review of a narrow scope over a partial sweep of everything.

## Data handling and retention

Results describe the organization's own exposure, which makes them sensitive
even though every input was public. Store them with access limited to the
teams that own the findings, encrypt them at rest where the platform supports
it, and set a retention period tied to the review cadence: long enough to diff
against the next review and to prove a finding was remediated, short enough
that stale inventories do not accumulate. Redact personal data that is not
needed for remediation before sharing summaries, and never publish raw result
files. When retention expires, delete results and the scope record together,
or archive both under the same access rules as incident records.

## Validation against known assets

Validate against a host whose external posture is already documented, such as a public web server with a known certificate and a single expected service. The review should reproduce that known posture before any unfamiliar result is trusted. Cross-check timestamps, because scan data describes the moment of observation, and confirm current state through the organization's own monitoring before raising a ticket.

## False-positive triage

Reassigned cloud addresses, shared hosting, stale observations, and banners inherited from a previous tenant all produce false positives. Triage by matching certificate names and service details against the asset register, checking whether the address was owned at observation time, and confirming with the network owner. Mark each result confirmed, stale, shared-infrastructure, or not-ours with the reasoning preserved.

## Failure modes

API quotas exhaust mid-review, query syntax changes between platform versions, and coverage varies by protocol and region, so absence of a result is not proof of absence of exposure. Log the query text, account tier limits encountered, observation dates, and any truncated result sets, and schedule the review so a partial result is labeled partial.

## Reporting

Report findings as inventory deltas with owners and dates: what is newly
visible, what disappeared, what remains unexplained, and what was confirmed
expected. State coverage honestly, including sources that failed, quotas that
truncated results, and scopes that were excluded. A short report that a
service owner can act on is worth more than a raw dump, and every unexplained
item should leave the review with a named owner and a follow-up date. Close
the loop by re-running the same scope after remediation and recording that
the finding is gone, rather than assuming the fix worked.

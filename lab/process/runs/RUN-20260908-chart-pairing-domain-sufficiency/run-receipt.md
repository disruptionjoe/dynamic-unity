---
title: "Chart, pairing, and domain sufficiency audit — run receipt"
status: complete
doc_type: governed_run_receipt
created: 2026-09-08
run_id: RUN-20260908-chart-pairing-domain-sufficiency
work_id: CHART-PAIRING-DOMAIN-SUFFICIENCY-AUDIT
claim_id: HC-DU-231
owner_repo: dynamic-unity
---

# Disposition

```text
EXACT_GENERALIZED_PENCIL_HANDOFF
+ RESPONSE_WITHOUT_MATCHED_RULER_IS_INSUFFICIENT
+ HILBERT_CONVERGENCE_DOES_NOT_IMPLY_FORM_OR_GRAPH_TRANSFER
+ GU_K158_K159_IS_A_SUPPLIED_POSITIVE_CONTROL
+ NO_RECORD_INTERFACE_SOURCE_BORN_PREDICTION_PAPER_OR_SUCCESSOR
```

# Result

For an invertible nonunitary chart `U`, the transformed response
`R=U^(-*)HU^(-1)` preserves the spectrum of `H` only as the generalized pencil
`R-zM`, where `M=U^(-*)U^(-1)` is the chart-induced Gram ruler. The exact
two-dimensional witness gives ordinary polynomial `z^2-5z+3` after dropping
`M`, but the correct generalized polynomial `z^2-4z+3` when `M` is retained.

K159 supplies the domain counterpart: its point boundary lies in the free
Hilbert scale exactly for `s<1/2`, not at the quadratic-form endpoint and not
in the operator graph. Weak-carrier convergence therefore cannot certify a
stronger-domain handoff.

This concretely validates `HC-DU-206`'s requirement that a common-view packet
carry sufficient ruler response. It also adds domain topology as explicit
handoff data. It does not satisfy `HC-DU-230`: GU's source artifact explicitly
leaves the carrier model, extension, polarization, couplings, domain, state,
and observable supplied and derives no instrument, material record, Born rule,
or empirical prediction. The portfolio remains `no_ready`.

# Validation

- `python3 tests/du_chart_pairing_domain_sufficiency_probe.py` — **PASS**,
  `13/13` exact checks.
- `python3 tests/du_common_view_closure_probe.py --write-artifact` — **PASS**,
  `10/10` controls.
- `python3 tests/du_agent_orientation_contract_probe.py --write-artifact` —
  **PASS**, `37/37`, `382` unique findings, `129` current references, no active
  or executable action, and `7,284` cold-start words.
- Current YAML/schema/semantic assertions, Python compilation, and
  `git diff --check` — **PASS**.

# Repository transition

- `HC-DU-231` and `NI-DU-269` are banked.
- `CURRENT-RESEARCH.yaml` advances from revision 180 to 181.
- No sibling repository, Drafting Factory, provider, hardware, paper, or
  external action is activated.

# Durable files

- `explorations/chart-relative-response-generalized-pencil-ruler-and-domain-handoff-boundary-2026-09-08.md`
- `tests/du_chart_pairing_domain_sufficiency_probe.py`
- this run plan and receipt

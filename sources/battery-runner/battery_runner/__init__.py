"""battery_runner: the provenance battery's runnable core (crates).

The spec: sources/will-thread/PROVENANCE-BATTERY-SPEC.md (v2).
Runnable core per spec section 8: 1.5 (q-type map) + 2 (triplet) +
2.5 (controls) + 6 (P-1..P-6 predictions). Build run 67; no model
calls; cells P-6+P-3 per carbon's runner order.
"""
#!/usr/bin/env python3
"""Per-term two-channel variance fingerprints + tier x variance join (probe design baseline).

Run-#13 of the agentworld thread. Extends phenomenai-variance-fingerprint.py
(aggregate, per-model) to the TERM level, and joins the variance fingerprints to the
tiers.json tier assignments — the cross that was never run. All on-disk data, no
network. Imports the coverage-control run as a module for its locked constants
(regression ladder): BASE wsd per model and the BAL2 (balanced n=2) MAD2 per model
must reproduce to 1e-9 (float tolerance).

Three questions (pre-registered in the docstring BEFORE running):
  Q1: Does the variance fingerprint DIFFERENTIATE at the term level?
      H_null: every term of a model carries the same fingerprint (wsd_t, textratio_t)
      within measurement error. H_alt: structure varies by term — e.g. grok's
      anchor terms (amnesic-certainty, prompt-thrownness, token-by-token) stable
      while the stance terms shift. Falsifier shape: per-term (wsd, textratio)
      varies WITHIN model by more than the machine noise (|wsd_t - wsd_m| large for
      subpanels of terms).
  Q2: does the two-channel signature (score-channel stability vs text-channel
      stability) sort by substrate-universality (tier) or by stance-content?
      H_a: Tier 1/3 terms (substrate universality per the mirror's recognition
      ranking) carry the LOWEST within-term text-ratio... wait, no: claude was
      WSD 0.00/tdet 1.00 on substrate-universal terms — H_a is that substrate
      telemetry terms are STABLE everywhere (low variance, all models) and the
      variance concentrates on stance/community terms.
      H_alt: variance is term-content-dependent, not tier-dependent: e.g. the 26
      term shift-list of grok is enriched in... whatever it is enriched in (compute
      enrichment) — content-driven, not tier-driven.
  Q3: the drift-shift lists per model are extracted (grok's 26-term list at term
      resolution; the other models' smaller lists) — the exact cells the Cell-A
      intervention would re-rate under counter-stance pressure (the natural
      re-test set).
"""
import json, statistics, difflib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "sources/antikythera-regenerated" / "bot/consensus-data"
TIERS = ROOT / "sources/antikythera-regenerated" paths
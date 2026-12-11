# RootCauseDRC: Causal Diagnosis and Verifier-Gated Repair of Physical-Design Rule Violations

## Status

Working manuscript. The repository now contains an executable Milestone-1
harness. Its synthetic scores validate software behavior only and are not
claimed as learned-model or production-layout results.

## Abstract

Physical-design rule violations are traditionally debugged through a manual
loop of marker inspection, geometric reasoning, layout modification, and
signoff reruns. Recent language- and vision-based agents can propose layout
edits, but a disappearing marker does not establish a correct diagnosis or a
safe repair. We introduce **RootCauseDRC**, a verifier-gated framework for
causal diagnosis and bounded repair of post-route design-rule violations. Each
violation is represented using rule semantics, local multilayer geometry, net
connectivity, hierarchy, routing context, and prior repair outcomes. The agent
first predicts an engineering root-cause class and supporting evidence, then
ranks typed repair operations constrained by design ownership and geometric
limits. A transactional executor applies each candidate to an isolated
checkpoint; fast geometry and connectivity checks reject unsafe candidates
before an independent DRC and regression stage determines acceptance. We also
define an open evaluation protocol based on reproducible SKY130/OpenROAD
designs with controlled, causally labeled defects and clean/faulty/repaired
layout triplets. Unlike evaluations that report only marker removal, the
protocol measures root-cause macro-F1, selective accuracy under abstention,
validated closure, newly introduced violations, connectivity preservation,
edit cost, and runtime. The current artifact implements the complete protocol
interface on synthetic same-layer spacing cases; independent KLayout and
OpenROAD experiments are the next evaluation stage.

## 1. Introduction

DRC closure is not simply a geometric search problem. The marker identifies a
failed constraint, but the engineering cause may lie in congestion, a residual
jog, pin access, a fixed obstruction, or a nearby via. Different causes can
produce similar marker geometry while requiring different safe actions.
Conversely, moving geometry until one marker disappears may create another
violation, alter connectivity, or consume resources needed by neighboring
nets.

RootCauseDRC therefore separates five decisions that are frequently collapsed
into a single generation step: diagnosis, evidence localization, typed action
selection, execution, and acceptance. Only the last step can promote a layout,
and it is controlled by deterministic tools.

The proposed contributions are:

1. A causally labeled benchmark with clean, faulty, and repaired layout
   triplets and explicit net/shape provenance.
2. A typed representation combining rule semantics, polygon geometry,
   connectivity, hierarchy, routing context, and repair history.
3. A root-cause-first agent that can abstain rather than forcing an unsafe
   edit.
4. Transactional repair with fast prechecks followed by independent DRC,
   connectivity, and protected-rule regression checks.
5. An evaluation that measures diagnosis and closure separately under
   design-disjoint and counterfactual splits.

## 2. Problem formulation

Given a violation marker, rule definition, local layout state, and design
context, predict a root-cause distribution and an evidence set. The system may
abstain. Otherwise it proposes a ranked list of bounded actions. An action is
successful only when an independent checker confirms the target violation is
removed, no new protected violation is introduced, connectivity is preserved,
and protected geometry is unchanged.

## 3. Root-cause taxonomy

The initial taxonomy contains routing congestion, residual jog or detour, pin
access, fixed obstruction or macro boundary, via/cut proximity, and a mandatory
unsupported/ambiguous class. The taxonomy describes engineering mechanisms,
not merely rule names.

## 4. System architecture

The pipeline ingests checker markers and layout/net context, constructs a
normalized `ViolationCase`, predicts cause and evidence, ranks typed actions,
applies one action to an isolated checkpoint, and verifies the candidate.
Rejected candidates are rolled back and retained as negative evidence.

## 5. Evaluation protocol

The primary split is design-disjoint. Motif families are grouped so translated
or near-duplicate windows cannot cross train and test sets. Diagnosis metrics
include macro-F1, per-class recall, calibration, and selective risk. Repair
metrics include top-k validated closure, new violations, connectivity
regressions, edit cost, attempts, and runtime.

Required baselines are a deterministic heuristic, report-only language model,
raster-only vision model, typed graph model, direct-edit agent without explicit
diagnosis, and the full system. Ablations remove rule text, connectivity,
polygon graph, image, repair memory, explicit diagnosis, and independent
verification.

## 6. Milestone-1 artifact validation

The initial artifact generates deterministic same-layer spacing violations and
labels them using explicit synthetic context. A rule baseline reads those same
features, and a typed shift action is accepted only after an independent
geometry/connectivity/protected-shape verifier succeeds. This stage tests data
contracts, rollback logic, metrics, and reproducibility. Because labels and
features share the generator, its numerical diagnosis score is not scientific
evidence and will not appear in the final results table.

## 7. Planned experiments

The next experiment replaces the internal spacing oracle with KLayout on
SKY130-compatible GDS windows. It will retain checker commands, logs, marker
databases, and clean/faulty/repaired files. The following stage extracts motifs
from OpenROAD-routed GCD, AES, and Ibex designs and evaluates design-disjoint
generalization.

## 8. Limitations and threat model

The framework does not permit unrestricted layout rewriting. It assumes
accurate net ownership, protected-object annotations, and deterministic checker
execution. A locally accepted edit does not imply full-chip signoff; acceptance
must expand to relevant neighboring rules and downstream checks. Public PDKs
also underrepresent the complexity and confidentiality constraints of
production signoff decks.

## 9. Conclusion

RootCauseDRC treats a DRC fix as a verified causal intervention rather than a
marker-deletion task. The intended contribution is not that an LLM can move
geometry, but that diagnosis, bounded action, and independent acceptance can be
measured and improved separately.

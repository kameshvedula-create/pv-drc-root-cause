# Experimental roadmap

## Milestone 1 — executable harness (current)

- Synthetic same-layer spacing cases with explicit causal labels
- Deterministic diagnosis and abstention baseline
- Typed, transactional repair and independent regression verifier
- Reproducible JSON metrics and unit tests

Exit criterion: 200 cases generated deterministically; all supported repairs
close the target violation; fixed/ambiguous cases are not edited; zero accepted
connectivity regressions.

## Milestone 2 — independent KLayout checker

- Emit GDS/OASIS windows rather than rectangle-only JSON
- Generate a minimal SKY130-compatible spacing deck
- Parse checker markers back into `ViolationCase`
- Require KLayout output, not the internal geometry routine, for acceptance

Exit criterion: clean/faulty/repaired triplets for at least 50 cases, with
checker commands and logs retained.

## Milestone 3 — OpenROAD routed designs

- Route GCD, AES, and Ibex in SKY130
- Extract legal candidate motifs and inject controlled defects
- Preserve DEF/ODB checkpoints and net ownership
- Split by design and motif to prevent geometric leakage

Exit criterion: at least 200 independently validated cases and one full-design
repair demonstration.

## Milestone 4 — learned diagnosis

- Report-only text baseline
- Raster-window model
- Typed polygon–net–rule graph model
- Root-cause-first repair agent with calibrated abstention

Exit criterion: complete diagnosis, repair, safety, generalization, and
ablation tables generated from a frozen evaluation manifest.

## Publication policy

Synthetic-harness scores are engineering validation only. A paper submission
must distinguish marker removal from causal diagnosis and must report failed,
abstained, and regressed cases—not only successful repairs.

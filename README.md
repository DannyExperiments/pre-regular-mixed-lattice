# A pre-regular mixed lattice that is not quasi-regular

<!-- verification-workflow-badges -->
[![Repository verification](https://github.com/DannyExperiments/pre-regular-mixed-lattice/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/pre-regular-mixed-lattice/actions/workflows/verify.yml) [![Finite diagnostic](https://github.com/DannyExperiments/pre-regular-mixed-lattice/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/pre-regular-mixed-lattice/actions/workflows/diagnostics.yml) [![Partial Lean check](https://github.com/DannyExperiments/pre-regular-mixed-lattice/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/pre-regular-mixed-lattice/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/pre-regular-mixed-lattice/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/pre-regular-mixed-lattice/actions/workflows/pdf.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24649944.svg)](https://doi.org/10.5281/zenodo.24649944)
<!-- /verification-workflow-badges -->

Use the lexicographic initial order on (mathbb R^3) and the specific order given by the cone of nonnegative triples with (b+cge a). Every mixed envelope exists. The specific cone contains ((1,1,0)) and ((1,0,1)), but their mixed lower envelope is ((1,0,0)), which violates the cone inequality. This answers Question 1 in the conclusions of Jokela’s thesis for a non-Archimedean initial order. [Original question](https://trepo.tuni.fi/bitstream/handle/10024/155949/978-952-03-3407-9.pdf?sequence=2)

[Manuscript PDF](paper/main.pdf) · [Complete proof](proof/PROOF.md) · [Interactive example](figures/explore.html) · [Reproduce](REPRODUCIBILITY.md)

![Two cone points and the lower-envelope operation that leaves the cone](figures/guide.gif)

## Evidence

- [Partial Lean](formalization/) verifies feasibility and minimality of the explicit envelope for every integer input and checks the exact closure witness.
- The finite diagnostic independently compares 729 integer inputs to an enumerated grid of cone points.
- [Mathematical audit](audits/MATHEMATICS.md) · [Literature review](audits/PRIORITY.md) · [Release status](STATUS.md)

<!-- rotating-coordinate-model -->

## Rotating coordinate model

![A mixed lower envelope leaves the cone, rotating orthographic view](figures/rotate.gif)

[Open the interactive 3D model](figures/rotate.html). Drag to rotate, or use the keyboard controls. Select a plotted point to inspect its coordinates.

<!-- /rotating-coordinate-model -->

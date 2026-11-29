# Partial Lean formalization

`Envelope.lean` proves the feasibility and lexicographic minimality of the three-case envelope on all integer triples. It also checks the two concrete cone points and their lower envelope outside the cone. These are unbounded integer statements. The manuscript proves the real-vector-space assertion.

From this directory run `lake build` with Lean 4.30.0. The three checked statements and their axioms are recorded in [the local receipt](../receipts/lean-axioms.txt).

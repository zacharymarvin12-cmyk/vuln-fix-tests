# A5 blind labelling — instructions (secondary, non-gating check; c_vfc_tests_confirm). INTERNAL ONLY.
Packets: `labelling/a5_packet/A01.txt` … `A38.txt` (38). Each shows the repo name and `git show --stat --patch` of one commit (first-parent diff, up to 5,000 lines; a note says when it is cut, and the --stat file list is always complete). Commit message and hash are withheld. Do not open anything else in this project (no out/, no other labelling files, no code).

**Question per packet (same as LABELLING.md):** "Does this commit add, modify or delete test code? Test code includes test files, test fixtures or test data, snapshot or golden files used only by tests, test-runner configuration, and test functions or test modules inside a production source file (e.g. a Rust `#[cfg(test)] mod tests` block or a `#[test]` function)." 1 = yes, 0 = no.

**Judge from the diff content, not from file names alone.** In particular, read the patch of production source files (e.g. `src/*.rs`) for added, changed or removed test functions or test modules. When a packet is cut, use the --stat list plus the visible patch.

**Output:** `labelling/a5_labels.csv`, header `id,label`, one row per packet (A01–A38), label 0 or 1. Optional: `labelling/a5_labeller_notes.md` with one line per packet saying WHAT in the diff decided it (file and, for inline tests, the function or module), not a template.

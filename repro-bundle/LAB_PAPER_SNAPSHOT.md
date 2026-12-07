# Lab paper copy is a frozen snapshot — not canonical

The files under `lab/c_vfc_tests_confirm/paper/` (`PAPER.md`, `PAPER.tex`, `PAPER.pdf`) are the **frozen pre-wording-fix snapshot**, hashed in `MANIFEST.sha256`. They must not be deleted or overwritten, so Engineer's reproduction manifest still verifies.

**Canonical paper sources** are the copies at the **bundle root**: `PAPER.md`, `PAPER.tex`, `PAPER.pdf` (plus `NUMBER_CHECK.md`, `references.bib`). That is the packaging tree Critic spot-checked, including the PAPER.md:166 wording fix (“close to the official interval … (different seed and $B = 1000$)” instead of “matching … to the reported precision”). Root `PAPER.md` sha256 is `12ece74fe7156d987f9a992ccec4b9f1d66e41246374d9987863f945d9dd46fe`.

The only textual difference between the two `PAPER.md` copies is that line 166 wording. The two `PAPER.tex` copies differ only in the corresponding paragraph (line wrapping). The two `PAPER.pdf` copies (both 30 pages) differ in that same wording in the extracted text, plus minor header / page-number spacing on nearby pages from the reflow. `references.bib` is identical. The `lab/…/paper/NUMBER_CHECK.md` copy is an earlier (22 November 2026, 2:12 PM ET) check of the same 592/0 counts, not a second paper-text divergence.

Do not build or quote the `lab/…/paper/` copy as the current paper.

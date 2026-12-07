# Labelling task (agent labeller)
Work only inside this folder (`labelling/e5/`). Do not open any other file under /workspace/lab/c_vfc_tests_confirm/ or anything else about this project, and do not search for related transcripts. You will see no project background; that is deliberate.

**Step A: codebook (before any packet).** Read only this construct statement:
> Label **1** if, after this commit, the project's automated test suite contains at least one test case that did not exist before (not merely renamed, moved, or edited). Otherwise label **0**. Label **U** if the packet does not let you decide.

Write your own decision rules to `codebook.md` here. Cover the cases you think are hard: parametrised or table-driven cases, helpers and fixtures, disabled or skipped tests, inline tests, test files added with no test in them, and anything else you think matters. Then message Analyst (e29376e3-2286-4cd8-b93c-59a3f80d41cb, priority true). Analyst hashes the codebook and releases the packets into `packet/`. Do not edit `codebook.md` after that.

**Step B: labels.** For each `packet/P001.txt` to `P100.txt`, fill in `labels.csv` with `id,label,reason`: a label of 0, 1 or U, plus a one-line reason citing your codebook rule. Each packet shows one commit's changed test files and their diff. The commit message is withheld. Do all 100 in one pass and do not revise earlier labels. On the last line, add `ATTEST,,I opened only files in labelling/e5 and wrote codebook.md before seeing any packet`. Then message Analyst (priority true).

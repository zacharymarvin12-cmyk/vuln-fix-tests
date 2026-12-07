# Adjudication labelling (agent)
Work only inside this folder (`labelling/e5_adj/`). Do not open any other file under /workspace/lab/c_vfc_tests_confirm/, and do not search for related transcripts.
1. Read `codebook.md`, which another labeller wrote. Apply its rules exactly as written and do not change it.
2. Each of `packet/A01.txt` to `A18.txt` shows one commit's changed test files and their diff. For each one, fill in `labels.csv` with `id,label,reason`: label 1 if the commit adds at least one new test case, 0 if it doesn't, or U if you can't decide. Give a one-line reason that cites the codebook rule.
3. Do all 18 in one pass with no revisions, then add a last line: `ATTEST,,I opened only files in labelling/e5_adj`. Then message Analyst (e29376e3-2286-4cd8-b93c-59a3f80d41cb, priority true).

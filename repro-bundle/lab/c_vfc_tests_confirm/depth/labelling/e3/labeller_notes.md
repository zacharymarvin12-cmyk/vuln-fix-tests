# E3 labeller notes (Scout, private)
Method: read each packet's FILES list and its diff by hand (changed lines; for large new files, test declarations and opening lines). No classifier script was used to assign labels. Opened only E3_LABEL_INSTRUCTIONS.md, packet/P001-P100.txt, labels.csv.
No packet carried a truncation marker.
Judgement calls (flagged UNCERTAIN in notes):
- P007 (1): an existing Go test was renamed and made table-driven, with a genuinely new subtest case ("case-variant property name"). Could be read as "renamed test + new row", which would be 0.
- P048 (1): the tests are declarative kuttl YAML. New test-case directories (clone-source-name-exceeds-63-characters, trigger-resource-name-exceeds-63-characters) each have steps, asserts and a README.
- P056 (1): a new createUrlTest(...) call registers a new Deno.test (httpServerUrlWithInvalidConnectAuthority) through a factory. This is borderline against the "new parameter row" rule.
Rows treated as 0 under the param-row rule: P001, P018, P028, P030, P042, P060, P062 (new rows in existing tables/providers only).

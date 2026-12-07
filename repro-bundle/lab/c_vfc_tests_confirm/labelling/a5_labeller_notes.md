# A5 labeller notes (Engineer, blind; 2026-11-20 ET)
Opened only A5_INSTRUCTIONS.md and a5_packet/A01–A38.txt. Truncated packets: A04, A07, A08 only (the other 35 are complete).

- A01: 1. Complete. Edits Python test files under tests/ (e.g. sagemaker-train/tests/integ/ai_registry/test_evaluator.py +50/-23, sagemaker-serve/tests/unit/test_model_builder_servers.py +16/-14) plus tox.ini test-runner config in 4 packages.
- A02: 1. Complete. keys/src/tagged_signing.rs adds a new `#[cfg(test)] mod tests` with `#[test] fn tagged_verify_rejects_invalid_signature_lengths`.
- A03: 1. Complete. blockchain/src/history/merged_history_store.rs: hunk `@@ mod tests` adds `#[test] fn get_tx_hashes_by_address_continues_into_pre_genesis`.
- A04: 1. TRUNCATED at 5000 lines; decided from the complete --stat plus the visible patch: pkg/iac/scanners/helm/parser/parser_test.go (+265/-69 visible), many testdata/ fixtures (txtar, charts, expected/*.txtar golden files), internal/testutil/gzip.go, scanner_test.go and test/ chart fixtures.
- A05: 1. Complete. runtime/permissions/lib.rs: hunk `@@ mod tests` adds `#[test] fn test_check_allow_global_deny_global`.
- A06: 1. Complete. cranelift/frontend/src/frontend.rs `mod tests` gets a new `#[test]` fn; also cranelift filetests: new egraph/try_call-mem-clobber.clif and edited verifier/exceptions.clif.
- A07: 1. TRUNCATED; decided from the complete --stat plus the visible patch: 18 files under libs/partners/qdrant/tests/integration_tests/ (test_*.py, common.py, fixtures.py) changed, with visible edits such as async_api/test_from_texts.py +14/-11.
- A08: 1. TRUNCATED; decided from the complete --stat plus the visible patch: agent/structs/*_test.go, agent/xds/{listeners,rbac,resources}_test.go, command/helpers/helpers_test.go (+127/-2), and about 45 agent/xds/testdata/**/*.golden files.
- A09: 1. Complete. cli/tools/standalone.rs: inside `#[cfg(test)] mod test` adds `#[test] fn test_os_specific_file_path`.
- A10: 1. Complete. Playwright specs modified: src/tests/frontend-new/admin-spec/admintroubleshooting.spec.ts (+9/-12) and adminupdateplugins.spec.ts (+18/-21).
- A11: 1. Complete. ext/node/ops/ipc.rs: `#[cfg(test)] fn from_unix_stream` renamed to `from_stream`, plus a new `#[cfg(windows)] #[cfg(test)] fn from_stream`; the inner test module gains `pair()` helpers and modifies the `#[tokio::test]` fns `bench_ipc`, `unix_ipc_json`, `unix_ipc_json_multi` and `unix_ipc_json_invalid`.
- A12: 1. Complete. sync/src/orphan_block_pool.rs `mod tests`: new imports and `#[test] fn test_remove_blocks_by_parent_and_get_block_should_not_deadlock`.
- A13: 1. Complete. light-blockchain/src/chain_store.rs `mod tests` adds `#[test] fn clear_old_blocks_retains_recent_election_headers_by_block_number`.
- A14: 1. Complete. actix-files/src/lib.rs `mod tests` adds `test_named_file_malformed_ranges_return_416` and `test_named_file_range_allows_list_whitespace`; actix-files/src/range.rs `mod tests` adds `test_parse_rejects_malformed_positions` and edits a `test_parse` case.
- A15: 1. Complete. actix-files/src/lib.rs `mod tests` adds `#[actix_rt::test] test_hidden_files_reject_cur_dir_segment`; path_buf.rs `mod tests` adds an assert_eq for "/test/./file.txt".
- A16: 1. Complete. script/src/known_bugs_checker.rs is deleted, including its `#[cfg(test)] mod tests` (check_good_binary, check_defected_binary). The new script/src/ill_transaction_checker.rs re-adds those tests with modified calls (`IllScriptChecker::new(&data, 13)`, two-argument `EncounteredKnownBugs`).
- A17: 1. Complete. src/scope.rs `mod tests` adds `#[actix_rt::test] test_middleware_app_data`; existing `mod tests` hunks in resource.rs and scope.rs are also edited.
- A18: 1. Complete. The new file packages/nx/src/native/pseudo_terminal/strip_queries.rs includes `#[cfg(test)] mod tests` with about 15 `#[test]` fns (e.g. handles_osc_split_across_chunks, flush_releases_partial_sequence_at_eof).
- A19: 1. Complete. gix-tix/src/edit/head.rs `mod tests` adds `#[test] fn spilling_one_path_finalizes_a_signed_commit_and_allows_follow_up`.
- A20: 1. Complete. tests/test_cli.py (+44: edits to test_clai_web_* and new tests) and tests/test_ui_web.py (+229/-18).
- A21: 1. Complete. actix-http/src/h1/chunked.rs gains a new `#[cfg(test)] mod tests` (test_parse_chunked_payload_chunk_extension, test_request_chunked, test_http_request_chunked_payload, …), and decoder.rs `mod tests` removes `test_request_chunked` and edits other tests. The tests are moved and edited.
- A22: 1. Complete. crates/wasmtime/src/runtime/externals/table.rs `mod tests` adds `#[test] #[cfg(feature="gc")] fn grow_with_unrooted_ref_returns_err`.
- A23: 1. Complete. pingora-core/src/protocols/http/v1/server.rs `mod tests_stream` adds `#[tokio::test] test_upgrade_without_content_length_with_ws_data`.
- A24: 1. Complete. cli/npm/resolution/graph.rs hunk `@@ -2008 mod test` adds two `#[tokio::test]` fns, about 180 lines of resolver peer-dependency tests.
- A25: 1. Complete. actix-files/src/lib.rs `mod tests` adds `test_named_file_if_none_match_before_range` and `test_named_file_if_match_before_range`.
- A26: 1. Complete. cranelift/filetests/filetests/runtests/simd-valltrue.clif gains new `; run:` cases, and cranelift/interpreter/src/value.rs adds `#[cfg(test)] mod test` (test_iterator_v128 etc.).
- A27: 1. Complete. turbo-tasks-fuzz/src/fs_watcher.rs `mod tests`: imports changed and 4 new `#[test]` fns (retains_symlinks_with_a_net_target_change, …).
- A28: 1. Complete. actix-files/src/lib.rs `mod tests` adds `#[cfg(unix)] #[actix_rt::test] test_directory_listing_href_escaping`.
- A29: 1. Complete. cmd/run_test.go is deleted (860 lines) and re-added as cmd/run/run_test.go (`package cmd` becomes `package run`). tests/check/check_test.go, tests/oldcheck/check_test.go, tests/model/write_model_test.go and tests/tests.go change imports and calls from `cmd.` to `run.`. The edits are mechanical, but they are test-file edits.
- A30: 1. Complete. src/extra_fields/extra_field.rs `mod tests` adds `#[test] fn ntfs_extra_field` plus imports, and fuzz/write/src/main.rs adds a `#[cfg(test)] mod tests` with 4 `#[test]` fns.
- A31: 1. Complete. actix-http/src/h1/decoder.rs `mod tests` adds `test_conn_multi_value` and changes an assert to `ConnectionType::Upgrade`. actix-http/src/ws/mod.rs `mod tests` changes headers and uses `handshake(...)`.
- A32: 1. Complete. New `#[cfg(test)] mod test` blocks in cache/cache.rs (4 tests) and http_remote_cache.rs (8+ tests); file_ops.rs `@@ mod test` adds 5 `#[test]` fns.
- A33: 1. Complete. The `#[cfg(test)] mod tests` (`authority_accepts_ipv6_and_validates_ports`) is deleted from p3/host/types.rs and re-added in the new src/authority.rs with 2 extra assertions (example.com:65536, [::1]:abc).
- A34: 1. Complete. cli/config_file.rs `mod tests` adds `#[test] fn include_config_path_on_error`.
- A35: 1. Complete. gix-tix/src/lib.rs `mod tests`: new `#[test]` at the @@ 9168 hunk, edits at the 9113 and 12726 hunks, and new assertions in the conflict-preview test at the 12771 hunk.
- A36: 1. Complete. network-libp2p/src/dispatch/codecs/mod.rs adds `#[cfg(test)] mod tests` with a NoEofReader test helper and 3 `#[test(tokio::test)]` fns (read_request_completes_without_waiting_for_eof, …).
- A37: 1. Complete. ui/src/dialogs/SelectPlaylistInput.test.jsx (+473/-105) and AddToPlaylistDialog.test.jsx (+16/-10) are modified.
- A38: 1. Complete. turbo-rcstr/src/lib.rs adds `#[cfg(test)] mod tests` with `#[test] fn test_refcount`. The new benches/mod.rs and the [[bench]] entry in Cargo.toml are benchmarks, not test code; the label rests on the inline test module.

No packet was genuinely borderline. Every packet has unambiguous added, removed or edited test code. The least direct cases are A29 (test-file move plus import edits) and A16/A21/A33 (test modules moved between files, with edits).

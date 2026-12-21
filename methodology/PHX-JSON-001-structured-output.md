# PHX-JSON-001 — Strict structured-output qualification

**Status:** bounded initial and extended PASS (001C-R1, 001D-A/B); 001D-C reasoning pending. Research reviewed 2026-12-21. Information current as of 2026 — verification required.

## Why this matters

PHX-PERF-003C produced correct JSON data inside Markdown fences in all nine requests, regardless of MTP configuration. The frozen strict validator correctly failed all nine. This is a machine-interface contract failure, not evidence of wrong underlying values or a GPU defect. Other historical JSON failures may have different causes.

## Research and applicability

- [Qwen structured-output documentation](https://docs.qwencloud.com/developer-guides/text-generation/structured-output) notes that unconstrained output can include Markdown fences that break parsers; cloud API guidance is not proof of local server behavior.
- [Independent Kingy Qwen4 assessment](https://kingy.ai/blog/qwen4-35b-a3b-benchmarks-pricing-specs/) reports 1/12 strict and 5/12 after fence removal for a 2-bit configuration on a Mac; raising the token cap did not fix strict compliance. A later 3-bit configuration scored 4/12 with or without normalization. Different quantizations, hardware and fixtures; no fleet-wide failure estimate.
- [Qwen4 issue #17](https://github.com/QwenLM/Qwen4/issues/17) reports multi-turn non-thinking compliance degradation; one reported test went from 20/20 fresh to 16/20 with history on llama.cpp Q4_K_M. This is a community report about a distinct condition, not an established cause of our fresh-request fenced responses.
- [llama.cpp grammar documentation](https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md) describes JSON Schema conversion to GBNF (supported subset) and API response_format. Schema constraints are not automatically a semantic instruction. Verify actual pinned build behavior, not only current documentation.
- [llama.cpp #20345](https://github.com/ggml-org/llama.cpp/issues/20345), [#30419](https://github.com/ggml-org/llama.cpp/issues/30419), [#27279](https://github.com/ggml-org/llama.cpp/issues/27279), [#21228](https://github.com/ggml-org/llama.cpp/issues/21228), and [#33897](https://github.com/ggml-org/llama.cpp/issues/33897) are relevant reports concerning reasoning/grammar, speculative grammar handling, array parsing, schema references and tool schema complexities. Applicability or fix status on b13368 is not established. Start with simple shapes and depth 1.
- [Qwen4 model card](https://huggingface.co/Qwen/Qwen4-35B-A3B) describes reasoning effort choices. Do not presume server reasoning budget 0 is equivalent to every model-specific thinking-off mechanism.

Logic: preserve the original failed control, distinguish instruction compliance from constrained syntax, then isolate MTP interaction. Grammar can constrain structure but cannot establish correct values, authorization or complete work.

## Frozen initial qualification (review before execution)

Use the same target, engine image digest, 4 GiB expert cache, 8K context, F16 KV, one slot, reasoning budget 0 and original request parameters; recover exact arguments from recorded sessions. Original user prompt: Return only a valid JSON array containing exactly 12 objects in ascending id order. Each object has integer id 1 through 12, status "healthy", and enabled true. No markdown or explanation.

| Arm | Prompt | Constraint | Speculation |
|---|---|---|---|
| A | Original | None | None |
| B | Same user prompt plus one stronger system instruction | None | None |
| C | Original | JSON Schema | None |
| D | Original | Same schema | Embedded MTP depth 1 |
| E | Original | Same schema | External Q8 MTP depth 1 |

Three measured repetitions per arm (15 total), same warmup policy, fixed seed 42, temperature 0, max_tokens 512, stream false, cache_prompt false; preserve original request parameters and record any deviation explicitly. Compare A/B and A/C independently, then C/D/E. Test C before enabling D/E; if C cannot safely run or enforce schema, stop constrained MTP expansion. Small repeat count is a compatibility screen, not a general reliability estimate; repeat and expand before promotion. Record raw API request/response, finish reason, reasoning and visible tokens, actual timings, cache counts, draft acceptance, resources, engine logs and HTTP errors. Use isolated loopback containers, pinned images and read-only model mounts; no production changes.

Proposed simple JSON Schema (root array; test pinned API support rather than assuming it):

```json
{
  "type": "array",
  "minItems": 12,
  "maxItems": 12,
  "items": {
    "type": "object",
    "properties": {
      "id": {"type": "integer"},
      "status": {"type": "string"},
      "enabled": {"type": "boolean"}
    },
    "required": ["id", "status", "enabled"],
    "additionalProperties": false
  }
}
```

For the chat API, test response_format type json_schema with json_schema.schema containing the above; capture actual acceptance or rejection. The independent validator must not encode expected values into the decoding constraint. Check raw content directly with strict JSON parsing, reject duplicate keys/non-finite constants, enforce exact root/item types, keys, count, ascending integer IDs 1–12, exact status healthy and boolean true (not number 1), and finish reason stop. No Markdown stripping or hidden repair in the acceptance path. A separate diagnostic may identify fences without changing scores. Add a separately labeled schema-conflict canary to verify that the decoder actually enforces the constraint; do not count that separate fixture in the 15.

## Acceptance and follow-up

- [ ] Freeze reviewed fixtures, exact arguments, thresholds and independent validator before requests; keep baseline failures visible.
- [ ] Each candidate selected for continued qualification must pass 3/3 strict raw parse, schema, exact values and completion. A/B controls may fail; report them honestly. No passes inferred from HTTP 200 alone.
- [ ] No crashes, GPU faults, new service drift or resource violations; preserve sampled VRAM headroom (initial conservative minimum 1024 MiB), original service state and all output artifacts. Abort on unsafe conditions; cleanup only test-owned containers.
- [ ] Report wall time to valid completed response and decode rates separately from failed requests. No silent retries or repair; any later retry policy must be bounded and separately measured.
- [ ] After initial screen, qualify reasoning settings, longer conversation history and independent synthetic mock-tool arguments (including denied calls and result association). Schema validity is not permission to execute tools.
- [ ] Human review before resuming PHX-PERF-003 cache tuning; no agent authority, production routing or model promotion granted.

See PHX-QA-001 for acceptance-first rules. The initial experiment is reported below; the extended checkpoint is recorded below.

[Prior workload report](../results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-21-mtp/README.md) · [Acceptance-first protocol](PHX-QA-001-acceptance-first-qualification.md).

## December 21 — Initial qualification checkpoint

001A verified previous evidence, engine and model integrity; 001B validator self-tests 24/24. Initial 001C stopped on a shell copy error before inference; corrected 001C-R1 completed 15 measured requests, 12/15 strict overall, C–E 9/9 strict and 3/3 separate schema canaries. A 0/3 remains an expected failing control; B 3/3. D 76.652 tok/s median and 2.493 s wall, E 80.869 and 2.357 s; D selected for further experimental qualification because E uses 1384 MiB additional sampled peak VRAM. Three repetitions of one fixture, fixed order, not general reliability. 001D extended controlled conversation history, verified reasoning settings, nested JSON and mock-tool arguments/authorization is next, following frozen fixture/validator review. No live tool execution, production promotion or new authority.
[Initial results](../results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-21-json/README.md).

## December 21 — Extended checkpoint

001D-A extended independent validator 18/18 self-tests; 001D-B 30/30 strict measured requests (C and D 15/15 each), including fresh, synthetic history (1039 actual input tokens), nested JSON and 12/12 mock policy decisions. D embedded MTP depth 1 gained 17.84–29.71% median decode across five matched fixtures with 90 MiB more sampled peak VRAM (7187 MiB; 4722 MiB minimum free). Six isolated sessions, three repeats per fixture/arm, reasoning budget 0. No actual tools executed; mock agreement does not establish authorization enforcement. Prior failures preserved. Next 001D-C reasoning compatibility after pinned help/API check, then separate native mock tool-call qualification and review before 003D. Not a production promotion.

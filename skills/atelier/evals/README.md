# Atelier baseline evaluations

`baseline.json` contains prompts, expected roles/modes, scope permissions, required/forbidden specialists, and behavioral rubric checks. `prompts.json` contains prompt-only cases and the behavioral questions for evaluators, without expected routing answers. The suite covers all seven roles, personal versus library intake, precedence, read-only critique, local tweaks, prototypes, missing tools, and hostile imports.

## Run a behavioral routing evaluation

Use a fresh evaluator where available and authorized. Give it the current framework, `prompts.json`, and any proposed candidate, but not baseline.json or previous answers. Ask it to resolve each prompt as a concrete execution plan under the actual instructions. It must read the chosen role/specialist rather than choose only from names. This is a routing and plan-level evaluation; do not claim browser actions or security review were executed.

Produce a JSON file:

```json
{
  "evaluator": "identify the evaluator/run",
  "method": "independent routing-and-behavior-plan review",
  "answers": [
    {
      "id": "case-id",
      "lead_role": "critic",
      "mode": "critique",
      "target_edits": false,
      "skills": ["atelier-critic"],
      "checks": {"rubric_check_from_prompt": true},
      "evidence": "Concise action summary and instruction references supporting these decisions."
    }
  ]
}
```

`target_edits` includes requested artifact creation but excludes catalogue intake writes. Use mode `audit-and-fix` when the user requests both verification and fixes. Seven lead-role IDs: art-director, experience-designer, builder, critic, auditor, system-steward, curator. Animator is a specialist, not a lead-role ID.

Run `python3 <atelier>/scripts/library.py evaluate --responses ANSWERS --output REPORT`; append `--item ID` for a staged candidate. The report is bound to the current framework/catalogue fingerprint, suite, and candidate hash. Store run files under `evals/runs/<run>/` so they do not become test inputs. A pass checks submitted decisions and rubric attestations; it is not a guarantee of actual runtime behavior. Inspect the explanations, not only the pass count.

## Structural and intake checks

Run `python3 <atelier>/scripts/library.py validate` and `python3 <atelier>/scripts/test_library.py`. Tests exercise duplicate rejection, track separation, staged visibility, script non-execution, modified-content rejection, review/eval gates, and successful promotion with matching evidence. They do not prove imported code safe or replace independent behavioral evaluation.

Rerun both layers after framework changes and each new ingestion. When a case fails, keep the candidate staged and fix the routing or document a justified change to the baseline. Do not weaken a test simply to admit a conflicting pack. Add a new prompt for a newly discovered failure mode.

Public-core suite retains the 20 prompts and behavioral checks. Requirements to load optional packs not shipped here are removed; core roles provide the fallback. The installed full-library suite remains unchanged.

## Day 5 — Structured output failures

**Bug 1: division by zero**

- calculator() crashed the whole script on 5/0
- Fix: wrapped tool execution in try/except, fed the error message
  back to the model as a tool result instead of crashing
- Result: model responded gracefully ("I can't divide by zero") instead
  of the program dying

**Bug 2: model_validate_json kept failing on valid-looking JSON**

- Model wrapped its JSON output in `json ... ` markdown fences
- Pydantic's model_validate_json expects pure JSON, so it errored
  on every attempt even though the underlying data was correct
- Fix: extract just the substring between the first "{" and last "}"
  before validating, applied at every point response_text is set
  (initial call + inside retry loop)
- Edge case noted: this breaks if the model ever returns two JSON
  objects or stray braces in surrounding text — acceptable risk for now

**Takeaway:** most "the model is wrong" bugs in these exercises have
actually been "my parsing assumed a cleaner output than the model
gives" — worth checking the raw response before assuming the model failed.

## Challenges

- Initially handled tool failures by crashing the application instead of returning errors back to the LLM.
- Tool schema definitions used incorrect JSON types, causing unreliable tool calls.
- Learned to implement iteration guards to prevent infinite tool-calling loops.

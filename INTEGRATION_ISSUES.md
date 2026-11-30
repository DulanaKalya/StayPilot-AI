# Day 6 — Integration Test Issues

Found during Step 6.10 integration testing on 2026-11-30.

| # | Issue | Severity | Area |
|---|-------|----------|------|
| 1 | Multi-agent answers are contradictory and contain a hallucination | High | Backend (orchestration) |
| 2 | Groq rate limits cause slow responses and 429 errors | High | Infrastructure (LLM) |
| 3 | Demo guest's checked-in stay has expired | Medium | Test data |
| 4 | `DataStreamError` logged when ending a call mid-speech | Low | Frontend (voice) |

---

## 1. Multi-agent answers are contradictory and contain a hallucination

**Severity:** High. The guest sees wrong information.

### Reproduce

Send in AI Chat:

> Tell me the price of an Ocean View room, the swimming pool opening hours, and my previous service requests.

### Observed

The supervisor routes correctly to `reservation` → `concierge` → `guest_services`, but **each agent answers the whole question**. `finalize_node` then joins all three answers:

| Agent | Price | Pool hours | Service requests |
|-------|-------|------------|------------------|
| reservation | ✅ USD 150 | "unable to provide" | "unable to provide" |
| concierge | ❌ "couldn't locate" | ✅ 7 AM – 8 PM | ❌ "no records" |
| guest_services | ❌ "don't have pricing" | ❌ **7 AM – 9 PM (invented)** | ✅ correct table |

So the guest gets the right answers, wrong answers and an invented fact in one reply.

### Cause

- `RoutingPlan` (`backend/src/schemas/routing.py`) only lists agents. Agents aren't told which part of the request is theirs.
- Every agent receives the full `state["user_message"]`.
- The reservation and guest-services prompts say "only handle the … part of a request", but the LLM doesn't reliably follow this. `backend/src/prompts/concierge.py` has no such rule at all.
- `finalize_node` (`backend/src/orchestration/finalizer.py`) joins every answer without reconciling them.

### Suggested fix

Pick one:

1. **Scope note (smallest change).** When the plan has more than one agent, add this to each agent's system prompt: *"This request is handled jointly with: {other agents}. Answer only the part within your scope. Do not mention, apologise for, or attempt the other parts."* Add the same "only handle your part" rule to the concierge prompt.
2. **Per-agent sub-tasks (more robust).** Extend `RoutingPlan` so the supervisor gives each agent its own sub-question, and pass that sub-question to the agent instead of the full message.

### Verify

Rerun the query. Each section should come from exactly one agent, with no "I can't help with that" text and no pool hours other than 7 AM – 8 PM.

---

## 2. Groq rate limits cause slow responses and 429 errors

**Severity:** High for demos and performance measurement.

### Observed

- Account limits (from Groq's response headers and error):
  - **8,000 tokens per minute**
  - **200,000 tokens per day** (rolling window)
  - 1,000 requests per day
- Testing hit the daily limit: `Rate limit reached ... tokens per day (TPD): Limit 200000, Used 199501`.
- Sequential chat requests got slower each time: **2 s → 5 s → 14 s → 25 s → 33 s → 43 s**.
- The multi-agent query took **72.7 s** through the API but **10 s** when the graph ran directly.
- Once the limit is reached, booking requests fail with `429 — LLM rate limit exceeded`. The chat then (correctly) blocks itself.

### Cause

One chat turn makes about **4 LLM calls**; a multi-agent turn makes 8–9. Each call carries long system prompts, procedural memory and history. A couple of requests per minute is enough to hit the per-minute limit.

### Suggested fix

- Use a paid Groq tier or a model with higher limits for demos.
- Use a smaller, cheaper model for the supervisor's routing call.
- Shorten the prompts and history sent to each agent.
- Record the Step 6.10 performance numbers only when the quota isn't being throttled. Otherwise they measure Groq, not StayPilot.

---

## 3. Demo guest's checked-in stay has expired

**Severity:** Medium. It blocks the guest-services tests.

### Observed

The only `checked_in` reservation, `SP-DEMO-001`, runs **2026-11-25 → 2026-11-28**. Testing took place on 2026-11-30, so the backend's checked-in validation will (correctly) refuse new service requests such as "Please deliver two additional towels to my room."

### Suggested fix

Update the synthetic test data so the demo guest has a checked-in stay that covers the current date. Don't bypass the backend validation.

---

## 4. `DataStreamError` logged when ending a call mid-speech

**Severity:** Low. Console noise only; users don't see it.

### Reproduce

On `/voice`, start a conversation and click **End call** while the assistant is still speaking.

### Observed

The browser console logs an unhandled exception:

```
DataStreamError: Room disconnected in the middle of receiving data
    at IncomingDataStreamManager.clearControllers (livekit-client.js)
```

The call still ends cleanly, and the worker logs `session closed {"reason": "participant_disconnected"}`.

### Suggested fix

This comes from `livekit-client` 2.25.0 closing the transcription stream that was still open. Ignore it, or add a `window.addEventListener("unhandledrejection", ...)` filter for `DataStreamError` if a clean console matters for the demo.

---

## Not yet tested

**Blocked by the Groq daily limit:**

- Reservation lifecycle (reject → approve → dashboard → cancel)
- Double-click approval, repeating a completed confirmation, and keeping a pending card when navigating away
- Short-term, long-term and episodic memory
- Sharing saved preferences between text chat and voice

**Needs manual testing:**

- Spoken voice approval and rejection, interruption, and response latency (testing used Chrome's fake microphone)
- Chrome DevTools checks by eye
- The performance sheet

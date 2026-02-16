# mog — End‑State Test Plan (V1)

These tests define the **contract** for `mog`.
If these pass, `mog` is correct.

This is an **agent‑first behavioral test plan**, not unit tests.

---

## 0. Global invariants

### T0.1 Agent mode always emits JSON
```bash
mog --agent help
```
- Output is valid JSON
- No human text
- Exit code 0

---

### T0.2 Agent mode never prompts
```bash
mog --agent mail reply msg_xxx
```
- Hard error
- JSON error envelope
- No editor opened

---

### T0.3 Errors are always structured
```bash
mog --agent excel set foo.xlsx Sheet!A1
```
- JSON error
- Has `code`, `message`, `retryable`
- Non‑zero exit

---

### T0.4 `--dry-run` never mutates
```bash
mog --agent --dry-run excel set budget.xlsx Summary!A1
```
- JSON output describing change
- No Graph write
- Safe to retry

---

## 1. Auth

### T1.1 No auth → deterministic error
```bash
mog --agent mail ls
```
- Error code: `AUTH_REQUIRED`
- retryable: true

---

### T1.2 Auth status is inspectable
```bash
mog --agent auth status
```
- JSON output
- Shows profile, account, expiry
- No secrets

---

## 2. Mail

### T2.1 List inbox
```bash
mog --agent mail ls
```
- JSON output
- Array of messages
- Each message has stable `id`
- No HTML

---

### T2.2 Read mail
```bash
mog --agent mail read msg_xxx
```
- Plain‑text body
- Metadata present
- No side effects unless specified

---

### T2.3 Reply draft
```bash
echo '{"body":"OK","draft":true}' | \
  mog --agent mail reply msg_xxx
```
- Draft created
- Returns `draft_id`
- No send

---

### T2.4 Explicit send only
```bash
mog --agent mail draft send draft_xxx
```
- Message sent
- Explicit command required

---

### T2.5 Attachments
```bash
mog --agent mail attach msg_xxx report.xlsx
```
- Attachment added
- Error if file missing

---

## 3. Excel

### T3.1 Get range
```bash
mog --agent excel get budget.xlsx Summary!A1:C3
```
- JSON values
- Correct shape
- Deterministic ordering

---

### T3.2 Set range
```bash
echo '{"values":[[1,2,3]]}' | \
  mog --agent excel set budget.xlsx Summary!A1:C1
```
- Updated range reported
- Types preserved

---

### T3.3 Dry‑run works
```bash
mog --agent --dry-run excel set ...
```
- Reports intended mutation
- No write

---

## 4. Cross‑resource workflows

### T4.1 Mail → Excel → Mail
```bash
mog --agent mail read msg_budget --json \
| arya-think \
| mog --agent excel set budget.xlsx Summary!A1 \
| mog --agent mail reply msg_budget
```
- Each step composable
- No hidden state
- No human intervention

---

### T4.2 Spreadsheet → Deck → Mail
```bash
mog --agent excel get revenue.xlsx Q4 \
| arya-think \
| mog --agent ppt new Q4.pptx \
| mog --agent mail send
```
- Works without mode switching

---

## 5. Safety

### T5.1 No accidental sends
```bash
mog --agent mail reply msg_xxx
```
- Error or draft only
- Never sends without explicit instruction

---

### T5.2 Profile isolation
```bash
mog --agent --profile work mail ls
mog --agent --profile personal mail ls
```
- Distinct mailboxes
- No leakage

---

## 6. Non‑goals

### T6.1 Unsupported feature fails cleanly
```bash
mog --agent calendar ls
```
- Clear error
- Not silently ignored

---

**V1 rule:** If a feature does not satisfy a test here, it does not ship.

# mog — Agent‑Native Microsoft 365 CLI

> A safe, JSON‑first command‑line interface for Microsoft 365.
> Read and send email. Read and write Excel. Designed for automation and AI agents.

---

## Why `mog` exists

If you’ve ever thought:

- *“Why is Microsoft 365 automation either PowerShell hell or UI scripting?”*
- *“Why is there a great CLI for Google Workspace, but not for Office 365?”*
- *“Why do AI agents struggle with Outlook and Excel?”*

`mog` is the answer.

`mog` is an **agent‑native CLI** built on Microsoft Graph, with:

- Explicit verbs
- JSON in / JSON out
- No hidden side effects
- Dry‑run support
- Short, stable IDs
- Safe defaults

It is designed to be:
- ✅ scriptable
- ✅ automatable
- ✅ auditable
- ✅ AI‑friendly

---

## 🚀 Quick Start (10 minutes)

This guide gets you from **nothing installed** to **sending your first email** with `mog`.

### 1. Clone and install

```bash
git clone https://github.com/yourname/mog.git
cd mog
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

Verify:
```bash
mog --help
```

---

### 2. Create a Microsoft App Registration (one‑time)

`mog` uses Microsoft Graph. You must create **your own app registration**.

1. Azure Portal → **Microsoft Entra ID → App registrations**
2. **New registration**
3. Name: `mog-cli`
4. Supported account types:
   - ✅ Accounts in any org directory **and** personal Microsoft accounts
5. **Register**

Copy the **Application (client) ID**.

---

### 3. Configure permissions

**API permissions → Add permission → Microsoft Graph → Delegated**

Add:
- ✅ `User.Read`
- ✅ `Mail.ReadWrite`
- ✅ `Mail.Send`
- ✅ `Files.ReadWrite`

Click **Grant admin consent** if available.

---

### 4. Enable public client flow

**Authentication → Advanced settings**

- ✅ Enable **Allow public client flows**

> ℹ️ There is no separate “device code” toggle — this is sufficient.

---

### 5. Set your client ID

Instead of hardcoding, `mog` reads your application ID from an environment variable.

```bash
export MOG_CLIENT_ID="your-cli-app-registration-id-here"
```

> [!TIP]
> Add this to your `.bashrc`, `.zshrc`, or `.env` file to keep it persistent.

---

### 6. Login

```bash
mog auth login
```

Follow the device login instructions.

Check:
```bash
mog auth status
```

---

### 7. List your inbox

```bash
mog --agent mail ls
```

You’ll see short IDs like:
```json
"id": "msg_82cc40"
```

---

### 8. Read an email

```bash
mog --agent mail read msg_82cc40
```

---

### 9. Send your first email

```bash
echo '{
  "to": ["someone@example.com"],
  "subject": "Hello from mog",
  "body": "This email was sent using mog."
}' | mog --agent mail send
```

---

### 10. Read / write Excel

Read:
```bash
mog --agent excel get Budget.xlsx Sheet1!A1:C3
```

Write:
```bash
echo '{"values":[[123,456]]}' | \
  mog --agent excel set Budget.xlsx Sheet1!D1:E1
```

Dry‑run:
```bash
mog --agent --dry-run excel set Budget.xlsx Sheet1!D1:E1
```

---

## 🤖 Using `mog` with AI Agents

`mog` was designed **from the start** to be used by AI agents and automation systems.

### Why it works well for agents

| Problem | How `mog` solves it |
|------|---------------------|
| Human‑only output | `--agent` guarantees JSON |
| Hidden prompts | No interactive prompts |
| Accidental side effects | Explicit verbs + dry‑run |
| Unreadable IDs | Short, stable IDs |
| Hard‑to‑parse errors | Structured JSON errors |
| Implicit writes | Writes require stdin |

---

### Agent invocation pattern

Agents should **always** use:

```bash
mog --agent <command>
```

Never rely on human‑readable output.

---

### Example: agent reading inbox

```bash
mog --agent mail ls
```

Agents can iterate, filter, summarize, and decide next actions.

---

### Example: Excel → Mail workflow

```bash
mog --agent excel get Budget.xlsx Summary!A1:C3
```

Update:
```bash
echo '{"values":[[150000]]}' | \
  mog --agent excel set Budget.xlsx Summary!D2
```

Notify:
```bash
echo '{
  "to": ["team@example.com"],
  "subject": "Budget updated",
  "body": "I updated the sheet based on latest numbers."
}' | mog --agent mail send
```

---

### Dry‑run first (recommended)

```bash
mog --agent --dry-run excel set Budget.xlsx Sheet1!D2
```

Agents can show this plan to a human before executing.

---

## Safety model

`mog` is intentionally conservative:

- No implicit sends
- No writes without explicit JSON
- All writes support `--dry-run`
- All errors are structured JSON in agent mode

This makes it suitable for automation, CI, and AI agents.

---

## Status

✅ Actively usable  
✅ Production‑grade auth  
✅ Real Microsoft Graph integration  
⚠️ Attachments and search coming next

---

## License

MIT (recommended)

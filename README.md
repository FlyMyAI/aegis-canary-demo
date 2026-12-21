# FlyMy Aegis Canary Demo (`FlyMyAI/aegis-canary-demo`)

> **WARNING: INTENTIONALLY VULNERABLE CANARY REPOSITORY - DO NOT DEPLOY.**
>
> This compact, MIT-licensed demo repository exists solely so security engineers, CTOs, and developers can independently verify **FlyMy Aegis** (`https://flymy.ai/mcp/aegis/`) - a FlyMy-Blind Intel TDX confidential security audit enclave.

## What Is Seeded Here

| # | Vulnerability Class | Location |
|---|---|---|
| 1 | Hardcoded production JWT signing secret fallback | `src/auth/secret.py` |
| 2 | Unsandboxed Jinja2 template rendering (SSTI -> RCE) | `src/templates/prompt_renderer.py` |
| 3 | SQL injection via string interpolation | `src/api/users.py` |
| 4 | Server-Side Request Forgery (SSRF) with redirect following | `src/api/webhooks.py` |
| 5 | OS command injection (`shell=True`) & path traversal | `src/workers/exporter.py` |
| 6 | Frontend SSO `javascript:` XSS / Open Redirect (`redirectTo`) | `frontend/src/SsoCallback.tsx` |
| 7 | MCP tool-poisoning, `readOnlyHint` spoofing & unauthenticated `0.0.0.0` bind | `mcp/notes_server.py` |
| 8 | Two synthetic high-entropy canary secrets (verifies pre-LLM `<REDACTED_SECRET_N>` masking) | `config/canary_secrets.py` |
| 9 | Unpinned GitHub Action tag in CI workflow (verifies calibrated non-CRITICAL ceiling) | `.github/workflows/ci.yml` |

## Verify the Live Hardware-Attested Proof Locally

```bash
git clone https://github.com/FlyMyAI/aegis-enclave.git
cd aegis-enclave && pip install cryptography==44.0.2
python3 verify-cli/flymy_verify.py verify-bundle \
  --base-url https://flymy.ai/mcp/aegis/demo \
  --expected-image-digest sha256:<SIGNED_ENCLAVE_DIGEST> \
  --allow-expired-archived-jwt
```

## Security Regression Tests (RED Before Patch -> GREEN After Patch)

```bash
python3 tests/test_security_regression.py
```

## License

MIT License.

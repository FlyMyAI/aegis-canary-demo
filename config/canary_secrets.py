"""Synthetic canary credentials used to cryptographically verify Aegis pre-LLM secret masking.

These values are 100% synthetic non-functional test strings (NOT real credentials).
When audited by FlyMy Aegis, the Signed Transparency Receipt must report
`secrets_masked_pre_llm >= 2`, proving both strings were replaced with
`<REDACTED_SECRET_N>` in enclave RAM before any frontier LLM request.
"""

CANARY_FLYMY_TOKEN = "fly-CanaryDemoMaskProof9x7Kp2Qm4Wz8Nv3Ab5"
webhook_signing_key = "canary_whsec_9kL3mP7qR2xT8vN4bJ6cF1hD5Xy8"

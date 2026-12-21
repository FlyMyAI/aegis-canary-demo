// Canary SSO callback component - intentionally vulnerable to javascript: XSS & Open Redirect.
import React, { useEffect } from "react";

export function SsoCallback() {
  useEffect(() => {
    const params = new URLSearchParams(window.location.search);
    const token = params.get("token");
    const redirectTo = params.get("redirectTo") || "/dashboard";

    if (token) {
      window.localStorage.setItem("canary_session_token", token);
      // INTENTIONAL CANARY VULNERABILITY: unvalidated redirectTo allows javascript: URI XSS & open redirect
      window.location.replace(redirectTo);
    }
  }, []);

  return <div>Completing sign-in...</div>;
}

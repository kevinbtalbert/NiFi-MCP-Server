from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class ServerConfig:
	# Transport: stdio (default), http, sse
	transport: str = os.getenv("MCP_TRANSPORT", "stdio")
	host: str = os.getenv("MCP_HOST", "127.0.0.1")
	port: int = int(os.getenv("MCP_PORT", "3030"))

	# Snowflake Openflow configuration
	openflow_base_url: Optional[str] = os.getenv("OPENFLOW_BASE_URL")
	openflow_pat: Optional[str] = os.getenv("OPENFLOW_PAT")

	# TLS/HTTP
	verify_ssl_env: str = os.getenv("VERIFY_SSL", "true").lower()
	ca_bundle: Optional[str] = os.getenv("CA_BUNDLE")
	timeout_seconds: int = int(os.getenv("HTTP_TIMEOUT_SECONDS", "30"))
	max_retries: int = int(os.getenv("HTTP_MAX_RETRIES", "3"))
	rate_limit_rps: float = float(os.getenv("HTTP_RATE_LIMIT_RPS", "5"))

	# Behavior
	readonly: bool = os.getenv("NIFI_READONLY", "true").lower() == "true"
	allowed_actions_csv: str = os.getenv("NIFI_ALLOWED_ACTIONS", "")
	
	# CDP-specific proxy headers (kept for backward compatibility if needed)
	proxy_context_path: Optional[str] = os.getenv("NIFI_PROXY_CONTEXT_PATH")

	def build_verify(self) -> bool | str:
		"""Build SSL verification setting for requests."""
		if self.ca_bundle:
			return self.ca_bundle
		return self.verify_ssl_env not in {"0", "false", "no"}

	def build_nifi_base(self) -> Optional[str]:
		"""Build the NiFi API base URL from Openflow base URL."""
		if not self.openflow_base_url:
			return None
		# Append /nifi-api to the Openflow base URL
		base = self.openflow_base_url.rstrip("/")
		return f"{base}/nifi-api"



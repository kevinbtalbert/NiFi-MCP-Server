from __future__ import annotations

from typing import Optional

import requests


class OpenflowAuthFactory:
	"""Authentication factory for Snowflake Openflow using Programmatic Access Tokens (PAT)."""
	
	def __init__(
		self,
		pat_token: Optional[str],
		verify: bool | str,
	):
		"""
		Initialize Openflow authentication.
		
		Args:
			pat_token: Snowflake Programmatic Access Token (PAT)
			verify: SSL verification setting (True, False, or path to CA bundle)
		"""
		self.pat_token = pat_token
		self.verify = verify

	def build_session(self) -> requests.Session:
		"""
		Build a requests session with Bearer token authentication.
		
		Returns:
			Configured requests.Session with Authorization header set
		"""
		session = requests.Session()
		session.verify = self.verify

		# Set Bearer token for Snowflake Openflow authentication
		if self.pat_token:
			session.headers["Authorization"] = f"Bearer {self.pat_token}"

		return session



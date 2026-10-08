from __future__ import annotations
import json
from dataclasses import dataclass
from typing import Any, Mapping, Protocol
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

class HttpTransportError(RuntimeError):
    pass

class HttpTransport(Protocol):
    def request(
        self,
        *,
        method: str,
        url: str,
        headers: Mapping[str, str],
        query: Mapping[str, Any] | None = None,
        json_body: Mapping[str, Any] | None = None,
        timeout: float = 30.0,
    ) -> Mapping[str, Any]: ...

@dataclass
class StdlibHttpTransport:
    def request(self, *, method, url, headers, query=None, json_body=None, timeout=30.0):
        if query:
            clean = {k: v for k, v in query.items() if v is not None}
            url = url + ("&" if "?" in url else "?") + urlencode(clean, doseq=True)
        body = None
        final_headers = dict(headers)
        if json_body is not None:
            body = json.dumps(json_body).encode("utf-8")
            final_headers.setdefault("Content-Type", "application/json")
        req = Request(url, data=body, headers=final_headers, method=method.upper())
        try:
            with urlopen(req, timeout=timeout) as response:
                payload = response.read().decode("utf-8")
        except HTTPError as exc:
            raise HttpTransportError(f"HTTP {exc.code} from provider") from exc
        except URLError as exc:
            raise HttpTransportError("provider transport error") from exc
        try:
            decoded = json.loads(payload)
        except json.JSONDecodeError as exc:
            raise HttpTransportError("provider returned non-JSON response") from exc
        if not isinstance(decoded, dict):
            raise HttpTransportError("provider returned unexpected response shape")
        return decoded

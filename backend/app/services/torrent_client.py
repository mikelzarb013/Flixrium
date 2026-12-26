"""Standalone torrent client abstraction for FLIXRIUM.

Supports qBittorrent and Transmission via their Web APIs.
Completely independent — does not connect to any external media server.
"""

from __future__ import annotations

import abc
import asyncio
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Optional

import aiohttp


@dataclass
class TorrentInfo:
    """Normalized torrent information from any client."""

    hash: str
    name: str
    status: str  # downloading, seeding, completed, paused, error
    progress: float  # 0.0 to 1.0
    total_size: int  # bytes
    downloaded: int  # bytes
    upload_speed: int  # bytes/sec
    download_speed: int  # bytes/sec
    seeds: int
    peers: int
    save_path: str
    added_on: Optional[datetime] = None
    completed_on: Optional[datetime] = None
    eta: Optional[int] = None  # seconds
    label: Optional[str] = None
    magnet_uri: Optional[str] = None
    torrent_url: Optional[str] = None


@dataclass
class TorrentClientConfig:
    """Configuration for a torrent client connection."""

    client_type: str  # "qbittorrent" or "transmission"
    host: str
    port: int
    username: Optional[str] = None
    password: Optional[str] = None
    base_path: str = ""
    timeout: int = 30


class TorrentClientBase(abc.ABC):
    """Abstract base class for torrent clients."""

    def __init__(self, config: TorrentClientConfig):
        self.config = config
        self._session: Optional[aiohttp.ClientSession] = None

    async def _get_session(self) -> aiohttp.ClientSession:
        if self._session is None or self._session.closed:
            timeout = aiohttp.ClientTimeout(total=self.config.timeout)
            self._session = aiohttp.ClientSession(timeout=timeout)
        return self._session

    async def close(self) -> None:
        if self._session and not self._session.closed:
            await self._session.close()

    @abc.abstractmethod
    async def authenticate(self) -> bool:
        """Authenticate with the torrent client."""

    @abc.abstractmethod
    async def get_torrents(self) -> list[TorrentInfo]:
        """Get all torrents from the client."""

    @abc.abstractmethod
    async def add_torrent(
        self,
        magnet_uri: Optional[str] = None,
        torrent_url: Optional[str] = None,
        save_path: Optional[str] = None,
        label: Optional[str] = None,
    ) -> TorrentInfo:
        """Add a new torrent to the client."""

    @abc.abstractmethod
    async def remove_torrent(self, torrent_hash: str, delete_files: bool = False) -> bool:
        """Remove a torrent from the client."""

    @abc.abstractmethod
    async def pause_torrent(self, torrent_hash: str) -> bool:
        """Pause a torrent."""

    @abc.abstractmethod
    async def resume_torrent(self, torrent_hash: str) -> bool:
        """Resume a torrent."""

    @abc.abstractmethod
    async def test_connection(self) -> dict[str, Any]:
        """Test connection to the torrent client."""


class QBittorrentClient(TorrentClientBase):
    """qBittorrent Web API client."""

    async def authenticate(self) -> bool:
        """Log in to qBittorrent and store the session cookie."""
        session = await self._get_session()
        url = f"{self.config.base_path.rstrip('/')}/api/v2/auth/login"
        data = {"username": self.config.username or "", "password": self.config.password or ""}
        try:
            async with session.post(url, data=data) as resp:
                if resp.status == 200:
                    text = await resp.text()
                    return "Ok." in text or "FtCb" in str(resp.cookies)
                return False
        except Exception:
            return False

    async def get_torrents(self) -> list[TorrentInfo]:
        """Fetch all torrents from qBittorrent."""
        session = await self._get_session()
        url = f"{self.config.base_path.rstrip('/')}/api/v2/torrents/info"
        try:
            async with session.get(url) as resp:
                if resp.status != 200:
                    return []
                data = await resp.json()
        except Exception:
            return []

        torrents = []
        for item in data:
            torrents.append(
                TorrentInfo(
                    hash=item.get("hash", ""),
                    name=item.get("name", ""),
                    status=self._map_qb_status(item.get("state", "")),
                    progress=item.get("progress", 0.0),
                    total_size=item.get("size", 0),
                    downloaded=item.get("size", 0) * item.get("progress", 0.0),
                    upload_speed=item.get("upspeed", 0),
                    download_speed=item.get("dlspeed", 0),
                    seeds=item.get("num_seeds", 0),
                    peers=item.get("num_leechs", 0),
                    save_path=item.get("save_path", ""),
                    added_on=datetime.fromtimestamp(item.get("added_on", 0))
                    if item.get("added_on")
                    else None,
                    completed_on=datetime.fromtimestamp(item.get("completion_on", 0))
                    if item.get("completion_on")
                    else None,
                    eta=item.get("eta"),
                    label=item.get("category") or None,
                    magnet_uri=item.get("magnet_uri"),
                )
            )
        return torrents

    async def add_torrent(
        self,
        magnet_uri: Optional[str] = None,
        torrent_url: Optional[str] = None,
        save_path: Optional[str] = None,
        label: Optional[str] = None,
    ) -> TorrentInfo:
        """Add a magnet link or torrent file URL to qBittorrent."""
        session = await self._get_session()
        url = f"{self.config.base_path.rstrip('/')}/api/v2/torrents/add"
        data: dict[str, Any] = {}
        if magnet_uri:
            data["urls"] = magnet_uri
        if torrent_url:
            data["urls"] = torrent_url
        if save_path:
            data["savepath"] = save_path
        if label:
            data["category"] = label

        async with session.post(url, data=data) as resp:
            if resp.status not in (200, 201, 202):
                text = await resp.text()
                raise Exception(f"qBittorrent add failed: {resp.status} {text}")

        # Wait briefly then fetch the added torrent
        await asyncio.sleep(2)
        torrents = await self.get_torrents()
        if torrents:
            # Return the most recently added
            return torrents[0]
        raise Exception("Torrent added but not found in client list")

    async def remove_torrent(self, torrent_hash: str, delete_files: bool = False) -> bool:
        session = await self._get_session()
        url = f"{self.config.base_path.rstrip('/')}/api/v2/torrents/delete"
        data = {"hashes": torrent_hash, "deleteFiles": "true" if delete_files else "false"}
        try:
            async with session.post(url, data=data) as resp:
                return resp.status in (200, 202, 204)
        except Exception:
            return False

    async def pause_torrent(self, torrent_hash: str) -> bool:
        session = await self._get_session()
        url = f"{self.config.base_path.rstrip('/')}/api/v2/torrents/pause"
        data = {"hashes": torrent_hash}
        try:
            async with session.post(url, data=data) as resp:
                return resp.status in (200, 202, 204)
        except Exception:
            return False

    async def resume_torrent(self, torrent_hash: str) -> bool:
        session = await self._get_session()
        url = f"{self.config.base_path.rstrip('/')}/api/v2/torrents/resume"
        data = {"hashes": torrent_hash}
        try:
            async with session.post(url, data=data) as resp:
                return resp.status in (200, 202, 204)
        except Exception:
            return False

    async def test_connection(self) -> dict[str, Any]:
        """Test qBittorrent connection."""
        try:
            authed = await self.authenticate()
            if authed:
                torrents = await self.get_torrents()
                return {
                    "connected": True,
                    "client": "qBittorrent",
                    "torrent_count": len(torrents),
                }
            return {"connected": False, "client": "qBittorrent", "error": "Authentication failed"}
        except Exception as e:
            return {"connected": False, "client": "qBittorrent", "error": str(e)}

    @staticmethod
    def _map_qb_status(state: str) -> str:
        mapping = {
            "downloading": "downloading",
            "metaDL": "downloading",
            "stalledDL": "downloading",
            "checkingDL": "downloading",
            "pausedDL": "paused",
            "stalledUP": "seeding",
            "uploading": "seeding",
            "checkingUP": "seeding",
            "pausedUP": "paused",
            "error": "error",
            "missingFiles": "error",
            "unknown": "error",
        }
        return mapping.get(state, "error")


class TransmissionClient(TorrentClientBase):
    """Transmission Web API client."""

    async def authenticate(self) -> bool:
        """Transmission uses session-based auth via X-Transmission-Session-Id."""
        session = await self._get_session()
        url = f"{self.config.base_path.rstrip('/')}/transmission/rpc"
        auth = None
        if self.config.username and self.config.password:
            import aiohttp.basic_auth

            auth = aiohttp.basic_auth.BasicAuth(self.config.username, self.config.password)
        try:
            async with session.post(url, json={"method": "session-get"}, auth=auth) as resp:
                return resp.status in (200, 409)  # 409 means we got a session ID
        except Exception:
            return False

    async def get_torrents(self) -> list[TorrentInfo]:
        session = await self._get_session()
        url = f"{self.config.base_path.rstrip('/')}/transmission/rpc"
        auth = None
        if self.config.username and self.config.password:
            import aiohttp.basic_auth

            auth = aiohttp.basic_auth.BasicAuth(self.config.username, self.config.password)

        payload = {
            "method": "torrent-get",
            "arguments": {
                "fields": [
                    "id",
                    "name",
                    "hashString",
                    "percentDone",
                    "totalSize",
                    "leftUntilDone",
                    "rateUpload",
                    "rateDownload",
                    "seeders",
                    "peers",
                    "downloadDir",
                    "addedDate",
                    "doneDate",
                    "eta",
                    "label",
                    "status",
                ]
            },
        }
        try:
            async with session.post(url, json=payload, auth=auth) as resp:
                if resp.status == 409:
                    # Session ID expired, retry
                    session_id = resp.headers.get("X-Transmission-Session-Id", "")
                    session.headers["X-Transmission-Session-Id"] = session_id
                    async with session.post(url, json=payload, auth=auth) as resp2:
                        data = await resp2.json()
                else:
                    data = await resp.json()
        except Exception:
            return []

        torrents = []
        for item in data.get("arguments", {}).get("torrents", []):
            status_map = {
                0: "paused",
                1: "checking",
                2: "checking",
                3: "downloading",
                4: "downloading",
                5: "seeding",
                6: "stopped",
            }
            torrents.append(
                TorrentInfo(
                    hash=item.get("hashString", ""),
                    name=item.get("name", ""),
                    status=status_map.get(item.get("status", 0), "error"),
                    progress=item.get("percentDone", 0.0),
                    total_size=item.get("totalSize", 0),
                    downloaded=item.get("totalSize", 0) - item.get("leftUntilDone", 0),
                    upload_speed=item.get("rateUpload", 0),
                    download_speed=item.get("rateDownload", 0),
                    seeds=item.get("seeders", 0),
                    peers=item.get("peers", 0),
                    save_path=item.get("downloadDir", ""),
                    added_on=datetime.fromtimestamp(item.get("addedDate", 0))
                    if item.get("addedDate")
                    else None,
                    completed_on=datetime.fromtimestamp(item.get("doneDate", 0))
                    if item.get("doneDate")
                    else None,
                    eta=item.get("eta"),
                )
            )
        return torrents

    async def add_torrent(
        self,
        magnet_uri: Optional[str] = None,
        torrent_url: Optional[str] = None,
        save_path: Optional[str] = None,
        label: Optional[str] = None,
    ) -> TorrentInfo:
        session = await self._get_session()
        url = f"{self.config.base_path.rstrip('/')}/transmission/rpc"
        auth = None
        if self.config.username and self.config.password:
            import aiohttp.basic_auth

            auth = aiohttp.basic_auth.BasicAuth(self.config.username, self.config.password)

        payload: dict[str, Any] = {"method": "torrent-add", "arguments": {}}
        if magnet_uri:
            payload["arguments"]["filename"] = magnet_uri
        if torrent_url:
            payload["arguments"]["filename"] = torrent_url
        if save_path:
            payload["arguments"]["download-dir"] = save_path
        if label:
            payload["arguments"]["label"] = label

        try:
            async with session.post(url, json=payload, auth=auth) as resp:
                if resp.status == 409:
                    session_id = resp.headers.get("X-Transmission-Session-Id", "")
                    session.headers["X-Transmission-Session-Id"] = session_id
                    async with session.post(url, json=payload, auth=auth) as resp2:
                        data = await resp2.json()
                else:
                    data = await resp.json()
        except Exception as e:
            raise Exception(f"Transmission add failed: {e}")

        result = data.get("arguments", {})
        if result.get("torrent-added"):
            torrent = result["torrent-added"]
            return TorrentInfo(
                hash=torrent.get("hashString", ""),
                name=torrent.get("name", ""),
                status="downloading",
                progress=0.0,
                total_size=0,
                downloaded=0,
                upload_speed=0,
                download_speed=0,
                seeds=0,
                peers=0,
                save_path=save_path or "",
            )
        raise Exception(f"Transmission add failed: {data}")

    async def remove_torrent(self, torrent_hash: str, delete_files: bool = False) -> bool:
        session = await self._get_session()
        url = f"{self.config.base_path.rstrip('/')}/transmission/rpc"
        auth = None
        if self.config.username and self.config.password:
            import aiohttp.basic_auth

            auth = aiohttp.basic_auth.BasicAuth(self.config.username, self.config.password)

        payload = {
            "method": "torrent-remove",
            "arguments": {"ids": [torrent_hash], "delete-local-data": delete_files},
        }
        try:
            async with session.post(url, json=payload, auth=auth) as resp:
                return resp.status in (200, 202, 204)
        except Exception:
            return False

    async def pause_torrent(self, torrent_hash: str) -> bool:
        session = await self._get_session()
        url = f"{self.config.base_path.rstrip('/')}/transmission/rpc"
        auth = None
        if self.config.username and self.config.password:
            import aiohttp.basic_auth

            auth = aiohttp.basic_auth.BasicAuth(self.config.username, self.config.password)

        payload = {"method": "torrent-stop", "arguments": {"ids": [torrent_hash]}}
        try:
            async with session.post(url, json=payload, auth=auth) as resp:
                return resp.status in (200, 202, 204)
        except Exception:
            return False

    async def resume_torrent(self, torrent_hash: str) -> bool:
        session = await self._get_session()
        url = f"{self.config.base_path.rstrip('/')}/transmission/rpc"
        auth = None
        if self.config.username and self.config.password:
            import aiohttp.basic_auth

            auth = aiohttp.basic_auth.BasicAuth(self.config.username, self.config.password)

        payload = {"method": "torrent-start", "arguments": {"ids": [torrent_hash]}}
        try:
            async with session.post(url, json=payload, auth=auth) as resp:
                return resp.status in (200, 202, 204)
        except Exception:
            return False

    async def test_connection(self) -> dict[str, Any]:
        try:
            authed = await self.authenticate()
            if authed:
                torrents = await self.get_torrents()
                return {
                    "connected": True,
                    "client": "Transmission",
                    "torrent_count": len(torrents),
                }
            return {"connected": False, "client": "Transmission", "error": "Authentication failed"}
        except Exception as e:
            return {"connected": False, "client": "Transmission", "error": str(e)}


def create_torrent_client(config: TorrentClientConfig) -> TorrentClientBase:
    """Factory function to create a torrent client instance."""
    if config.client_type == "qbittorrent":
        return QBittorrentClient(config)
    if config.client_type == "transmission":
        return TransmissionClient(config)
    raise ValueError(f"Unknown torrent client type: {config.client_type}")
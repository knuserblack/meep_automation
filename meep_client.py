"""
Cliente base para a API do portal Meep.
Suporta duas APIs: portal (cardápio, usuários) e dispositivos (terminais).
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()


class MeepPortalClient:
    """Cliente para a API principal do portal (cardápio, usuários)."""

    def __init__(self):
        self.base_url = os.getenv("MEEP_PORTAL_URL", "https://app-prd-portal-v4-api.azurewebsites.net/api")
        self.local_id = os.getenv("MEEP_PORTAL_LOCAL_ID")
        self.token = os.getenv("MEEP_TOKEN")

        if not self.local_id or not self.token:
            raise ValueError("MEEP_PORTAL_LOCAL_ID e MEEP_TOKEN devem estar no .env")

        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        })

    def get(self, path: str, params: dict = None):
        url = f"{self.base_url}/{path.lstrip('/')}"
        r = self.session.get(url, params=params)
        r.raise_for_status()
        return r.json()

    def post(self, path: str, data: dict):
        url = f"{self.base_url}/{path.lstrip('/')}"
        r = self.session.post(url, json=data)
        r.raise_for_status()
        return r.json()

    def put(self, path: str, data: dict):
        url = f"{self.base_url}/{path.lstrip('/')}"
        r = self.session.put(url, json=data)
        r.raise_for_status()
        return r.json()

    def delete(self, path: str):
        url = f"{self.base_url}/{path.lstrip('/')}"
        r = self.session.delete(url)
        r.raise_for_status()
        return r.json()


class MeepDeviceClient:
    """Cliente para a API de dispositivos/terminais."""

    def __init__(self):
        self.base_url = os.getenv("MEEP_DEVICE_URL", "https://device-configuration-api.meep.cloud/api")
        self.local_id = os.getenv("MEEP_DEVICE_LOCAL_ID")
        self.token = os.getenv("MEEP_TOKEN")

        if not self.local_id or not self.token:
            raise ValueError("MEEP_DEVICE_LOCAL_ID e MEEP_TOKEN devem estar no .env")

        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        })

    def _url(self, path: str) -> str:
        return f"{self.base_url}/locals/{self.local_id}/{path.lstrip('/')}"

    def get(self, path: str, params: dict = None):
        r = self.session.get(self._url(path), params=params)
        r.raise_for_status()
        return r.json()

    def post(self, path: str, data: dict):
        r = self.session.post(self._url(path), json=data)
        r.raise_for_status()
        return r.json()

    def put(self, path: str, data: dict):
        r = self.session.put(self._url(path), json=data)
        r.raise_for_status()
        return r.json()

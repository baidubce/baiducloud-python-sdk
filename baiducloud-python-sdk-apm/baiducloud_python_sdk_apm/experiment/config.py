"""Offline experiment configuration and regional endpoints."""
import re
from dataclasses import dataclass, field
from typing import Optional

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials


DEFAULT_EXPERIMENT_NAME = "experimentA"


def regional_endpoint(service: str, region: str) -> str:
    """Build the HTTPS endpoint for a service in the specified region."""
    # The region must occupy one DNS label, even when supplied by a script.
    if not isinstance(region, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", region):
        raise ValueError("region must be a region code such as bj")
    return f"https://{service}.{region}.baidubce.com"


@dataclass
class ExperimentConfig:
    """Strategy, region, credentials, and result storage settings for a local experiment."""

    experiment_strategy_id: str
    region: str
    credentials: BceCredentials = field(repr=False)
    bls_project: str = "bcm_agent_loop"
    bls_endpoint: str = ""
    # Run name sent to manager and recorded with each BLS result.
    experiment_name: Optional[str] = None
    result_dir: str = "./results"

    def __post_init__(self):
        self.experiment_name = (self.experiment_name or "").strip() or DEFAULT_EXPERIMENT_NAME
        for name in ("experiment_strategy_id", "region", "bls_project"):
            if not getattr(self, name):
                raise ValueError(f"{name} is required")
        if not isinstance(self.credentials, BceCredentials):
            raise ValueError("credentials must be a BceCredentials instance")
        if not self.bls_endpoint:
            self.bls_endpoint = regional_endpoint("bls-log", self.region)

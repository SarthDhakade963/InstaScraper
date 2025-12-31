from dataclasses import dataclass


@dataclass
class ScrapeState:
    scraped: int = 0
    total: int = 0
    eta_seconds: int = 0
    status: str = "IDLE"   # IDLE | RUNNING | PAUSED | DONE

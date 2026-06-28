from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class AppState:
    current_page: str = "Dashboard"
    database_connected: bool = False
    plugins_loaded: int = 0
    blockchain_initialized: bool = False
    registered_assets: int = 0
    vaulted_documents: int = 0
    status_message: str = "Ready"
    started_at: datetime = field(default_factory=datetime.now)

    def database_status(self) -> str:
        return "Connected" if self.database_connected else "Not connected"

    def blockchain_status(self) -> str:
        return "Initialized" if self.blockchain_initialized else "Not initialized"

    def uptime_label(self) -> str:
        elapsed = datetime.now() - self.started_at
        seconds = int(elapsed.total_seconds())

        if seconds < 60:
            return f"{seconds}s"

        minutes = seconds // 60
        if minutes < 60:
            return f"{minutes}m"

        hours = minutes // 60
        return f"{hours}h {minutes % 60}m"

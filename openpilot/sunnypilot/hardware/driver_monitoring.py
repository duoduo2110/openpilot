"""Driver monitoring is hard-disabled for C3XL (no cabin camera; MR.ONE parity)."""
from openpilot.common.params import Params


def driver_monitoring_default() -> bool:
  return False


def driver_monitoring_configured(params: Params) -> bool:
  return False


def driver_monitoring_enabled(params: Params | None = None) -> bool:
  return False


def latch_driver_monitoring(params: Params) -> bool:
  # Clear any stale DM state so old lockouts cannot block engagement.
  params.put_bool("ActiveDriverMonitoringEnabled", False, block=True)
  params.remove("DriverTooDistracted")
  params.remove("Offroad_DriverMonitoringUncertain")
  return False

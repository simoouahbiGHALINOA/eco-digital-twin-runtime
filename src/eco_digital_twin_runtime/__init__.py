"""Advance a small deterministic device model in discrete time."""

from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class TwinState:
    position_m: float
    velocity_m_s: float
    temperature_c: float


def advance(
    state: TwinState,
    *,
    acceleration_m_s2: float,
    ambient_temperature_c: float,
    seconds: float,
    thermal_response_per_second: float = 0.1,
) -> TwinState:
    """Advance position, velocity, and temperature by one bounded time step."""
    values = (
        state.position_m,
        state.velocity_m_s,
        state.temperature_c,
        acceleration_m_s2,
        ambient_temperature_c,
        seconds,
        thermal_response_per_second,
    )
    if not all(isfinite(value) for value in values):
        raise ValueError("state and inputs must be finite")
    if seconds <= 0 or not 0 <= thermal_response_per_second <= 1:
        raise ValueError("seconds must be positive and thermal response must be in [0, 1]")
    velocity = state.velocity_m_s + acceleration_m_s2 * seconds
    position = state.position_m + state.velocity_m_s * seconds + 0.5 * acceleration_m_s2 * seconds**2
    temperature = state.temperature_c + (
        ambient_temperature_c - state.temperature_c
    ) * min(1.0, thermal_response_per_second * seconds)
    return TwinState(position, velocity, temperature)

"""Electrical panel load and phase-balance checks."""

from __future__ import annotations

from dataclasses import dataclass


VALID_PHASES = {"L1", "L2", "L3"}


@dataclass(frozen=True)
class Circuit:
    name: str
    phase: str
    breaker_a: float
    load_w: float
    demand_percent: float


@dataclass(frozen=True)
class PanelInput:
    circuits: tuple[Circuit, ...]
    voltage_l_n: float
    main_breaker_a: float
    diversity_percent: float


@dataclass(frozen=True)
class PanelResult:
    total_connected_w: float
    demand_load_w: float
    total_demand_a: float
    spare_capacity_a: float
    panel_load_percent: float
    phase_loads_a: dict[str, float]
    phase_imbalance_percent: float
    overloaded_circuits: tuple[str, ...]
    warnings: tuple[str, ...]


def validate_panel(panel: PanelInput) -> None:
    if not panel.circuits:
        raise ValueError("circuits must not be empty")
    for name, value in {
        "voltage_l_n": panel.voltage_l_n,
        "main_breaker_a": panel.main_breaker_a,
        "diversity_percent": panel.diversity_percent,
    }.items():
        if value <= 0:
            raise ValueError(f"{name} must be greater than zero")
    if panel.diversity_percent > 100:
        raise ValueError("diversity_percent must be 100 or lower")
    for circuit in panel.circuits:
        if circuit.phase not in VALID_PHASES:
            raise ValueError(f"{circuit.name} phase must be L1, L2, or L3")
        if circuit.breaker_a <= 0 or circuit.load_w <= 0 or circuit.demand_percent <= 0:
            raise ValueError(f"{circuit.name} has invalid electrical values")
        if circuit.demand_percent > 100:
            raise ValueError(f"{circuit.name} demand_percent must be 100 or lower")


def circuit_current_a(circuit: Circuit, voltage_l_n: float) -> float:
    return circuit.load_w / voltage_l_n


def circuit_demand_current_a(circuit: Circuit, voltage_l_n: float) -> float:
    return circuit_current_a(circuit, voltage_l_n) * circuit.demand_percent / 100


def analyze_panel(panel: PanelInput) -> PanelResult:
    validate_panel(panel)
    total_connected_w = sum(circuit.load_w for circuit in panel.circuits)
    circuit_demand_w = sum(circuit.load_w * circuit.demand_percent / 100 for circuit in panel.circuits)
    demand_load_w = circuit_demand_w * panel.diversity_percent / 100
    total_demand_a = demand_load_w / panel.voltage_l_n
    spare_capacity_a = panel.main_breaker_a - total_demand_a
    panel_load_percent = total_demand_a / panel.main_breaker_a * 100

    phase_loads = {phase: 0.0 for phase in sorted(VALID_PHASES)}
    overloaded: list[str] = []
    for circuit in panel.circuits:
        demand_current = circuit_demand_current_a(circuit, panel.voltage_l_n)
        phase_loads[circuit.phase] += demand_current
        if circuit_current_a(circuit, panel.voltage_l_n) > circuit.breaker_a:
            overloaded.append(circuit.name)

    avg_phase = sum(phase_loads.values()) / 3
    max_deviation = max(abs(value - avg_phase) for value in phase_loads.values())
    phase_imbalance = (max_deviation / avg_phase * 100) if avg_phase else 0

    warnings: list[str] = []
    if panel_load_percent > 80:
        warnings.append("Panel demand exceeds 80% of main breaker rating.")
    if phase_imbalance > 20:
        warnings.append("Phase imbalance exceeds 20%; redistribute single-phase circuits.")
    if overloaded:
        warnings.append("One or more circuits exceed breaker rating.")
    if spare_capacity_a < 0:
        warnings.append("Panel demand exceeds main breaker capacity.")
    if not warnings:
        warnings.append("Panel check passes the configured limits.")

    return PanelResult(
        total_connected_w=round(total_connected_w, 2),
        demand_load_w=round(demand_load_w, 2),
        total_demand_a=round(total_demand_a, 2),
        spare_capacity_a=round(spare_capacity_a, 2),
        panel_load_percent=round(panel_load_percent, 2),
        phase_loads_a={phase: round(value, 2) for phase, value in phase_loads.items()},
        phase_imbalance_percent=round(phase_imbalance, 2),
        overloaded_circuits=tuple(overloaded),
        warnings=tuple(warnings),
    )


def sample_circuits() -> tuple[Circuit, ...]:
    return (
        Circuit("Lighting", "L1", 10, 1200, 90),
        Circuit("Socket Ring", "L2", 32, 3600, 55),
        Circuit("HVAC", "L3", 20, 4200, 80),
        Circuit("Pump Motor", "L1", 16, 2500, 75),
        Circuit("Workshop Outlets", "L2", 32, 5200, 60),
        Circuit("Compressor", "L3", 25, 6100, 85),
    )


def sample_panel() -> PanelInput:
    return PanelInput(
        circuits=sample_circuits(),
        voltage_l_n=230,
        main_breaker_a=100,
        diversity_percent=90,
    )


def result_as_dict(result: PanelResult) -> dict[str, float | str]:
    return {
        "total_connected_w": result.total_connected_w,
        "demand_load_w": result.demand_load_w,
        "total_demand_a": result.total_demand_a,
        "spare_capacity_a": result.spare_capacity_a,
        "panel_load_percent": result.panel_load_percent,
        "phase_imbalance_percent": result.phase_imbalance_percent,
        "overloaded_circuits": ", ".join(result.overloaded_circuits) or "None",
        "warnings": " | ".join(result.warnings),
    }

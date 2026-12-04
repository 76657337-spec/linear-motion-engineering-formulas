#!/usr/bin/env python3
"""
Linear Motion Engineering Formulas & Calculators
Zero-dependency Python library for preliminary sizing of ball screws,
electric screw actuators, scissor linkages, column buckling, and ISO metric threads.

Web versions: https://seriesmotionindustry.com/tools/
License: MIT
"""

from __future__ import annotations

import argparse
import json
import math
from typing import Dict

FIXITY_FACTORS = {
    "fixed-free": 3.4,
    "supported-supported": 9.7,
    "fixed-supported": 15.1,
    "fixed-fixed": 21.9,
}

BUCKLING_K_FACTORS = {
    "fixed-free": 2.0,
    "supported-supported": 1.0,
    "fixed-supported": 0.7,
    "fixed-fixed": 0.5,
}


def ball_screw_critical_speed(
    root_diameter_mm: float,
    span_mm: float,
    fixity: str = "fixed-supported",
    lead_mm: float = 10.0,
) -> Dict[str, float]:
    """Calculate theoretical critical speed (nc), 80% permissible RPM, and max linear speed."""
    if root_diameter_mm <= 0 or span_mm <= 0 or lead_mm <= 0:
        raise ValueError("root_diameter_mm, span_mm, and lead_mm must be positive")
    if fixity not in FIXITY_FACTORS:
        raise ValueError(f"fixity must be one of {list(FIXITY_FACTORS)}")
    fc = FIXITY_FACTORS[fixity]
    nc_rpm = fc * (root_diameter_mm / (span_mm ** 2)) * 1e7
    permissible_rpm = 0.8 * nc_rpm
    max_linear_speed_mm_s = permissible_rpm * lead_mm / 60.0
    return {
        "fixity_factor": fc,
        "critical_speed_rpm": round(nc_rpm, 1),
        "permissible_rpm_80pct": round(permissible_rpm, 1),
        "max_linear_speed_mm_s": round(max_linear_speed_mm_s, 1),
    }


def ball_screw_l10_life(
    ca_n: float,
    mean_load_n: float,
    load_factor: float = 1.3,
    mean_rpm: float = 500.0,
    lead_mm: float = 5.0,
) -> Dict[str, float]:
    """Calculate ISO 3408 L10 rolling-contact fatigue life in revolutions, hours, and km."""
    if min(ca_n, mean_load_n, load_factor, mean_rpm, lead_mm) <= 0:
        raise ValueError("All inputs must be positive")
    ratio = ca_n / (mean_load_n * load_factor)
    l10_rev = (ratio ** 3) * 1e6
    l10_hours = l10_rev / (60.0 * mean_rpm)
    l10_km = (l10_rev * lead_mm) / 1e6
    return {
        "effective_load_ratio": round(ratio, 3),
        "l10_million_revolutions": round(l10_rev / 1e6, 2),
        "l10_operating_hours": round(l10_hours, 1),
        "l10_travel_km": round(l10_km, 1),
    }


def euler_buckling_load(
    root_diameter_mm: float,
    compressed_span_mm: float,
    youngs_modulus_mpa: float = 206000.0,
    fixity: str = "fixed-supported",
) -> Dict[str, float]:
    """Calculate ideal Euler elastic buckling load for a circular shaft in compression."""
    if min(root_diameter_mm, compressed_span_mm, youngs_modulus_mpa) <= 0:
        raise ValueError("Dimensions and modulus must be positive")
    if fixity not in BUCKLING_K_FACTORS:
        raise ValueError(f"fixity must be one of {list(BUCKLING_K_FACTORS)}")
    k = BUCKLING_K_FACTORS[fixity]
    moment_of_inertia_mm4 = math.pi * (root_diameter_mm ** 4) / 64.0
    l_eff = k * compressed_span_mm
    p_euler_n = (math.pi ** 2) * youngs_modulus_mpa * moment_of_inertia_mm4 / (l_eff ** 2)
    return {
        "k_factor": k,
        "moment_of_inertia_mm4": round(moment_of_inertia_mm4, 2),
        "euler_critical_load_n": round(p_euler_n, 1),
        "euler_critical_load_kn": round(p_euler_n / 1000.0, 3),
    }


def electric_actuator_sizing(
    ext_force_n: float,
    mass_kg: float,
    incline_deg: float = 90.0,
    friction_mu: float = 0.02,
    accel_m_s2: float = 1.5,
    speed_mm_s: float = 150.0,
    lead_mm: float = 10.0,
    efficiency: float = 0.85,
) -> Dict[str, float]:
    """Estimate axial thrust, screw RPM, input torque (N*m), and shaft power (W)."""
    if speed_mm_s <= 0 or lead_mm <= 0 or not (0 < efficiency <= 1.0):
        raise ValueError("Check positive speed/lead and 0 < efficiency <= 1")
    g = 9.80665
    rad = math.radians(incline_deg)
    f_total = ext_force_n + mass_kg * g * (math.sin(rad) + friction_mu * math.cos(rad)) + mass_kg * accel_m_s2
    rpm = (speed_mm_s * 60.0) / lead_mm
    torque_nm = (f_total * lead_mm) / (2000.0 * math.pi * efficiency)
    power_w = (f_total * speed_mm_s) / (1000.0 * efficiency)
    return {
        "required_axial_thrust_n": round(f_total, 1),
        "required_rpm": round(rpm, 1),
        "required_torque_nm": round(torque_nm, 3),
        "required_power_w": round(power_w, 1),
    }


def scissor_linkage_force(
    platform_load_n: float,
    arm_length_mm: float,
    angle_min_deg: float = 15.0,
    angle_max_deg: float = 55.0,
    stages: int = 1,
    efficiency: float = 0.85,
) -> Dict[str, float]:
    """Calculate horizontal screw actuator peak thrust, stroke, and vertical lift for a scissor table."""
    if not (1.0 < angle_min_deg < angle_max_deg <= 85.0):
        raise ValueError("Angles must satisfy 1 < angle_min_deg < angle_max_deg <= 85")
    r_min = math.radians(angle_min_deg)
    r_max = math.radians(angle_max_deg)
    f_peak = (stages * platform_load_n) / (efficiency * math.tan(r_min))
    f_top = (stages * platform_load_n) / (efficiency * math.tan(r_max))
    stroke_mm = arm_length_mm * (math.cos(r_min) - math.cos(r_max))
    lift_mm = stages * arm_length_mm * (math.sin(r_max) - math.sin(r_min))
    return {
        "peak_actuator_force_n": round(f_peak, 1),
        "raised_actuator_force_n": round(f_top, 1),
        "required_actuator_stroke_mm": round(stroke_mm, 1),
        "vertical_lift_travel_mm": round(lift_mm, 1),
    }


def iso_metric_thread(nominal_d_mm: float, pitch_mm: float) -> Dict[str, float]:
    """Calculate ISO 68-1 / ISO 724 basic metric thread profile dimensions and stress area."""
    if nominal_d_mm <= 0 or pitch_mm <= 0 or pitch_mm >= nominal_d_mm:
        raise ValueError("Requires positive nominal_d_mm > pitch_mm > 0")
    h = (math.sqrt(3.0) / 2.0) * pitch_mm
    d2 = nominal_d_mm - 0.64951905 * pitch_mm
    d1 = nominal_d_mm - 1.08253175 * pitch_mm
    d3 = nominal_d_mm - 1.22686932 * pitch_mm
    tap_drill = nominal_d_mm - pitch_mm
    stress_area = (math.pi / 4.0) * ((nominal_d_mm - 0.938194 * pitch_mm) ** 2)
    return {
        "nominal_major_d_mm": round(nominal_d_mm, 3),
        "pitch_mm": round(pitch_mm, 3),
        "fundamental_height_H_mm": round(h, 3),
        "basic_pitch_diameter_d2_mm": round(d2, 3),
        "basic_minor_diameter_d1_mm": round(d1, 3),
        "root_minor_diameter_d3_mm": round(d3, 3),
        "approx_tap_drill_mm": round(tap_drill, 2),
        "tensile_stress_area_mm2": round(stress_area, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Linear Motion Engineering Formulas Demo")
    parser.add_argument("--demo", action="store_true", help="Run worked engineering examples")
    args = parser.parse_args()
    if args.demo:
        demo = {
            "critical_speed_20mm_1200mm": ball_screw_critical_speed(16.5, 1200, "fixed-supported", 10.0),
            "l10_life_12500N_2000N": ball_screw_l10_life(12500, 2000, 1.3, 500, 5.0),
            "euler_buckling_16.5mm_1200mm": euler_buckling_load(16.5, 1200, 206000, "fixed-supported"),
            "electric_actuator_vertical_50kg": electric_actuator_sizing(1500, 50, 90, 0.02, 1.5, 150, 10, 0.85),
            "scissor_lift_2000N_15_to_55deg": scissor_linkage_force(2000, 600, 15, 55, 1, 0.85),
            "iso_metric_M8x1.25": iso_metric_thread(8.0, 1.25),
        }
        print(json.dumps(demo, indent=2))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

# Linear Motion Engineering Formulas & Calculators (Python + ISO Data)

Open-source, zero-dependency Python formulas and reference datasets for precision linear motion sizing: **ball screws**, **electric screw actuators**, **scissor lift linkages**, **shaft buckling**, and **ISO 68-1 metric threads**.

Maintained by [Series Motion Industry](https://seriesmotionindustry.com/) — interactive browser versions of these calculators (plus 20+ additional linear motion tools) are freely available at **[seriesmotionindustry.com/tools/](https://seriesmotionindustry.com/tools/)**.

---

## Included Engineering Formulas

| Module / Function | Standard / Basis | Interactive Web Calculator |
| :--- | :--- | :--- |
| `ball_screw_critical_speed()` | Lateral bending first natural frequency ($n_c = f_c \frac{d_r}{L^2}\times 10^7$) | [Ball Screw Critical Speed Calculator](https://seriesmotionindustry.com/tools/ball-screw-critical-speed-calculator/) |
| `ball_screw_l10_life()` | ISO 3408 rolling-contact fatigue life ($L_{10} = (C_a / (F_m f_w))^3 \times 10^6$) | [Ball Screw L10 Life Calculator](https://seriesmotionindustry.com/tools/ball-screw-life-l10-calculator/) |
| `euler_buckling_load()` | Classical Euler elastic column stability ($P_{cr} = \pi^2 E I / (K L)^2$) | [Euler Buckling Load Calculator](https://seriesmotionindustry.com/tools/euler-buckling-calculator/) |
| `electric_actuator_sizing()` | Axial thrust, RPM, input torque & shaft power | [Electric Actuator Sizing Calculator](https://seriesmotionindustry.com/tools/electric-actuator-sizing-calculator/) |
| `scissor_linkage_force()` | Horizontal actuator peak thrust & stroke ($F = N W / (\eta \tan\theta)$) | [Scissor Linkage Force Calculator](https://seriesmotionindustry.com/tools/scissor-linkage-force-calculator/) |
| `iso_metric_thread()` | ISO 68-1 / ISO 724 basic pitch ($d_2$), minor ($d_1, d_3$) & stress area ($A_s$) | [ISO Metric Thread Chart & Calculator (M3–M24)](https://seriesmotionindustry.com/tools/metric-thread-dimensions-chart-calculator/) |

## Quick Start (Python 3.9+, No Dependencies)

```bash
python3 linear_motion_calc.py --demo
```

### Example Usage in Python

```python
from linear_motion_calc import (
    ball_screw_critical_speed,
    ball_screw_l10_life,
    electric_actuator_sizing,
    iso_metric_thread,
)

# 1. Critical speed: d_r = 16.5 mm, L = 1200 mm, Fixed-Supported (fc = 15.1), 10 mm lead
print(ball_screw_critical_speed(root_diameter_mm=16.5, span_mm=1200, fixity="fixed-supported", lead_mm=10))

# 2. ISO 3408 L10 fatigue life: Ca = 12,500 N, Fm = 2,000 N, fw = 1.3, 500 rpm, 5 mm lead
print(ball_screw_l10_life(ca_n=12500, mean_load_n=2000, load_factor=1.3, mean_rpm=500, lead_mm=5))

# 3. Electric screw actuator sizing: 1500 N external load + 50 kg vertical, 150 mm/s, 10 mm lead
print(electric_actuator_sizing(ext_force_n=1500, mass_kg=50, incline_deg=90, speed_mm_s=150, lead_mm=10))

# 4. ISO M8 x 1.25 basic thread dimensions
print(iso_metric_thread(nominal_d_mm=8.0, pitch_mm=1.25))
```

## Included Reference Dataset

- [`iso_metric_threads_m3_m24.csv`](./iso_metric_threads_m3_m24.csv) — Basic major diameter ($d$), pitch ($P$), pitch diameter ($d_2$), minor diameter ($d_1$), root diameter ($d_3$), approximate tap drill ($d - P$), and ISO 898-1 tensile stress area ($A_s$) for standard coarse and fine metric threads from M3 to M24.

## Related Engineering References

- [Complete 244-Model Ball Screw Series Index (PCG, PCI, PFU, PFI, PYFU, PYFI)](https://seriesmotionindustry.com/ball-screw-series-index/)
- [Miniature Ball Screw Size & Model Finder](https://seriesmotionindustry.com/product-category/miniature-ball-screw/)
- [Planetary & Satellite Roller Screws (SRV, SLV, STR)](https://seriesmotionindustry.com/product-category/planetary-roller-screw/)
- [Electric Cylinders & Screw-Driven Linear Actuators](https://seriesmotionindustry.com/product-category/electric-cylinder/)
- [All 28 Free Linear Motion Calculators](https://seriesmotionindustry.com/tools/)

## Disclaimer & License

These equations provide theoretical engineering estimates for preliminary sizing. Always verify mounting stiffness, lubrication, duty cycle, thermal growth, and catalog load ratings before final machine release.

Released under the [MIT License](./LICENSE).

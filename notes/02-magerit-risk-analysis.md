# MAGERIT Risk Analysis & RAID Quick Reference

## 1. MAGERIT Core Formulas
- **Activos (Assets):** data, software, hardware, services, people (`[D]`, `[I]`, `[C]`, `[A]`, `[T]`).
- **Degradación (D):** percentage of asset value lost if a threat hits (`0% – 100%`).
- **Impacto Potencial / Residual:** `Impacto = Valor × Degradación`
- **Riesgo (Risk):** `Riesgo = Impacto × Probabilidad (Frecuencia)`
- **Salvaguardas (Safeguards):** controls that reduce **Probabilidad** (preventive) or **Degradación** (reactive/backup).

## 2. RAID Levels Summary
| Level | Min Disks | Fault Tolerance | Usable Capacity | Best For |
|---|---|---|---|---|
| **RAID 0** | 2 | None (0 disks) | `N × size` | Speed / scratch only |
| **RAID 1** | 2 | 1 disk (mirroring) | `1 × size` (50%) | OS / critical small data |
| **RAID 5** | 3 | 1 disk (distributed parity) | `(N - 1) × size` | Balanced NAS / servers |
| **RAID 6** | 4 | 2 disks (dual parity) | `(N - 2) × size` | High-capacity arrays |
| **RAID 10** | 4 | 1 per mirror pair | `(N / 2) × size` | Databases / high IOPS |

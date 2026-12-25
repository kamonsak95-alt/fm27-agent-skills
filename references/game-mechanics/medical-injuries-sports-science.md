# FM27 Medical Centre, Injuries, Sports Science & Conditioning

- **Topic**: Injury prevention, Medical Centre risk triage, Sports Science/Physio staffing, training intensity sliders, and return-from-injury protocols
- **Game Version**: FM27 `27.2.x`
- **Confidence Level**: `STRONGLY SUPPORTED`
- **Last Verification Date**: `2026-12-26`

---

## 1. Medical Centre Risk Triage

- Monitor **Individual Injury Risk** (`Low` → `Very High`) and **Match Load vs. Training Load** split.
- **High-Risk Warning**: Playing a `High`/`Very High` risk player back-to-back in a high-pressing system (Gegenpress) sharply spikes soft-tissue injury probability.
- **Recurrent Injury Rule**: Never start a player returning from a major injury at ~75% match sharpness for 90 minutes — ramp via **15–30 minute sub appearances** over 2–3 weeks regardless of player complaints.

## 2. Training Load & Rest Protocols

- Avoid stacking heavy physical blocks (`Endurance` / `Quickness`) right before a congested `≥3`-match week (`MIN_MATCHES_FOR_CONGESTED_SCHEDULE = 3`, `VERIFIED` `constants.fmf`).
- **Rest Automation**: Set automatic rest rules for players dropping below ~70–80% condition post-match; use **Half Intensity** or **No Training** for aging veterans and `Injury Prone` players.
- **In-Match Protection**: Use all 5 substitutions — pull pressing players dropping below ~70% condition after minute 60.

## 3. Medical Staffing & Facilities

- Hire **Sports Scientists** (high `Sports Science` for accurate fatigue/load prediction) and **Physiotherapists** (high `Physiotherapy` to shorten recovery timelines).
- Request **Training Facilities** and **Medical Facilities** upgrades from the board to lower baseline injury rates.
- *(Mod note: Community `.fmf` files like 50% Reduced Injuries require a new save to take effect.)*

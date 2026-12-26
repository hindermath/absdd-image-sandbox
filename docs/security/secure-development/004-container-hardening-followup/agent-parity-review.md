# Gemeinsame Regeln / Shared rules · 2026-12-26

DE: T071. Die Testkorrekturen und Nachweise ändern keine gemeinsame Regel.
OpenCode Web bleibt der einzige vorgesehene grafische Zugang. Lokales Lesen
im Editor ist erlaubt. Kein SSH-Login am Container und kein Editor-Attach.
Die Verfassung und die Vorlagen in `scripts/templates/` und
`.specify/templates/` bleiben unverändert. Kein neuer Verfassungsauftrag.

EN: T071. The fixture fixes and evidence do not change shared rules.
OpenCode Web remains the only planned graphical access. Local editor reading
is allowed. No container SSH login or editor attachment. The constitution
and both template trees stay unchanged. No amendment was commissioned.

| Geprüfte Einstiege / Checked entry points | Ergebnis / Result |
| --- | --- |
| `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | Unverändert / unchanged |
| `.github/copilot-instructions.md`, `.github/agents/copilot-instructions.md` | Unverändert / unchanged |
| `scripts/tests/test_spec_kit_agent_surface_parity.py` | 9 Tests bestanden / 9 tests passed |

[Prüfumfang / Test scope](documentation-review.md)

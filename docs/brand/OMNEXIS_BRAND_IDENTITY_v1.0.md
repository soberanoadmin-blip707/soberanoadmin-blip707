# OMNEXIS Brand Identity Standard

**Document:** OMX-BRAND-001  
**Version:** 1.0.0  
**Status:** Proposed, pending human visual approval  
**Canonical assets:** `assets/brand/v1/`

## 1. Brand role

OMNEXIS is the master identity. CUMBRE, OMNEXIS CORE, VERITAS MATRIX, REALITY LEDGER, TREASURY, EXECUTION GATE, IDENTITY CORE, ARKHEO and TITAN are product, governance or architectural identities beneath it. They must not replace or visually compete with the master mark.

## 2. Symbol concept

The symbol combines:
- **Pyramid:** ordered architecture, governance layers and structural integrity.
- **Omega core:** completion, continuity and a governed center.
- **Internal axis:** coherence between authority, evidence and execution.

The mark is an abstract brand symbol. It does not, by itself, establish legal authority, certification, security or verification.

## 3. Canonical assets

| Asset | Path | Intended use |
|---|---|---|
| Primary symbol | `assets/brand/v1/omnexis-mark.svg` | App icon source, avatar, compact placements |
| Primary lockup | `assets/brand/v1/omnexis-wordmark.svg` | Website, presentations, documents |
| Monochrome symbol | `assets/brand/v1/omnexis-mark-mono.svg` | Single-ink and constrained reproduction |
| Legacy banner | `assets/omnexis-banner.svg` | Existing profile banner; preserved unchanged |

The legacy banner remains intact. The new identity assets are additive and versioned.

## 4. Color system

| Token | Hex | Role |
|---|---|---|
| Obsidian | `#08090C` | Primary dark surface |
| Elevated obsidian | `#17191E` | Secondary dark surface |
| Architectural gold | `#F5C040` | Primary brand mark and emphasis |
| Gold highlight | `#FFF0A6` | Limited highlight |
| Gold shadow | `#B77A19` | Depth and gradient endpoint |
| Warm silver | `#D8CBA8` | Secondary text on dark |

Gold is an accent, not a substitute for readable contrast. On light backgrounds use the monochrome mark only after checking contrast and print behavior.

## 5. Typography

Use a neutral, highly legible sans-serif. Preferred stack: Arial, Helvetica, sans-serif. Wordmark tracking is intentionally wide. Do not recreate the wordmark with an unrelated display font.

## 6. Geometry and clear space

- Preserve the SVG viewBox and intrinsic proportions.
- Keep clear space around the symbol at least equal to 10% of its rendered width.
- Never stretch, skew, rotate, crop, outline, bevel or add a drop shadow.
- Do not place the gold mark on a visually noisy background.
- Use the standalone symbol when the full lockup would become illegible.

## 7. Product-family hierarchy

- **OMNEXIS:** master brand.
- **CUMBRE:** governance authority.
- **OMNEXIS CORE:** orchestration engine.
- **VERITAS MATRIX:** verification and blocking controls.
- **REALITY LEDGER:** evidence and traceability.
- **TREASURY:** financial controls.
- **EXECUTION GATE:** controlled execution.
- **IDENTITY CORE:** identity and trust.
- **ARKHEO / TITAN:** architectural and operational capabilities.

Sub-brand assets should inherit the palette and typography but require their own approved specifications. Do not create competing master emblems.

## 8. Accessibility and technical requirements

- SVGs must include a `viewBox`, accessible `title` and `desc`.
- No scripts, embedded raster images, external references or `foreignObject`.
- Preserve vector output and transparent backgrounds.
- Test at 16, 24, 32, 64, 128 and 512 px.
- Verify contrast against each actual deployment surface.
- A monochrome rendering must remain recognizable.

## 9. Governance and release

This standard is **proposed**, not final brand approval. Approval requires human review at small sizes, dark and light surfaces, print reproduction and product UI. Changes must be made in a versioned branch and reviewed by pull request. Never silently replace the legacy banner or change master-brand geometry.

## 10. Acceptance checklist

- [ ] SVG syntax parses.
- [ ] All SVGs have accessible metadata and viewBox.
- [ ] No scripts, external references, embedded images or foreignObject.
- [ ] Palette matches the manifest.
- [ ] Mark remains legible at 16–32 px.
- [ ] Monochrome reproduction remains legible.
- [ ] Legacy banner remains unchanged.
- [ ] Human visual approval recorded before marking the identity approved.

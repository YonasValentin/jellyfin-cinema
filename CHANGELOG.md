# Changelog

## [1.0.0] - 2026-11-27

Initial public release for Jellyfin 12.4.

- Added standalone `cinema.css` combining Nebula (`4d897f2`) with a dark `#09090b` palette, system typography, and `tabular-nums` metadata.
- Unblocked `z-index: -1` backdrops by making `body`, `.backgroundContainer:not(.withBackdrop)`, and `.detailPageWrapperContainer` transparent so backdrops fade cleanly without horizontal seams.
- Expanded Media Bar to an `85vh` top stage (`64vh` on portrait mobile) with `900ms` crossfades, a slow `11s` scale settle without blur, fixed `7px` pagination dots, and right-weighted gradient masks.
- Moved card hover play buttons (`38px`) to the bottom-left with a bottom vignette and gated card hover lift and poster scale transitions behind `@media (hover: hover) and (pointer: fine)`.
- Fixed WCAG 1.4.3 contrast defects on checked checkboxes, `.playedIndicator`, `--nb-muted`, and Jellyfin Enhanced discovery/download badges.
- Replaced centered `:active` transform overrides with standalone `scale: 0.97` so centered episode and modal buttons keep their alignment when pressed.
- Added `--cinema-label-*` CSS variables and `locales/da.css` for overriding injected pseudo-element labels.

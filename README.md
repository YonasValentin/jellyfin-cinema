# Jellyfin Cinema

A dark OLED (`#09090b`) single-file CSS theme for Jellyfin 12.4, Media Bar, and Jellyfin Enhanced. Derived from [nemesbak/jellyfin-nebula](https://github.com/nemesbak/jellyfin-nebula) (`4d897f2`).

Stock Nebula already cleans up Jellyfin 12, but running it with an opaque background hides item backdrops, leaves a hard `#101010` cut under detail headers, keeps white-on-white checkboxes, and places card play buttons right over the center of poster faces. This stylesheet puts a neutral `#09090b` layer over Nebula, unblocks detail backdrops, and adds matching styles for Media Bar and Jellyfin Enhanced (Seerr discovery, info modals, and download queues).

![Home screen with Media Bar hero and Continue Watching rail](screenshots/home.jpg)

<table>
<tr>
<td width="50%"><img src="screenshots/movie-detail.jpg" alt="Movie detail view"><br><b>Movie detail</b>: transparent body and wrappers let fixed backdrops fade cleanly into #09090b.</td>
<td width="50%"><img src="screenshots/season.jpg" alt="Season detail view"><br><b>Season view</b>: fixed row height on episode hover with centered press scaling intact.</td>
</tr>
<tr>
<td colspan="2" align="center"><img src="screenshots/mobile.jpg" alt="Mobile portrait layout" width="320"><br><b>Mobile portrait</b>: edge-to-edge hero, bottom gradient scrim, and desktop hover lifts disabled on touch screens.</td>
</tr>
</table>

## Install

1. Open **Dashboard > General > Branding > Custom CSS code**.
2. Paste:

```css
@import url("https://cdn.jsdelivr.net/gh/YonasValentin/jellyfin-cinema@v1.0.0/cinema.css");
```

3. Click **Save** and force-reload the browser (`Cmd+Shift+R` or `Ctrl+Shift+R`).

Pinning `@v1.0.0` instead of `@main` keeps jsDelivr from pulling unreviewed changes when the server reloads later. The bundled `cinema.css` strips Nebula's Google Fonts `@import` so browsers render directly with `-apple-system` / SF Pro and `tabular-nums` on timings and ratings.

## Recommended settings

Two layout choices live in Jellyfin configuration rather than CSS.

1. Home screen order (User Menu > Home): set Section 1 to **Continue Watching**, Section 2 to **Next Up**, and Section 3 to **Latest Media** instead of **My Media**. Because Jellyfin 12 already shows library links in the top bar, dropping the folder tiles pulls the widescreen **Continue Watching** row into the bottom of the hero viewport.
2. Media Bar transitions (Dashboard > Plugins > Media Bar, optional): set **Fade Transition Duration** to `900`, **Shuffle Interval** to `11000`, and disable **Slide Animation**. Leaving Media Bar's built-in slide animation on applies an `8px` blur filter on every transition; disabling it lets `cinema.css` run a slow `11s` scale settle without blur.

## What it changes over Nebula

| Area | Nebula (`4d897f2`) | Jellyfin Cinema |
| --- | --- | --- |
| Palette and type | `#0b0b0d` with `#8b5cf6` to `#22d3ee` gradients and Google Fonts Inter | `#09090b` OLED ground, `#f5f5f7` primary buttons, native system font stack |
| Detail backdrops | Blocked by opaque `body`; `#101010` cut under `.detailPageWrapperContainer` | Transparent `body` and wrappers fade fixed backdrops into `#09090b`; `38vh` mobile top backdrop |
| Accessibility | Checked checkbox tick at `1.06:1`; `WARNING` badge at `2.16:1`; `--nb-muted` at `#8b8b96` | `#09090b` check tick on `#f5f5f7`; dark-tinted status pills meeting WCAG 1.4.3 `4.5:1`; `--nb-muted` at `0.68` alpha |
| Card hover | Centered overlay circle covering faces; glare sweep (`nbShine`) | `38px` play button anchored bottom-left over a bottom scrim; pointer-only hover lift and `1.045x` zoom |
| Motion and hit targets | `:active` `transform: scale()` breaks `translate(-50%, -50%)`; `360ms` swaps | Standalone CSS `scale: 0.97` on `:active`; `900ms` hero crossfade; episode overview clamped to 2 lines |
| Plugins and i18n | Stock Seerr views; Spanish pseudo-elements (`Visto`, `Etiquetas`, `Enlaces`) | Styles Jellyfin Enhanced Discover/Requests hubs and modals; overridable via `--cinema-label-*` tokens |

Two CSS implementation details matter in practice. First, Jellyfin mounts fixed modals inside detail views and centers `.listItemImageButton` on episode thumbnails using `transform: translate(-50%, -50%)`. Leaving `transform` on `.detailPageWrapperContainer` breaks fixed positioning, and setting `transform: scale()` on `:active` overrides the centering offset. Using standalone CSS `scale: 0.97` on `:active` keeps centered icons aligned while giving tactile press feedback, and clearing `transform` once entrance animations finish leaves fixed modals anchored to the viewport.

## Localization

Default injected labels are English (`Tags`, `Links`, `Discover`, `Requests`). Override them in **Branding > Custom CSS code** below the main `@import`, or load an existing locale file:

```css
@import url("https://cdn.jsdelivr.net/gh/YonasValentin/jellyfin-cinema@v1.0.0/cinema.css");
@import url("https://cdn.jsdelivr.net/gh/YonasValentin/jellyfin-cinema@v1.0.0/locales/da.css");
```

Available tokens in `:root`:

```css
:root {
  --cinema-label-tags: "Tags";
  --cinema-label-links: "Links";
  --cinema-label-discover: "Discover";
  --cinema-label-requests: "Requests";
  --cinema-label-empty-favorites: "No favorites yet\A Click the heart icon on any movie or series to save it here";
}
```

## Tested versions

| Component | Tested version | Notes |
| --- | --- | --- |
| Jellyfin Server / Web | `12.4.0` | Built for the 12.x MUI top bar and React router views |
| Media Bar | `3.0.2.0` | Optional; tested with `layout-marquee` and trailers disabled |
| Jellyfin Enhanced | `12.17.0.0` | Optional; styles native Discover and Requests tabs, search toggle, info modal, and season picker |

## Build from source

`cinema.css` is assembled from `src/base-nebula-4d897f2.css` and `src/cinema-layer.css` using Python 3 standard library only:

```bash
python3 scripts/build.py
```

## License

MIT. See [LICENSE](LICENSE). Base stylesheet written by [nemesbak/jellyfin-nebula](https://github.com/nemesbak/jellyfin-nebula) under the MIT License.

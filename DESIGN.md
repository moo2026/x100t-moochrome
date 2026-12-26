# MooChrome offline workbench

The X100T cover and the existing dark workbench define the visual language. Use the CSS variables in [src/workbench.html](src/workbench.html) for colors, spacing, type and control shapes. Reserve gold for current settings, focus and the export action. The photograph is the primary surface.

Keep one shared frame. A is the v0.9.8 reference or the ungraded input, B is v1.0.3. Put labels outside the image. The comparison slider must accept pointer, touch and keyboard input. The version selector controls single view, recipe saves and full-frame JPEG export. Never burn the divider or viewfinder mask into a photo.

At 820 CSS pixels and below, move adjustments under the photo and give export its own row. Keep status text visible and let labels wrap. Test the offline build with synthetic data at widths from 320 to 1320 pixels. Check keyboard focus, version switching, legacy imports, corrupted backups, masks and both exports. Run the pixel and storage checks with `node tests/check.mjs`.

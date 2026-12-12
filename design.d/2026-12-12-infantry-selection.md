## Selecting individual infantry poses (2026-12-12)

Near infantry selection follows the pose shown on screen. The camera needs the original crowd body, crown and 67 attachment GLBs to project each pose after Unreal discards the static mesh CPU buffers. Keep those 69 exports alongside `kits.json` in Git LFS for guests and stage them in the Linux package. Check each export against its catalogue hash and require its exact path in the package manifest. The exporter shares one position buffer across all material sections in each attachment. Collect the indexed vertices from every section once. The skeletal import source is only needed to rebuild the assets.

The base infantry material retains the original linear faction tint. The overhead view applies a separate dye to the uniform once, before the sleeve markings. Check both materials against their own expected values for all four factions.

# Contributing

Thanks for helping improve the pack.

## Suggest an icon

Open an issue describing the bot feature and the icon you need. Check the existing index first.

## Submit a change

1. Fork the repository and create a branch.
2. Add a PNG or GIF to the relevant category. Use lowercase, underscore-separated filenames.
3. Update `EMOJI_LIST.md` with the filename without its extension. Add new categories to `categories.json` and the README table.
4. Include the source and license for any third-party artwork. Preserve existing attribution.
5. Run `python3 scripts/build_catalog.py` to validate the index and build the catalog.
6. Open a pull request describing the change and its source.

The catalog is built automatically on pull requests. The generated `_site` directory should not be committed.

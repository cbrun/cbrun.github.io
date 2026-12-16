# ToyCatapult author figures

The checked-in `part-*` files are one SHA-256-pinned gzip archive split into numbered parts. Jekyll does not publish this private build directory; the Pages workflow verifies and restores the 344 images before uploading the site. No network request is made during restoration.

To browse the Markdown and figures locally, run `python3 _toycatapult_archive/restore.py capella/toycatapult-tutorial/archive-assets`. The original example project ZIP is stored directly under `archive-assets/Downloads/`.

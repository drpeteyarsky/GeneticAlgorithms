# Appendix G. `toybwr/__main__.py`

- Tag `2.0.0`, commit `dbafa59` (`dbafa5964614b95a5d227829987c99d0d2407fb8`).
- SHA-256 of the whole file `toybwr/__main__.py` at the tag: `7be559b8d49076f66297526f8b53672a5d5e1e489fb9cccb1f360c35b1a5921f`.
- Lines 1 to 6 of 6.

This listing is exact for version 2.0.0.  It is generated from the tag by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

````{.listing}
1  """Entry point of ``python -m toybwr``: runs ``toybwr.cli.main`` and exits with its status."""
2  import sys
3  
4  from .cli import main
5  
6  sys.exit(main())
````

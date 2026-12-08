# Appendix G. `toybwr/__main__.py`

- Version 2.1.0, commit `ea9583a` (`ea9583a50cfde9bcc8f824fd238ab7b048c60f79`).
- SHA-256 of the whole file `toybwr/__main__.py` at the commit: `7be559b8d49076f66297526f8b53672a5d5e1e489fb9cccb1f360c35b1a5921f`.
- Lines 1 to 6 of 6.

This listing is exact for version 2.1.0 (commit `ea9583a`).  It is generated from that commit by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

````{.listing}
1  """Entry point of ``python -m toybwr``: runs ``toybwr.cli.main`` and exits with its status."""
2  import sys
3  
4  from .cli import main
5  
6  sys.exit(main())
````

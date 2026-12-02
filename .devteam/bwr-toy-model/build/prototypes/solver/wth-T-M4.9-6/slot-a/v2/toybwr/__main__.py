"""Entry point of ``python -m toybwr``: runs ``toybwr.cli.main`` and exits with its status."""
import sys

from .cli import main

sys.exit(main())

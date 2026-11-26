"""Allow running the package as: python -m nurse_license_tracker"""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())

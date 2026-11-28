"""支持 ``python -m codec`` 直接运行。"""

import sys

from codec.cli import main

if __name__ == "__main__":
    sys.exit(main())

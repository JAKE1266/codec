"""codec —— 零依赖的编解码命令行工具(base64 / hex / url)。

::

    from codec import b64_encode, b64_decode, detect

    b64_encode("hello".encode())          # aGVsbG8=
"""

from codec.core.codec import (b64_decode, b64_encode, detect, hex_decode,
                              hex_encode, url_decode, url_encode)

__version__ = "1.0.0"

__all__ = ["b64_encode", "b64_decode", "hex_encode", "hex_decode",
           "url_encode", "url_decode", "detect", "__version__"]

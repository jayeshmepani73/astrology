"""Local legacy alias backed by ``swisseph-ffi``.

Runtime source imports the explicit compatibility module, but older debug and
test scripts may still import ``swisseph``. Keeping this local alias avoids
reintroducing the external CPython extension dependency.
"""

from astronomy.swisseph_ffi_compat import *  # noqa: F403

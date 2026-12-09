# Runtime-derived upstream resources

This ZIP contains the patch's Python source, license, metadata and documentation.
It contains no complete upstream bundle, stylesheet or user data. Runtime copies
are derived from the user's installed files; upstream ownership and licenses
continue to apply. The full upstream revision of each uploaded build is unknown.

Ordinary PAIO (MIT): https://github.com/Physton/sd-webui-prompt-all-in-one
Neo PAIO fork (MIT): https://github.com/eduardoabreu81/sd-webui-prompt-all-in-one-neo
vue3-colorpicker (MIT): https://github.com/aesoper101/vue3-colorpicker
Popper and Vue remain upstream-installed dependencies.

Inspected ordinary JS raw SHA256:
9fb79808c1e1455dbff62de186c53e76296bfffe1f02734d187a188485b9f759
Ordinary JS normalized-LF SHA256:
d2acf2ff75a86d5f1d162c9da221cf875de741bfaba1c72a0cf84787f579d6e5
Neo JS SHA256:
47235e258f6f64bf5a9c2790dcbd18b7f5fb007f1a386ddab4cd1560866afbf4
Both inspected CSS raw SHA256:
8d9166b7e5752f18f08fcc89c6c319c330115430ba180d74b28fbbff4b7b8a4d
CSS normalized-LF SHA256:
bf86041a5375b21f63fec1bcc4a4c937a9bd40ff702be49b09e6fefa01c2e3f6

Host interface references (only the Python functions are executed in fixtures):
https://github.com/AUTOMATIC1111/stable-diffusion-webui/blob/master/modules/ui_gradio_extensions.py
https://github.com/lllyasviel/stable-diffusion-webui-forge/blob/main/modules/ui_gradio_extensions.py
https://github.com/Haoming02/sd-webui-forge-classic/blob/neo/modules/ui_gradio_extensions.py

Prior report of a non-opening color picker; not evidence of the current cause:
https://github.com/Physton/sd-webui-prompt-all-in-one/issues/315

Patch source: Copyright (C) 2026 no-yoshimatsu, AGPL-3.0-only. See LICENSE.

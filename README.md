# sabine-frida

Check whether a Python environment contains the Frida integration.

This beta package is a Python wrapper. For actual use you also need Frida and its separate platform tools from the Frida project. Check the upstream project’s platform support and license separately. The wrapper license grants no rights to redistribute upstream software.

## 🚀 Installation

From a source checkout, use an activated Python 3.11 environment (package minimum 3.10). The commands work in PowerShell and POSIX shells. Git is needed for URLs. Installation may access the package registry.

```sh
python -m pip install "git+https://github.com/SmokerGreenOG/sabine-tool-api.git@dafb2bdfb61872b57c8213d200fd9f011cffb390"
python -m pip install .
```

## 🔧 Usage

```sh
python -c "from sabine_frida.plugin import METADATA; print(METADATA.tool_id)"
```

Expected output is `frida`. The ID identifies this importable plugin. This check reads local metadata only. It does not confirm availability of the external tool. See [the plugin declaration](sabine_frida/plugin.py) for the interface and [Tool API](https://github.com/SmokerGreenOG/sabine-tool-api) for the shared types.

## 🛡️ Security

Use only authorized inputs. Keep credentials, paths and private reports out of issues. For a contribution, repeat the import check in a clean environment and include your Python version and a minimal synthetic example.

[Choose a tool](https://github.com/SmokerGreenOG/SmokerGreenOG/blob/main/docs/ECOSYSTEM.md) · [Run the four-file example](https://github.com/SmokerGreenOG/SmokerGreenOG/blob/main/docs/WALKTHROUGH.md)

## 📄 License

MIT — See [LICENSE](LICENSE) for details.

---

<p align="center">
  <em>Made with ❤️ by SmokerGreenOG — Part of the Sabine Core Tool Suite</em>
</p>

# Dependency specification

Executed environment: Python 3.12.14, Node v24.19.0, `@oai/artifact-tool` 2.8.99. Analytics and the original pipeline use Python standard-library modules; no Python package installation is required for supported analytical reconstruction. Optional acquisition uses urllib and network access. Existing original application/Streamlit dependencies are outside the supported Excel release build.

Excel authoring uses the separately supplied Codex primary runtime. It is not vendored and no unverified public installation command is claimed. Provide `CODEX_PRIMARY_RUNTIME_NODE` (absolute Node executable) and `CODEX_PRIMARY_RUNTIME_NODE_MODULES` (directory containing the pinned package and its dependencies). The builder makes a temporary module symlink. `CODEX_PRIMARY_RUNTIME_PYTHON` may select the tested Python executable. Fonts/rendering can vary on other systems; desktop Excel for Mac is not tested here. No network or API credential is required to rebuild from pinned snapshots.

Pin: @oai/artifact-tool == 2.8.99; Node == 24.19.0; Python == 3.12.14 for the tested configuration. Other versions have not been certified.

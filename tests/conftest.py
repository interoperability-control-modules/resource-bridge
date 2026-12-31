"""The interoperability service's matrix plugin (``tests/test_e2e_matrix.py``), when the service is installed: it
gevent-patches the session as an agent's process is patched and resets the protocol proxy managers after each module."""
import importlib.util


def _has(module: str) -> bool:
    try:
        return importlib.util.find_spec(module) is not None
    except ModuleNotFoundError:                     # the parent package is missing
        return False


# The service's testing package, not just the service: a service installed without presentation_service.testing would
# make loading the plugin fail and take every test of this suite with it.
pytest_plugins = ['presentation_service.testing.plugin'] if _has('presentation_service.testing') else []

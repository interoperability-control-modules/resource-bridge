"""The interoperability service's end-to-end matrix with the Resource Bridge doing the writes.

``presentation_service.testing`` (the service's ``e2e`` extra) stands up the Modbus, DNP3 and 2030.5 interfaces in both
roles through real proxies and the service in-process, VOLTTRON's bus stubbed. A ResourceBridgeAgent is configured with
one bridge per device-to-device path and every source publication is delivered to it; in ``bus`` mode its bus-end
bridges also carry the OpenFMB paths over OpenFMB-on-the-VOLTTRON-bus topics, the Message Bus Adapter relaying. One
test per path, per mode. Skipped when the service or the driver stack is not installed. About a minute per mode.
"""
import pytest

pytest.importorskip('presentation_service.testing.paths')

from presentation_service.testing.naming import DEVICES, bridge_name    # noqa: E402
from presentation_service.testing.paths import MatrixOptions, matrix_paths  # noqa: E402


@pytest.fixture(scope='module', params=['harness', 'bus'])
def matrix_options(request):
    return MatrixOptions(writer='resource_bridge', openfmb=request.param)


@pytest.mark.parametrize('path', matrix_paths(), ids=str)
def test_path(matrix, matrix_options, path):
    result = matrix.run_path(path)
    assert result.ok, result.line()
    bridge = f'resource_bridge/{bridge_name(path.kind, path.src, path.dst)}'
    if path.src in DEVICES and path.dst in DEVICES:
        assert result.report_topic == bridge, f'not written through the bridge: {result.line()}'
    elif matrix_options.openfmb == 'bus':
        assert result.report_topic == bridge, f'not carried by the bridge\'s bus end: {result.line()}'

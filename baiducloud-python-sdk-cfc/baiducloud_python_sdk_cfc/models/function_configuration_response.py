"""Response model for APIs returning a FunctionConfiguration directly."""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cfc.models.function_configuration import FunctionConfiguration


class FunctionConfigurationResponse(FunctionConfiguration, BceResponse):
    """Function configuration with BCE response metadata."""

    def __init__(self, **kwargs):
        FunctionConfiguration.__init__(self, **kwargs)
        BceResponse.__init__(self)

    set_metadata_from_headers = BceResponse.set_metadata_from_headers

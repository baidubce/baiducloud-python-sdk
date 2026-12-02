"""
Request entity for ListPipelineDSLResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_bls.models.function_desc import FunctionDesc


class ListPipelineDSLResponse(BceResponse):
    """
    ListPipelineDSLResponse
    """

    def __init__(self, success=None, code=None, total=None, functions=None):
        """
        Initialize ListPipelineDSLResponse response.

        :param success: 请求是否成功
        :type success: bool (optional)

        :param code: 请求码，成功为 `OK`
        :type code: str (optional)

        :param total: 函数总数
        :type total: int (optional)

        :param functions: 函数列表，`total` 与 `functions` 平铺在响应顶层
        :type functions: List[FunctionDesc] (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.total = total
        self.functions = functions

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.success is not None:
            result['success'] = self.success
        if self.code is not None:
            result['code'] = self.code
        if self.total is not None:
            result['total'] = self.total
        if self.functions is not None:
            result['functions'] = [i.to_dict() for i in self.functions]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListPipelineDSLResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('total') is not None:
            self.total = m.get('total')
        if m.get('functions') is not None:
            self.functions = [FunctionDesc().from_dict(i) for i in m.get('functions')]
        return self

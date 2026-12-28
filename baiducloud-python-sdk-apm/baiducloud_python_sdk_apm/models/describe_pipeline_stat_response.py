"""
Response model for DescribePipelineStatResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class DescribePipelineStatResponse(BceResponse):
    """
    DescribePipelineStatResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        request_id=None,
        total_input_rows=None,
        total_output_rows=None,
        total_output_bytes=None,
        avg_duration_ms=None,
    ):
        """
        Initialize DescribePipelineStatResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param total_input_rows: 输入行数。
        :type total_input_rows: int (optional)

        :param total_output_rows: 写入行数。
        :type total_output_rows: int (optional)

        :param total_output_bytes: 总处理数据量（字节）。
        :type total_output_bytes: int (optional)

        :param avg_duration_ms: 平均耗时（毫秒）。
        :type avg_duration_ms: int (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.total_input_rows = total_input_rows
        self.total_output_rows = total_output_rows
        self.total_output_bytes = total_output_bytes
        self.avg_duration_ms = avg_duration_ms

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
        if self.message is not None:
            result['message'] = self.message
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.total_input_rows is not None:
            result['totalInputRows'] = self.total_input_rows
        if self.total_output_rows is not None:
            result['totalOutputRows'] = self.total_output_rows
        if self.total_output_bytes is not None:
            result['totalOutputBytes'] = self.total_output_bytes
        if self.avg_duration_ms is not None:
            result['avgDurationMs'] = self.avg_duration_ms
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribePipelineStatResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('message') is not None:
            self.message = m.get('message')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('totalInputRows') is not None:
            self.total_input_rows = m.get('totalInputRows')
        if m.get('totalOutputRows') is not None:
            self.total_output_rows = m.get('totalOutputRows')
        if m.get('totalOutputBytes') is not None:
            self.total_output_bytes = m.get('totalOutputBytes')
        if m.get('avgDurationMs') is not None:
            self.avg_duration_ms = m.get('avgDurationMs')
        return self

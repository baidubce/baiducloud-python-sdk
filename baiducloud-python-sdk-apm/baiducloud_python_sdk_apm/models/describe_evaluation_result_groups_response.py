"""
Response model for DescribeEvaluationResultGroupsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_apm.models.evaluation_result_group import EvaluationResultGroup


class DescribeEvaluationResultGroupsResponse(BceResponse):
    """
    DescribeEvaluationResultGroupsResponse
    """

    def __init__(
        self,
        success=None,
        code=None,
        message=None,
        request_id=None,
        evaluation_result_groups=None,
        page_no=None,
        page_size=None,
        total_count=None,
        incomplete=None,
    ):
        """
        Initialize DescribeEvaluationResultGroupsResponse response.

        :param success: 请求是否成功。
        :type success: bool (optional)

        :param code: 业务状态码。成功时为 OK。
        :type code: str (optional)

        :param message: 错误说明，成功时可省略。
        :type message: str (optional)

        :param request_id: 失败时返回的请求 ID。
        :type request_id: str (optional)

        :param evaluation_result_groups: 按数据聚合的评估结果列表，按数据时间（dataTimestamp）降序，同时间按聚合键升序。
        :type evaluation_result_groups: List[EvaluationResultGroup] (optional)

        :param page_no: 页码，从1开始计数。
        :type page_no: int (optional)

        :param page_size: 每页数量。
        :type page_size: int (optional)

        :param total_count: 该条数据上的评估结果数量统计 评估结果总数 = 成功 + 失败。
        :type total_count: int (optional)

        :param incomplete: incomplete field
        :type incomplete: bool (optional)
        """
        super().__init__()
        self.success = success
        self.code = code
        self.message = message
        self.request_id = request_id
        self.evaluation_result_groups = evaluation_result_groups
        self.page_no = page_no
        self.page_size = page_size
        self.total_count = total_count
        self.incomplete = incomplete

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
        if self.evaluation_result_groups is not None:
            result['evaluationResultGroups'] = [i.to_dict() for i in self.evaluation_result_groups]
        if self.page_no is not None:
            result['pageNo'] = self.page_no
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.incomplete is not None:
            result['incomplete'] = self.incomplete
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeEvaluationResultGroupsResponse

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
        if m.get('evaluationResultGroups') is not None:
            self.evaluation_result_groups = [
                EvaluationResultGroup().from_dict(i) for i in m.get('evaluationResultGroups')
            ]
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('incomplete') is not None:
            self.incomplete = m.get('incomplete')
        return self

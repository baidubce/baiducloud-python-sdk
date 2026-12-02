"""
Request entity for UpdatePipelineTaskRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_bls.models.pipeline_src import PipelineSrc
from baiducloud_python_sdk_bls.models.pipeline_dest import PipelineDest


class UpdatePipelineTaskRequest(AbstractModel):
    """
    Request entity for UpdatePipelineTaskRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self, pipeline_id, name, src, dsl=None, dest=None, post_mode=None, keep_failure_log=None, failure_log_key=None
    ):
        """
        Initialize UpdatePipelineTaskRequest request entity.

        :param pipeline_id: pipeline_id parameter
        :type pipeline_id: str (required)

        :param name: name parameter
        :type name: str (required)

        :param src: 源端日志集，至少 1 个，按请求体整体替换
        :type src: List[PipelineSrc] (required)

        :param dsl: 加工语句，按请求体整体替换。传入后由服务端做语法校验，不合法时更新失败；不传会清空已有加工语句
        :type dsl: str (optional)

        :param dest: dest parameter
        :type dest: List[PipelineDest] (optional)

        :param post_mode: post_mode parameter
        :type post_mode: int (optional)

        :param keep_failure_log: 是否保留加工失败的日志，按请求体整体替换，不传按 false 处理
        :type keep_failure_log: bool (optional)

        :param failure_log_key: 失败日志写入的字段名，按请求体整体替换。不传会清空已有值
        :type failure_log_key: str (optional)
        """
        super().__init__()
        self.pipeline_id = pipeline_id
        self.name = name
        self.src = src
        self.dsl = dsl
        self.dest = dest
        self.post_mode = post_mode
        self.keep_failure_log = keep_failure_log
        self.failure_log_key = failure_log_key

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.name is not None:
            result['name'] = self.name
        if self.src is not None:
            result['src'] = [i.to_dict() for i in self.src]
        if self.dsl is not None:
            result['dsl'] = self.dsl
        if self.dest is not None:
            result['dest'] = [i.to_dict() for i in self.dest]
        if self.post_mode is not None:
            result['postMode'] = self.post_mode
        if self.keep_failure_log is not None:
            result['keepFailureLog'] = self.keep_failure_log
        if self.failure_log_key is not None:
            result['failureLogKey'] = self.failure_log_key
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdatePipelineTaskRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('pipelineId') is not None:
            self.pipeline_id = m.get('pipelineId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('src') is not None:
            self.src = [PipelineSrc().from_dict(i) for i in m.get('src')]
        if m.get('dsl') is not None:
            self.dsl = m.get('dsl')
        if m.get('dest') is not None:
            self.dest = [PipelineDest().from_dict(i) for i in m.get('dest')]
        if m.get('postMode') is not None:
            self.post_mode = m.get('postMode')
        if m.get('keepFailureLog') is not None:
            self.keep_failure_log = m.get('keepFailureLog')
        if m.get('failureLogKey') is not None:
            self.failure_log_key = m.get('failureLogKey')
        return self

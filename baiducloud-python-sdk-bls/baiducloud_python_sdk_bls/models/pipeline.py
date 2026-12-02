"""
Pipeline information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.pipeline_src import PipelineSrc

from baiducloud_python_sdk_bls.models.pipeline_dest import PipelineDest


class Pipeline(AbstractModel):
    """
    Pipeline
    """

    def __init__(
        self,
        id=None,
        name=None,
        src=None,
        dsl=None,
        dest=None,
        is_preprocessor=None,
        post_mode=None,
        state=None,
        keep_failure_log=None,
        failure_log_key=None,
        created_time=None,
        updated_time=None,
    ):
        """
        Initialize Pipeline instance.

        :param id: 加工任务 ID，形如 `p-` 加 8 位随机串
        :type id: str (optional)

        :param name: 加工任务名称
        :type name: str (optional)

        :param src: 源端日志集
        :type src: List[PipelineSrc] (optional)

        :param dsl: 加工语句，未配置时为空串
        :type dsl: str (optional)

        :param dest: 目的端日志集
        :type dest: List[PipelineDest] (optional)

        :param is_preprocessor: 是否为前置加工
        :type is_preprocessor: bool (optional)

        :param post_mode: 后置加工模式。`0` 持续加工，`1` 历史加工
        :type post_mode: int (optional)

        :param state: state attribute
        :type state: str (optional)

        :param keep_failure_log: 是否保留加工失败的日志
        :type keep_failure_log: bool (optional)

        :param failure_log_key: 失败日志写入的字段名，未配置时为空串
        :type failure_log_key: str (optional)

        :param created_time: 创建时间，UTC 时间，格式 `2006-01-02T15:04:05Z`
        :type created_time: str (optional)

        :param updated_time: 更新时间，UTC 时间，格式 `2006-01-02T15:04:05Z`
        :type updated_time: str (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.src = src
        self.dsl = dsl
        self.dest = dest
        self.is_preprocessor = is_preprocessor
        self.post_mode = post_mode
        self.state = state
        self.keep_failure_log = keep_failure_log
        self.failure_log_key = failure_log_key
        self.created_time = created_time
        self.updated_time = updated_time

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.src is not None:
            result['src'] = [i.to_dict() for i in self.src]
        if self.dsl is not None:
            result['dsl'] = self.dsl
        if self.dest is not None:
            result['dest'] = [i.to_dict() for i in self.dest]
        if self.is_preprocessor is not None:
            result['isPreprocessor'] = self.is_preprocessor
        if self.post_mode is not None:
            result['postMode'] = self.post_mode
        if self.state is not None:
            result['state'] = self.state
        if self.keep_failure_log is not None:
            result['keepFailureLog'] = self.keep_failure_log
        if self.failure_log_key is not None:
            result['failureLogKey'] = self.failure_log_key
        if self.created_time is not None:
            result['createdTime'] = self.created_time
        if self.updated_time is not None:
            result['updatedTime'] = self.updated_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Pipeline

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('src') is not None:
            self.src = [PipelineSrc().from_dict(i) for i in m.get('src')]
        if m.get('dsl') is not None:
            self.dsl = m.get('dsl')
        if m.get('dest') is not None:
            self.dest = [PipelineDest().from_dict(i) for i in m.get('dest')]
        if m.get('isPreprocessor') is not None:
            self.is_preprocessor = m.get('isPreprocessor')
        if m.get('postMode') is not None:
            self.post_mode = m.get('postMode')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('keepFailureLog') is not None:
            self.keep_failure_log = m.get('keepFailureLog')
        if m.get('failureLogKey') is not None:
            self.failure_log_key = m.get('failureLogKey')
        if m.get('createdTime') is not None:
            self.created_time = m.get('createdTime')
        if m.get('updatedTime') is not None:
            self.updated_time = m.get('updatedTime')
        return self

"""
Response model for UpdateFunctionConfigResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cfc.models.environment import Environment
from baiducloud_python_sdk_cfc.models.vpc_config import VpcConfig


class UpdateFunctionConfigResponse(BceResponse):
    """
    UpdateFunctionConfigResponse
    """

    def __init__(
        self,
        uid=None,
        function_name=None,
        function_brn=None,
        function_arn=None,
        description=None,
        region=None,
        version=None,
        version_desc=None,
        runtime=None,
        handler=None,
        memory_size=None,
        timeout=None,
        environment=None,
        code_sha256=None,
        code_size=None,
        commit_id=None,
        updated_at=None,
        last_modified=None,
        role=None,
        log_type=None,
        log_bos_dir=None,
        bls_log_set=None,
        dead_letter_topic=None,
        vpc_config=None,
        pod_concurrent_quota=None,
        service_name=None,
        workspace_id=None,
    ):
        """
        Initialize UpdateFunctionConfigResponse response.

        :param uid: 函数所属用户的标识。
        :type uid: str (optional)

        :param function_name: 函数名称。
        :type function_name: str (optional)

        :param function_brn: 当前函数版本的百度云资源标识。
        :type function_brn: str (optional)

        :param function_arn: 与 FunctionBrn 对应的函数标识。
        :type function_arn: str (optional)

        :param description: 函数描述。
        :type description: str (optional)

        :param region: 函数所在地域。
        :type region: str (optional)

        :param version: 函数版本。$LATEST 表示当前可编辑的版本，已发布的版本使用数字字符串。
        :type version: str (optional)

        :param version_desc: 发布版本时填写的版本描述。
        :type version_desc: str (optional)

        :param runtime: 函数运行时。
        :type runtime: str (optional)

        :param handler: 函数入口。
        :type handler: str (optional)

        :param memory_size: 运行内存，单位为 MB。
        :type memory_size: int (optional)

        :param timeout: 执行超时时间，单位为秒。
        :type timeout: int (optional)

        :param environment: environment field
        :type environment: Environment (optional)

        :param code_sha256: 代码包的 SHA-256 摘要。
        :type code_sha256: str (optional)

        :param code_size: 代码包大小，单位为字节。
        :type code_size: int (optional)

        :param commit_id: 函数变更标识。
        :type commit_id: str (optional)

        :param updated_at: 函数更新时间，采用 RFC 3339 格式。
        :type updated_at: str (optional)

        :param last_modified: 最后修改时间，与 UpdatedAt 相同。
        :type last_modified: str (optional)

        :param role: 执行函数使用的角色。
        :type role: str (optional)

        :param log_type: 日志输出类型。
        :type log_type: str (optional)

        :param log_bos_dir: 日志输出位置。
        :type log_bos_dir: str (optional)

        :param bls_log_set: BLS 日志集。
        :type bls_log_set: str (optional)

        :param dead_letter_topic: 异步调用失败后的死信主题。
        :type dead_letter_topic: str (optional)

        :param vpc_config: vpc_config field
        :type vpc_config: VpcConfig (optional)

        :param pod_concurrent_quota: 单个函数实例的并发配额。
        :type pod_concurrent_quota: int (optional)

        :param service_name: 函数所属的服务名称。
        :type service_name: str (optional)

        :param workspace_id: 函数所在的工作空间 ID。
        :type workspace_id: str (optional)
        """
        super().__init__()
        self.uid = uid
        self.function_name = function_name
        self.function_brn = function_brn
        self.function_arn = function_arn
        self.description = description
        self.region = region
        self.version = version
        self.version_desc = version_desc
        self.runtime = runtime
        self.handler = handler
        self.memory_size = memory_size
        self.timeout = timeout
        self.environment = environment
        self.code_sha256 = code_sha256
        self.code_size = code_size
        self.commit_id = commit_id
        self.updated_at = updated_at
        self.last_modified = last_modified
        self.role = role
        self.log_type = log_type
        self.log_bos_dir = log_bos_dir
        self.bls_log_set = bls_log_set
        self.dead_letter_topic = dead_letter_topic
        self.vpc_config = vpc_config
        self.pod_concurrent_quota = pod_concurrent_quota
        self.service_name = service_name
        self.workspace_id = workspace_id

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
        if self.uid is not None:
            result['Uid'] = self.uid
        if self.function_name is not None:
            result['FunctionName'] = self.function_name
        if self.function_brn is not None:
            result['FunctionBrn'] = self.function_brn
        if self.function_arn is not None:
            result['FunctionArn'] = self.function_arn
        if self.description is not None:
            result['Description'] = self.description
        if self.region is not None:
            result['Region'] = self.region
        if self.version is not None:
            result['Version'] = self.version
        if self.version_desc is not None:
            result['VersionDesc'] = self.version_desc
        if self.runtime is not None:
            result['Runtime'] = self.runtime
        if self.handler is not None:
            result['Handler'] = self.handler
        if self.memory_size is not None:
            result['MemorySize'] = self.memory_size
        if self.timeout is not None:
            result['Timeout'] = self.timeout
        if self.environment is not None:
            result['Environment'] = self.environment.to_dict()
        if self.code_sha256 is not None:
            result['CodeSha256'] = self.code_sha256
        if self.code_size is not None:
            result['CodeSize'] = self.code_size
        if self.commit_id is not None:
            result['CommitId'] = self.commit_id
        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at
        if self.last_modified is not None:
            result['LastModified'] = self.last_modified
        if self.role is not None:
            result['Role'] = self.role
        if self.log_type is not None:
            result['LogType'] = self.log_type
        if self.log_bos_dir is not None:
            result['LogBosDir'] = self.log_bos_dir
        if self.bls_log_set is not None:
            result['BlsLogSet'] = self.bls_log_set
        if self.dead_letter_topic is not None:
            result['DeadLetterTopic'] = self.dead_letter_topic
        if self.vpc_config is not None:
            result['VpcConfig'] = self.vpc_config.to_dict()
        if self.pod_concurrent_quota is not None:
            result['PodConcurrentQuota'] = self.pod_concurrent_quota
        if self.service_name is not None:
            result['ServiceName'] = self.service_name
        if self.workspace_id is not None:
            result['WorkspaceID'] = self.workspace_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateFunctionConfigResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Uid') is not None:
            self.uid = m.get('Uid')
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('FunctionBrn') is not None:
            self.function_brn = m.get('FunctionBrn')
        if m.get('FunctionArn') is not None:
            self.function_arn = m.get('FunctionArn')
        if m.get('Description') is not None:
            self.description = m.get('Description')
        if m.get('Region') is not None:
            self.region = m.get('Region')
        if m.get('Version') is not None:
            self.version = m.get('Version')
        if m.get('VersionDesc') is not None:
            self.version_desc = m.get('VersionDesc')
        if m.get('Runtime') is not None:
            self.runtime = m.get('Runtime')
        if m.get('Handler') is not None:
            self.handler = m.get('Handler')
        if m.get('MemorySize') is not None:
            self.memory_size = m.get('MemorySize')
        if m.get('Timeout') is not None:
            self.timeout = m.get('Timeout')
        if m.get('Environment') is not None:
            self.environment = Environment().from_dict(m.get('Environment'))
        if m.get('CodeSha256') is not None:
            self.code_sha256 = m.get('CodeSha256')
        if m.get('CodeSize') is not None:
            self.code_size = m.get('CodeSize')
        if m.get('CommitId') is not None:
            self.commit_id = m.get('CommitId')
        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')
        if m.get('LastModified') is not None:
            self.last_modified = m.get('LastModified')
        if m.get('Role') is not None:
            self.role = m.get('Role')
        if m.get('LogType') is not None:
            self.log_type = m.get('LogType')
        if m.get('LogBosDir') is not None:
            self.log_bos_dir = m.get('LogBosDir')
        if m.get('BlsLogSet') is not None:
            self.bls_log_set = m.get('BlsLogSet')
        if m.get('DeadLetterTopic') is not None:
            self.dead_letter_topic = m.get('DeadLetterTopic')
        if m.get('VpcConfig') is not None:
            self.vpc_config = VpcConfig().from_dict(m.get('VpcConfig'))
        if m.get('PodConcurrentQuota') is not None:
            self.pod_concurrent_quota = m.get('PodConcurrentQuota')
        if m.get('ServiceName') is not None:
            self.service_name = m.get('ServiceName')
        if m.get('WorkspaceID') is not None:
            self.workspace_id = m.get('WorkspaceID')
        return self

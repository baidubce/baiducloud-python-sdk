"""
Request entity for CreateAnalysisPathRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CreateAnalysisPathRequest(AbstractModel):
    """
    Request entity for CreateAnalysisPathRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        name,
        source_type,
        source_region,
        source_ip,
        source_id,
        dest_type,
        dest_region,
        dest_ip,
        dest_id,
        protocol,
        client_token=None,
        description=None,
        source_vpc_id=None,
        source_port=None,
        dest_vpc_id=None,
        dest_port=None,
    ):
        """
        Initialize CreateAnalysisPathRequest request entity.

        :param client_token: client_token parameter
        :type client_token: str (optional)

        :param name: 路径名称，长度限制为1~65个字符
        :type name: str (required)

        :param description: 路径描述信息，长度限制为0~255个字符
        :type description: str (optional)

        :param source_type: 源资源类型，取值：BCC、BBC、SUBNET、EIP、VPN_CONN、DC
        :type source_type: str (required)

        :param source_region: 源资源所在区域<br/>（当资源类型为EIP或者DC时，sourceRegion可以为空）
        :type source_region: str (required)

        :param source_vpc_id: 源资源所在VPC ID
        :type source_vpc_id: str (optional)

        :param source_ip: 源IP地址
        :type source_ip: str (required)

        :param source_port: 源端口号
        :type source_port: int (optional)

        :param source_id: 源资源ID<br/>（说明：当源资源类型选择EIP时，sourceId可以为空）
        :type source_id: str (required)

        :param dest_type: 目的资源类型，取值：BCC、EIP、VPN、DC、PrivateIP
        :type dest_type: str (required)

        :param dest_region: 目的资源所在区域
        :type dest_region: str (required)

        :param dest_vpc_id: 目的资源所在VPC ID
        :type dest_vpc_id: str (optional)

        :param dest_ip: 目的IP地址<br/>（说明：当目的资源类型为EIP或PrivateIP时，目的IP地址不能为空）
        :type dest_ip: str (required)

        :param dest_port: 目的端口号
        :type dest_port: int (optional)

        :param dest_id: 目的资源ID<br/>（说明：当目的资源类型为EIP或PrivateIP时，目的资源ID可以为空）
        :type dest_id: str (required)

        :param protocol: 协议类型，取值：TCP、UDP、ICMP
        :type protocol: str (required)
        """
        super().__init__()
        self.client_token = client_token
        self.name = name
        self.description = description
        self.source_type = source_type
        self.source_region = source_region
        self.source_vpc_id = source_vpc_id
        self.source_ip = source_ip
        self.source_port = source_port
        self.source_id = source_id
        self.dest_type = dest_type
        self.dest_region = dest_region
        self.dest_vpc_id = dest_vpc_id
        self.dest_ip = dest_ip
        self.dest_port = dest_port
        self.dest_id = dest_id
        self.protocol = protocol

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
        if self.description is not None:
            result['description'] = self.description
        if self.source_type is not None:
            result['sourceType'] = self.source_type
        if self.source_region is not None:
            result['sourceRegion'] = self.source_region
        if self.source_vpc_id is not None:
            result['sourceVpcId'] = self.source_vpc_id
        if self.source_ip is not None:
            result['sourceIp'] = self.source_ip
        if self.source_port is not None:
            result['sourcePort'] = self.source_port
        if self.source_id is not None:
            result['sourceId'] = self.source_id
        if self.dest_type is not None:
            result['destType'] = self.dest_type
        if self.dest_region is not None:
            result['destRegion'] = self.dest_region
        if self.dest_vpc_id is not None:
            result['destVpcId'] = self.dest_vpc_id
        if self.dest_ip is not None:
            result['destIp'] = self.dest_ip
        if self.dest_port is not None:
            result['destPort'] = self.dest_port
        if self.dest_id is not None:
            result['destId'] = self.dest_id
        if self.protocol is not None:
            result['protocol'] = self.protocol
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateAnalysisPathRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')
        if m.get('sourceRegion') is not None:
            self.source_region = m.get('sourceRegion')
        if m.get('sourceVpcId') is not None:
            self.source_vpc_id = m.get('sourceVpcId')
        if m.get('sourceIp') is not None:
            self.source_ip = m.get('sourceIp')
        if m.get('sourcePort') is not None:
            self.source_port = m.get('sourcePort')
        if m.get('sourceId') is not None:
            self.source_id = m.get('sourceId')
        if m.get('destType') is not None:
            self.dest_type = m.get('destType')
        if m.get('destRegion') is not None:
            self.dest_region = m.get('destRegion')
        if m.get('destVpcId') is not None:
            self.dest_vpc_id = m.get('destVpcId')
        if m.get('destIp') is not None:
            self.dest_ip = m.get('destIp')
        if m.get('destPort') is not None:
            self.dest_port = m.get('destPort')
        if m.get('destId') is not None:
            self.dest_id = m.get('destId')
        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')
        return self

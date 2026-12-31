2026-12-31 Version: 0.0.26
- 涉及产品: BLB，SDK版本更新

2026-12-25 Version: 0.0.25
- 涉及产品: BLB，SDK版本更新

2026-12-24 Version: 0.0.24
- 涉及产品: BLB，keepSessionCookieName字段类型由integer改为string

2026-10-16 Version: 0.0.23
- 涉及产品: BLB，监听器健康检查支持HTTP版本和请求方法
- 涉及产品: BLB，服务器组健康检查支持HTTP版本和请求方法
- 涉及产品: BLB，IP组健康检查支持HTTP版本和请求方法

2026-08-05 Version: 0.0.22
- 涉及产品: BLB，查询/创建/更新IP组新增preserveClientIpEnabled和groupTargetType字段
- 涉及产品: BLB，创建/查询/更新服务器组新增preserveClientIpEnabled字段

2026-07-16 Version: 0.0.21
- 涉及产品: BLB，releaseAppBlb释放实例接口query参数新增clientToken字段

2026-07-16 Version: 0.0.20
- 涉及产品: BLB，TCP/HTTP/UDP/SSL/HTTPS监听器创建与更新接口新增clientToken参数
- 涉及产品: BLB，添加、更新、释放后端服务器及释放监听器接口同步变更

2026-07-15 Version: 0.0.19
- 涉及产品: BLB，创建IP组删除memberId、portList、healthCheckPortType、status字段
- 涉及产品: BLB，查询IP组删除healthCheckHost字段
- 涉及产品: BLB，创建/更新IP组成员删除ip、portList等冗余字段
- 涉及产品: BLB，新增计费变更及变配接口支持

2026-07-10 Version: 0.0.18
- 涉及产品: BLB，后端服务器增删改查接口新增desc字段

2026-06-17 Version: 0.0.17
- 涉及产品: BLB，创建服务器组删除privateIp、portList等8个字段
- 涉及产品: BLB，修改后端服务器删除privateIp、status等9个字段
- 涉及产品: BLB，添加后端服务器删除privateIp、policyId等9个字段

2026-06-16 Version: 0.0.16
- 涉及产品: BLB，SDK版本更新

2026-06-08 Version: 0.0.15
- 涉及产品: BLB，createAppBlb创建实例接口变更
- 涉及产品: BLB，describeAppBlbs查询实例新增query.type字段

2026-06-02 Version: 0.0.14
- 涉及产品: BLB，支持集群的创建、升级与续费
- 涉及产品: BLB，支持查询集群列表及集群详情
- 涉及产品: BLB，支持查询集群下BLB实例及更新集群

2026-06-01 Version: 0.0.13
- 涉及产品: BLB，支持服务发布点的创建、更新与删除
- 涉及产品: BLB，支持服务发布点列表及详情查询
- 涉及产品: BLB，支持服务发布点鉴权信息的增改删
- 涉及产品: BLB，支持服务发布点与实例的绑定和解绑

2026-05-29 Version: 0.0.12
- 涉及产品: BLB，支持IP组的创建、查询、更新与删除
- 涉及产品: BLB，支持IP组成员的创建、查询、更新与删除
- 涉及产品: BLB，支持IP组协议的创建、更新与删除

2026-05-28 Version: 0.0.11
- 涉及产品: BLB，支持查询普通安全组和企业安全组
- 涉及产品: BLB，支持绑定与解绑普通安全组
- 涉及产品: BLB，支持绑定与解绑企业安全组

2026-05-28 Version: 0.0.10
- 涉及产品: BLB，支持查询后端服务器列表及健康状态
- 涉及产品: BLB，支持添加、更新、释放后端服务器

2026-05-28 Version: 0.0.9
- 涉及产品: BLB，支持创建TCP/UDP/HTTP/HTTPS/SSL监听器
- 涉及产品: BLB，支持查询各协议类型监听器及全量监听列表
- 涉及产品: BLB，支持更新TCP/UDP/HTTP/HTTPS/SSL监听器配置
- 涉及产品: BLB，支持释放监听器资源

2026-05-27 Version: 0.0.8
- 涉及产品: BLB，新增服务器组的创建、查询、更新、删除接口
- 涉及产品: BLB，新增服务器组端口的创建、更新、删除接口
- 涉及产品: BLB，新增后端服务器的添加、修改、移除及查询接口
- 涉及产品: BLB，实例详情新增name、vpcId、ipv6、supportAcl字段

2026-05-25 Version: 0.0.7
- 涉及产品: BLB，更新实例新增query.clientToken字段，支持幂等控制
- 涉及产品: BLB，涉及创建、释放、查询、ACL更新及保护开关等实例接口变更

2026-05-22 Version: 0.0.6
- 涉及产品: BLB，支持创建、更新、查询及释放实例
- 涉及产品: BLB，支持查询实例列表及详情
- 涉及产品: BLB，支持更新实例ACL功能
- 涉及产品: BLB，支持修改实例保护开关

2026-05-22 Version: 0.0.5
- 涉及产品: BLB，新增应用型实例创建、查询、更新、释放接口
- 涉及产品: BLB，新增TCP/UDP/HTTP/HTTPS/SSL监听器增删改查接口
- 涉及产品: BLB，新增转发策略创建、修改、查询、删除接口

2026-04-10 Version: 0.0.4
- 涉及产品: BLB, 更新models中的init文件，支持import *方式引入model

2026-04-09 Version: 0.0.3
- 涉及产品: BLB，更新间接引入core包，目录整理

2026-04-02 Version: 0.0.2
- 【blb】询价接口添加响应

2026-03-20 Version: 0.0.1
- 【blb】python sdk自动生成
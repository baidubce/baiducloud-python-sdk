2026-12-07 Version: 0.0.7
- 修复 util 包缺少 __init__.py 导致 find_packages 打包时丢弃该目录，进而 SDK 导入 request_body_utils 报 ModuleNotFoundError 的问题

2026-07-30 Version: 0.0.6
- 新增 API Key、AccessToken 鉴权方式支持

2026-06-17 Version: 0.0.5
- 兼容返回异常，有Code、Message、RequestId首字母大写场景

2026-05-25 Version: 0.0.4
- install_requires增加requests

2026-02-11 Version: 0.0.3
- 升级metadata类型

2026-02-11 Version: 0.0.2
- 升级bce_response

2026-02-04 Version: 0.0.1
- Init
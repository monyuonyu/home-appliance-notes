[日本語](README.md) | [English](README.en.md) | **简体中文**

# 家电通信笔记（大金、SwitchBot、东芝 IoLIFE）

为了用自己的程序控制家电而整理的通信协议笔记。**非官方**，与各厂商无关，厂商更新后可能失效。

| 设备 | 连接方式 | 验证范围 |
|---|---|---|
| [大金空调](docs/daikin-dsiot.md)（うるさら X） | 局域网直连，无需认证 | 读取和操作均在一台实机上验证 |
| [SwitchBot](docs/switchbot.md) | 官方云 API v1.1 | 在实机上验证，主要记录与官方文档不同之处 |
| [东芝空调](docs/toshiba-iolife.md)（IoLIFE） | 通过东芝的云 | 读取已在实机上验证。**操作尚未在实机上验证** |

如无特别说明，内容均为 2026 年 7 月至 12 月在自己的设备上所见，其他型号或版本可能不同。**笔记正文为日语。**

## 工具

- `tools/daikin_snapshot.py`：保存大金空调的全部数值，并显示与上次的差异，用于寻找未知项目
- `tools/switchbot.py`：带签名调用一次 SwitchBot API

两者都只需要 Python 标准库。

请只用于自己的设备，不要把 ID、密码或令牌写进代码或公开的地方。

[MIT](LICENSE)

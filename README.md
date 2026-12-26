<h1 align="center">MindStudio Ops Generator</h1>

<div align="center">
<p><b><span style="font-size:24px;">昇腾 AI 算子工程生成工具</span></b></p>

 [![快速入门](https://badgen.net/badge/快速入门/QuickStart/blue)](docs/zh/quick_start/msopgen_quick_start.md)
 [![AI问答(DeepWiki)](https://badgen.net/badge/AI问答/DeepWiki/blue)](https://deepwiki.com/mindstudio-docs/master) 
 [![AI问答(ZRead)](https://badgen.net/badge/AI问答/ZRead/blue)](https://zread.ai/mindstudio-docs/master) 
 [![精确搜索](https://badgen.net/badge/精确搜索/ReadTheDocs/blue)](https://mindstudio-docs-master.readthedocs.io/zh-cn/latest/) 
 [![昇腾社区](https://badgen.net/badge/昇腾社区/Community/blue)](https://www.hiascend.com/cn/developer/software/mindstudio) 
 [![报告问题](https://badgen.net/badge/报告问题/Issues/blue)](https://gitcode.com/Ascend/msopgen/issues) 

</div>

简体中文 | [English](README_EN.md)

## ✨ 最新消息

<span style="font-size:14px;">

🔹 **[2026.12.19]**：MindStudio Ops Generator 26.3.0 版本发布，强化输入安全校验与占位符拦截，修复多项 Ascend C 与 JSON 解析生成缺陷，完成废弃 Gitee 样例迁移整改，详情请参见《[版本说明](https://gitcode.com/Ascend/msopgen/releases/tag/tag_MindStudio_26.3.0.B090_001)》。  
🔹 **[2026.02.10]**：msOpGen适配Ascend C算子新工程    
🔹 **[2025.12.31]**：MindStudio Ops Generator 项目全面开源

</span>

## ℹ️ 简介

MindStudio Ops Generator（算子工程生成，msOpGen）是算子工程自动生成工具，支持多种类型工程的快速构建，使用户能够专注于算子的核心逻辑与算法实现，避免在项目搭建、编译配置等重复性任务上耗费大量时间，从而显著提升开发效率。

## ⚙️ 功能介绍

目前已支持的功能如下：

| 功能名称                        | 功能描述                                      |
|-----------------------------|-------------------------------------------|
| **算子工程创建**                  | 引导用户按步骤创建标准化的昇腾AI自定义算子工程。                 |
| **算子实现框架生成** | 自动生成Host侧与Kernel侧的算子开发框架代码，支持按步骤完成算子功能实现。 |
| **算子工程编译与部署**               | 在完成开发后，支持一键编译并生成自定义算子安装包（*.run），可部署到昇腾设备。 |

## 🚀 快速入门

基于入门教程中开发的简易加法算子，演示msOpGen工具的核心功能，详细操作步骤请参见《[msOpGen 快速入门](./docs/zh/quick_start/msopgen_quick_start.md)》。

## 📦 安装指南

msOpGen工具支持在线安装、离线安装以及源码安装，具体请参见《[msOpGen 安装指南](docs/zh/install_guide/msopgen_install_guide.md)》。

## 📘 使用指南

工具的详细使用方法，请参见《[msOpGen 使用指南](docs/zh/user_guide/msopgen_user_guide.md)》。

## 💡 典型案例

msOpGen工具通过一些典型案例帮助用户理解并熟悉工具，具体案例请参见《[msOpGen 典型案例](docs/zh/best_practices/example.md)》。

## ❓ FAQ

常见问题及解决方案，请参见《[msOpGen FAQ](docs/zh/support/msopgen_faq.md)》。

## 🌌 智能检索

为提升文档查阅效率，我们提供多种高效检索方式：  
🔹 [AI 问答（DeepWiki）](https://deepwiki.com/mindstudio-docs/master)：自然语言问答，快速把握项目架构与模块关系。   
🔹 [AI 问答（ZRead）](https://zread.ai/mindstudio-docs/master)：中文问答体验更优，精准定位功能用法与细节。   
🔹 [精确搜索（ReadTheDocs）](https://mindstudio-docs-master.readthedocs.io)：关键词全文检索，直达接口、参数与报错等信息。  

## 🛠️ 贡献指南

欢迎参与项目贡献，请参见《[贡献指南](./docs/zh/contributing/contributing_guide.md)》。

## ⚖️ 相关说明

🔹《[版本说明](https://gitcode.com/Ascend/msopgen/releases)》  
🔹《[许可证声明](./docs/zh/legal/license_notice.md)》  
🔹《[安全声明](./docs/zh/legal/security_statement.md)》  
🔹《[免责声明](./docs/zh/legal/disclaimer.md)》

## 🤝 建议与交流

欢迎大家为社区做贡献。如果有任何疑问或建议，请提交[Issues](https://gitcode.com/Ascend/msopgen/issues)，我们会尽快回复。感谢您的支持。

|                                                                         即时互动（微信群）                                                                          |                                                                               官方资讯（公众号）                                                                                | 深度支持（助手/论坛）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|:----------------------------------------------------------------------------------------------------------------------------------------------------------:|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------:|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| <img src="https://raw.gitcode.com/Ascend/docs/files/master/common/Writing_Template/figures/qr_code_wechat_work.png" width="120"><br><sub>*扫码加入技术交流群*</sub> | <img src="https://raw.gitcode.com/Ascend/docs/files/master/common/Writing_Template/figures/qr_code_wechat_official_account.png" width="120"><br><sub>*扫码关注官方公众号*</sub> | 扫码入群并关注公众号，直达 MindStudio 用户与开发者最快捷的交流平台：<br> **快速提问：** 与社区小伙伴即时探讨技术问题<br>**掌握动态：** 第一时间获取版本发布与功能更新通知<br> **经验共享：** 与广大开发者交流最佳实践与实战心得  <br> <br> **更多支持渠道**：👉 昇腾助手：[![WeChat](https://img.shields.io/badge/WeChat-07C160?style=flat-square&logo=wechat&logoColor=white)](https://gitcode.com/Ascend/msit/blob/master/docs/zh/figures/readme/xiaozhushou.png) 👉 昇腾论坛：[![Website](https://img.shields.io/badge/Website-%231e37ff?style=flat-square&logo=RSS&logoColor=white)](https://www.hiascend.com/forum/) |

## 🙏 致谢

本工具由华为技术有限公司与开发者联合贡献。

感谢来自社区的每一个PR，欢迎贡献。

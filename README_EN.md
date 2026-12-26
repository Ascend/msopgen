<h1 align="center">MindStudio Ops Generator</h1>

<div align="center">
<p><b><span style="font-size:24px;">Ascend AI Operator Project Generator</span></b></p>

 [![Quick Start](https://badgen.net/badge/Quick%20Start/QuickStart/blue)](docs/en/quick_start/msopgen_quick_start.md)
 [![AI Q&A (DeepWiki)](https://badgen.net/badge/AI%20Q%26A/DeepWiki/blue)](https://deepwiki.com/mindstudio-docs/master) 
 [![AI Q&A (ZRead)](https://badgen.net/badge/AI%20Q%26A/ZRead/blue)](https://zread.ai/mindstudio-docs/master) 
 [![Exact Search](https://badgen.net/badge/Exact%20Search/ReadTheDocs/blue)](https://mindstudio-docs-master.readthedocs.io/zh-cn/latest/) 
 [![Ascend Community](https://badgen.net/badge/Ascend%20Community/Community/blue)](https://www.hiascend.com/eng/developer/software/mindstudio) 
 [![Report Issues](https://badgen.net/badge/Report%20Issues/Issues/blue)](https://gitcode.com/Ascend/msopgen/issues) 

</div>

English | [简体中文](README.md)

## ✨Latest News

<span style="font-size:14px;">

🔹  **[2026.12.19]**: MindStudio Ops Generator 26.3.0 is released with enhanced input security validation and placeholder interception, fixes for multiple Ascend C and JSON parsing/generation defects, and migration of deprecated Gitee samples. For details, see [Release Notes](https://gitcode.com/Ascend/msopgen/releases/tag/tag_MindStudio_26.3.0.B090_001).  
🔹  **[2026.02.10]**: msOpGen adapts to new Ascend C operator projects.   
🔹  **[2025.12.31]**: MindStudio Ops Generator is fully open-sourced.

</span>

## ℹ️ Overview

MindStudio Ops Generator (msOpGen) is a tool for automatically generating operator projects. It supports quick construction of various types of projects, allowing users to focus on the core logic and algorithm implementation of operators. This eliminates time-consuming, repetitive tasks such as build and configuration, thereby significantly improving development efficiency.

## ⚙️ Features

Currently, the following functions are supported:

| Function                       | Description                                     |
|-----------------------------|-------------------------------------------|
| **Operator project creation**                 | Guides users to create a standard Ascend custom operator project step by step.                |
| **Operator implementation framework generation**| Automatically generates the operator development framework code on the host and kernel, and supports step-by-step implementation of operator functions.|
| **Operator project build and deployment**              | Builds and generates a custom operator installation package (`*.run`) for deployment to Ascend devices in one-click mode after the development is completed.|

## 🚀 Quick Start

For details, see [msOpGen Quick Start](./docs/en/quick_start/msopgen_quick_start.md).

## 📦 Installation Guide

For details about the environment dependencies and installation methods of msOpGen, see [msOpGen Installation Guide](docs/en/install_guide/msopgen_install_guide.md).

## 📘 User Guide

For details about how to use the tool, see [msOpGen User Guide](docs/en/user_guide/msopgen_user_guide.md).

## 💡 Typical Cases

msOpGen provides some typical cases to help users understand and get familiar with the tool. For details, see [msOpGen Typical Cases](docs/en/best_practices/example.md).

## ❓ FAQ

For common questions and solutions, see [msOpGen FAQ](docs/en/support/msopgen_faq.md).

## 🌌 Intelligent Search

To improve documentation efficiency, we provide multiple efficient search methods:  
🔹 [AI Q&A (DeepWiki)](https://deepwiki.com/mindstudio-docs/master): Use natural-language questions to quickly understand the project architecture and module relationships.   
🔹 [AI Q&A (ZRead)](https://zread.ai/mindstudio-docs/master): Provides a better Chinese Q&A experience and accurately locates feature usage and details.   
🔹 [Exact Search (ReadTheDocs)](https://mindstudio-docs-master.readthedocs.io): Perform full-text keyword searches to go directly to information about interfaces, parameters, and error messages.  

## 🛠️ Contribution Guide

You are welcome to contribute to the project. For details, see [Contribution Guide](./docs/en/contributing/contributing_guide.md).

## ⚖️ Related Notes

🔹 [Release Notes](https://gitcode.com/Ascend/msopgen/releases)   
🔹 [License Notice](./docs/en/legal/license_notice.md)   
🔹 [Security Statement](./docs/en/legal/security_statement.md)   
🔹 [Disclaimer](./docs/en/legal/disclaimer.md) 

## 🤝 Suggestions and Communication

You are welcome to contribute to the community. If you have any questions or suggestions, please submit [Issues](https://gitcode.com/Ascend/msopgen/issues). We will reply as soon as possible. Thank you for your support.

| Real-time interaction (WeChat group) | Official information (WeChat Official Account) | In-depth support (Assistant/Forum) |
|:----------------------------------------------------------------------------------------------------------------------------------------------------------:|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------:|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| <img src="https://raw.gitcode.com/Ascend/docs/files/master/common/Writing_Template/figures/qr_code_wechat_work.png" width="120"><br><sub>*Scan the QR code to join the technical exchange group.*</sub> | <img src="https://raw.gitcode.com/Ascend/docs/files/master/common/Writing_Template/figures/qr_code_wechat_official_account.png" width="120"><br><sub>*Scan the QR code to follow the official WeChat account.*</sub> | Scan the QR code to join the group and follow the official account to directly access the fastest communication platform for MindStudio users and developers:<br> **Ask questions quickly:** Discuss technical questions with community members in real time<br>**Stay up to date:** Get timely notifications about version releases and feature updates<br> **Share experiences:** Exchange best practices and practical experience with developers  <br> <br> **More support channels**: 👉 Ascend Assistant: [![WeChat](https://img.shields.io/badge/WeChat-07C160?style=flat-square&logo=wechat&logoColor=white)](https://gitcode.com/Ascend/msit/blob/master/docs/zh/figures/readme/xiaozhushou.png) 👉 Ascend Forum: [![Website](https://img.shields.io/badge/Website-%231e37ff?style=flat-square&logo=RSS&logoColor=white)](https://www.hiascend.com/forum/) |

## 🙏 Acknowledgements

This tool is jointly contributed by Huawei Technologies Co., Ltd. and developers.

Thanks for every PR from the community, and contributions are welcome.

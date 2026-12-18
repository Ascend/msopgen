# msOpGen Installation Guide

<br>

## 1. Installation Description

This tool has been integrated into CANN. If CANN has been installed and this tool does not need to be updated, you can directly use it without following the instructions in this document.

If CANN has not been installed in your environment, install the Ascend NPU driver and CANN software (including the Toolkit and ops) by referring to [CANN Quick Installation](https://www.hiascend.com/en/cann/download), and configure environment variables.

If you need to upgrade this tool separately or use the latest version, you can install it in any of the following ways: [Online Installation](#21-online-installation), [Offline Installation](#22-offline-installation), and [Source Installation](#23-source-installation).

> [!WARNING]
>
> **Installation Path Risk**: If you install the `msopgen`/`msopst` `.whl` packages in the CANN environment directory, such as `$ASCEND_HOME_PATH`, or another directory that is not an independent Python virtual environment, the installation process deletes **all existing files** in the `bin/` directory and retains only the script files included in the current installation package, such as `msopgen` and `msopst`. This may accidentally delete the executable files of other CANN tools or third-party tools in the `bin/` directory and affect their normal use.
>
> **Recommendation**:
>
> - You are advised to install the packages in an independent Python virtual environment, such as one created with `conda create` or `python -m venv`.
> - If you must install the packages in the CANN directory, back up the files in the `bin/` directory before installation and restore them as needed after installation.

## 2. Installation Methods

### 2.1 Online Installation

If your device has Internet access, you can run a single command to automatically download and install the tool. Visit the [Ascend community](https://www.hiascend.com/en/developer/software/mindstudio/download), select the target CANN version, and choose "Online" installation method. The system will guide you through the subsequent operations.

### 2.2 Offline Installation

For devices that are not connected to the Internet, such as those on an enterprise intranet, download the complete offline installation package on a device that has Internet access and then transfer the package to the target device for installation. Visit the [Ascend community](https://www.hiascend.com/en/developer/software/mindstudio/download), select the target CANN version, and choose "Offline" installation method. The system will guide you through the subsequent operations.

### 2.3 Source Installation

To use the functions of the latest code or modify the source code to enhance functions, you can download the code from this repository, build and package the tool, and install it.

#### 2.3.1 Preparing the Environment

All source code compilation uses the standard MindStudio build environment.

- For daily development or when you use a released image, refer to the [MindStudio Tool Development Environment Installation Guide](https://gitcode.com/Ascend/msot/blob/26.3.0/docs/en/common/dev_env_setup.md).
- If you need to reproduce the environment from a base operating system, or to perform source code build verification or unit test verification, you must refer to the [MindStudio Unified Build Image Creation Guide](https://gitcode.com/Ascend/msot/blob/26.3.0/docs/en/common/docker_image_build_guide.md) to build the environment image on site from the openEuler base image.

The source code compilation and unit test commands later in this document are all run in the container of the specified image or of the environment image built on site. The CANN software package version, GCC version, and Python version are subject to the Unified Build Image Creation Guide, and this repository does not maintain them separately.

After the image is built, you must use the `ctr_in.py` command provided in Chapter 7 of the Unified Build Image Creation Guide to start and enter the container in an interactive terminal. Do not use a plain `docker run` to create a container, and do not use `docker exec <container_name> bash -c '<command>'` to replace the interactive environment. Otherwise, the initialization of the Python, GCC, and CANN environments may be skipped.

After you enter the interactive container shell opened by `ctr_in.py`, run the following command to clone this repository:

```bash
cd ~
git clone https://gitcode.com/Ascend/msopgen.git -b 26.3.0
```

#### 2.3.2 Compilation

Stay in the same interactive container shell opened by `ctr_in.py`, and run the following command in the repository root directory to automatically download dependencies and build:

```bash
cd ~/msopgen
python3 build.py
```

After the build succeeds, the installation packages are generated in the `artifacts/` directory, including the `mindstudio_opgen` and `mindstudio_opst` `.whl` packages.

#### 2.3.3 Unit Tests (Optional)

This step is not required for installation. If you need to verify the basic functions of the code, you can run the unit tests:

```bash
cd ~/msopgen
python3 build.py test
```

If the return code of the command is 0 and no test case fails, the unit tests pass.

#### 2.3.4 Installation

##### 2.3.4.1 Installation Package

Copy the `.whl` packages to the operating environment (not required for local installation) and run the following commands to perform the installation:

```bash
pip install mindstudio_opgen-xxxxx.whl
pip install mindstudio_opst-xxxxx.whl
```

## 3. Installation Verification

After the installation is complete, run the following command to check whether the tool is successfully installed:

```shell
msopgen --help
```

If no error is reported and the help information is displayed, the installation is successful.

## 4. Uninstallation

To uninstall the tool, perform the following steps:

1. Download the script.

   ```bash
   curl -O https://inst.obs.cn-north-4.myhuaweicloud.com/26.3.0/ms_install.py
   .0/ms_install.py
   ```

   > [!NOTE]
   >
   > - Internet access is required to download the script. If your target environment is offline or does not allow Internet access, download the script on an Internet-connected device first, then copy it to the target device.
   > - If the command does not respond, or you encounter connection failures, SSL certificate errors, or other issues, refer to the [FAQ](https://www.hiascend.com/developer/blog/details/02176213671719317003).

2. Uninstall the tool.

   ```bash
   python3 ms_install.py uninstall {tools_name}
   ```

   Replace `{tools_name}` with the name of the tool to be uninstalled. You can run the `python3 ms_install.py help` command to query the tool name, which is displayed in the `Available Tools` field of the command output.

   If the uninstallation is successful, the following information is displayed:

   ```text
   Successfully uninstalled 1 tool ({tools_name})
   ```

## 5. Upgrade

Upgrades follow the "uninstall first, then install" process. Simply run the installation command. The tool will automatically remove the previous version and guide you through the upgrade process.

You can run the `msopgen --version` command to view the version information of the current environment and then select the version to be upgraded. When upgrading the version, pay attention to the version mapping. For details, see [Release Notes](https://gitcode.com/Ascend/release-management/blob/master/MindStudio/26.3.0/release_notes_en.md).

## 6. Running UT and ST Cases

3.7 <= Python version <= 3.11. Replace `${INSTALL_DIR}` with the path for storing the CANN software files after installation. For example, if you install the Ascend-cann-toolkit software package, the file storage path after installation is `$HOME/Ascend/cann`.

```shell
source ${INSTALL_DIR}/set_env.sh
```

The test report is stored in the `output` directory.

```sh
cd msopgen
python build.py test
```

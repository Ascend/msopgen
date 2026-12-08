# -------------------------------------------------------------------------
# This file is part of the MindStudio project.
# Copyright (c) 2026 Huawei Technologies Co.,Ltd.
#
# MindStudio is licensed under Mulan PSL v2.
# You can use this software according to the terms and conditions of the Mulan PSL v2.
# You may obtain a copy of Mulan PSL v2 at:
#
#          http://license.coscl.org.cn/MulanPSL2
#
# THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
# EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
# MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
# See the Mulan PSL v2 for more details.
# -------------------------------------------------------------------------

import importlib.util
import os
import sys
import types
from pathlib import Path


SOURCE = Path(__file__).resolve().parents[3] / "test/test_msopgen/st/msopgen/golden/golden_from_ms_json/golden_output_cpp/cmake/util/ascendc_bin_param_build.py"


def test_fallback_soc_uses_builder_value(tmp_path, monkeypatch):
    const_var = types.ModuleType("const_var")
    const_var.SOC_MAP_EXT = {}
    const_var.WFLAGS = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
    const_var.WMODES = 0o644
    const_var.BIN_CMD = "compile {soc} {param}\n"
    const_var.CHK_CMD = "check {res_file}\n"
    opdesc_parser = types.ModuleType("opdesc_parser")
    opdesc_parser.OpDesc = object
    monkeypatch.setitem(sys.modules, "const_var", const_var)
    monkeypatch.setitem(sys.modules, "opdesc_parser", opdesc_parser)
    spec = importlib.util.spec_from_file_location("ascendc_bin_param_build_under_test", SOURCE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    builder = object.__new__(module.BinParamBuilder)
    builder.soc = "ascend910b"
    builder.out_path = str(tmp_path)
    builder.op_type = "Add"
    builder.op_file = "add"
    builder.op_intf = "add"
    builder._write_buld_cmd("param.json", "bin", 0)

    script = (tmp_path / "Add-add-0.sh").read_text()
    assert "Ascend910b" in script

from types import SimpleNamespace

import pytest

from msopgen.interface import utils
from msopgen.interface.const_manager import ConstManager
from msopgen.interface.op_info_ir import IROpInfo
from msopgen.interface.op_info_tf import TFOpInfo


def _ir_info():
    return IROpInfo(SimpleNamespace(input_path="", gen_flag=True, output_path="", op_type=""))


def test_ir_format_rejects_unsupported_value():
    with pytest.raises(utils.MsOpGenException) as error:
        utils.CheckFromConfig().check_ir_format("ND; injected")

    assert error.value.args[0] == ConstManager.MS_OP_GEN_INVALID_PARAM_ERROR


def test_excel_io_name_rejects_code_injection():
    info = _ir_info()
    row = SimpleNamespace(name='x); injected()', type_range="float", op_format="ND")

    with pytest.raises(utils.MsOpGenException) as error:
        info._add_input_output("input", row, ConstManager.PARAM_TYPE_REQUIRED)

    assert error.value.args[0] == ConstManager.MS_OP_GEN_INVALID_PARAM_ERROR


def test_excel_io_rejects_unsupported_format():
    info = _ir_info()
    row = SimpleNamespace(name="x", type_range="float", op_format="ND; injected")

    with pytest.raises(utils.MsOpGenException) as error:
        info._add_input_output("input", row, ConstManager.PARAM_TYPE_REQUIRED)

    assert error.value.args[0] == ConstManager.MS_OP_GEN_INVALID_PARAM_ERROR


@pytest.mark.parametrize(
    ("format_value", "expected_formats"),
    [
        ("ND", ["ND"]),
        ("NCHW,NHWC", ["NCHW", "NHWC"]),
        ("NCHW、NHWC", ["NCHW", "NHWC"]),
        ("NCHW , NHWC", ["NCHW", "NHWC"]),
        ("NCHW 、 NHWC", ["NCHW", "NHWC"]),
    ],
)
def test_excel_io_accepts_supported_format(format_value, expected_formats):
    parsed = _ir_info()._add_input_output(
        "input", SimpleNamespace(name="x", type_range="float", op_format=format_value),
        ConstManager.PARAM_TYPE_REQUIRED,
    )

    assert parsed["x"][ConstManager.INFO_PARAM_FORMAT_KEY] == expected_formats


def test_excel_attribute_name_rejects_code_injection():
    with pytest.raises(utils.MsOpGenException) as error:
        _ir_info()._add_attr("attr; injected()", "string", "")

    assert error.value.args[0] == ConstManager.MS_OP_GEN_INVALID_PARAM_ERROR


def test_tensorflow_attribute_name_rejects_code_injection():
    info = TFOpInfo(SimpleNamespace(input_path=""))
    info.attr_info = [["attr=__import__('os')", "string"]]

    with pytest.raises(utils.MsOpGenException) as error:
        info._generate_attr_info()

    assert error.value.args[0] == ConstManager.MS_OP_GEN_INVALID_PARAM_ERROR

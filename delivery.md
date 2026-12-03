# LuxCalc 交付验收汇总

## 终态回归测试
```text
test_division_by_zero_raises (test_basic.TestBasicCalculator.test_division_by_zero_raises) ... ok
test_formatted_output_precision (test_basic.TestBasicCalculator.test_formatted_output_precision) ... ok
test_four_operations (test_basic.TestBasicCalculator.test_four_operations) ... ok
test_invalid_or_unsafe_expression_raises (test_basic.TestBasicCalculator.test_invalid_or_unsafe_expression_raises) ... ok
test_operator_precedence_and_parentheses (test_basic.TestBasicCalculator.test_operator_precedence_and_parentheses) ... ok
test_unary_operators_and_compact_spacing (test_basic.TestBasicCalculator.test_unary_operators_and_compact_spacing) ... ok
test_invalid_input (test_engine_cli.TestCLI.test_invalid_input) ... ok
test_json_precision_and_negative_expression (test_engine_cli.TestCLI.test_json_precision_and_negative_expression) ... ok
test_plain_output (test_engine_cli.TestCLI.test_plain_output) ... ok
test_arithmetic (test_engine_cli.TestRegression.test_arithmetic) ... ok
test_invalid (test_engine_cli.TestRegression.test_invalid) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.171s

OK
```

## 变更文件清单
```text
 M src/luxcalc/engine.py
 A tests/test_engine_cli.py
?? delivery.md
?? test-report.md
```

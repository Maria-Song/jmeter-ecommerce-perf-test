@echo off
chcp 65001
echo ============================================
echo    电商全链路压测 - 正式执行脚本
echo ============================================
echo.

:: 设置变量（已修正路径）
set JMETER_HOME=D:\JMeter\apache-jmeter-5.6.3
set TEST_PLAN=D:\JMeterProjects\Project-two\Ecommerce_Pro\test_plans\Ecommerce_Full_Test.jmx
set RESULT_BASE=D:\JMeterProjects\Project-two\Ecommerce_Pro\results

:: 生成时间戳（修复中文日期问题）
set YEAR=%date:~0,4%
set MONTH=%date:~5,2%
set DAY=%date:~8,2%
set HOUR=%time:~0,2%
set MINUTE=%time:~3,2%
set SECOND=%time:~6,2%

:: 处理小时前面有空格的情况
set HOUR=%HOUR: =0%

:: 使用数字时间戳，避免中文
set TIMESTAMP=%YEAR%%MONTH%%DAY%_%HOUR%%MINUTE%%SECOND%
set RESULT_JTL=%RESULT_BASE%\jtl\result_%TIMESTAMP%.jtl
set RESULT_HTML=%RESULT_BASE%\html\report_%TIMESTAMP%

echo [配置信息]
echo JMeter路径: %JMETER_HOME%
echo 测试计划: %TEST_PLAN%
echo 时间戳: %TIMESTAMP%
echo JTL结果: %RESULT_JTL%
echo HTML报告: %RESULT_HTML%
echo.

:: 创建目录
if not exist "%RESULT_BASE%\jtl" mkdir "%RESULT_BASE%\jtl"
if not exist "%RESULT_BASE%\html" mkdir "%RESULT_BASE%\html"
if not exist "%RESULT_HTML%" mkdir "%RESULT_HTML%"

echo [1/3] 开始执行压测...
echo 执行命令:
echo jmeter -n -t "%TEST_PLAN%" -l "%RESULT_JTL%"
echo.

"%JMETER_HOME%\bin\jmeter.bat" -n -t "%TEST_PLAN%" -l "%RESULT_JTL%"

if %errorlevel% neq 0 (
    echo.
    echo [错误] 压测执行失败！
    echo 错误代码: %errorlevel%
    pause
    exit /b 1
)

echo.
echo [2/3] 生成HTML报告...
echo 执行命令:
echo jmeter -g "%RESULT_JTL%" -o "%RESULT_HTML%"
echo.

"%JMETER_HOME%\bin\jmeter.bat" -g "%RESULT_JTL%" -o "%RESULT_HTML%"

if %errorlevel% neq 0 (
    echo.
    echo [错误] 报告生成失败！
    echo 错误代码: %errorlevel%
    pause
    exit /b 1
)

echo.
echo ============================================
echo [3/3] 测试完成！
echo ============================================
echo.
echo 结果文件: %RESULT_JTL%
echo 报告路径: %RESULT_HTML%\index.html
echo.
pause

start "" "%RESULT_HTML%\index.html"
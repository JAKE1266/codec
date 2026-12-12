# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.0] - 2026-11-28

### 新增
- base64:标准/URL 安全双字母表,编码 padding 可去,解码空白宽容 + padding 自动补齐 + 字母表归一化
- hex:大写/分隔符输出;解码接受空格、冒号、0x 前缀,奇数长度与非法字符报错
- url:默认 %20 全转义,`--plus-space` 表单语义;解码 `+` → 空格默认开启可关;中文 UTF-8
- `detect()`:启发式格式检测(hex/url/base64 候选与解码预览)
- CLI:b64/hex/url 三模式 encode|decode + detect,支持参数、stdin(`-`)、`--raw` 二进制输出
- 27 个单元测试(RFC 4648 向量锚定);GitHub Actions 构建真实 wheel 后于三系统 × 三 Python 版本 CI

### 修复
- CLI 标准流统一 UTF-8,旧编码控制台(如英文 Windows 的 cp1252)下中文输出不再崩溃

### 改进
- CI 构建真实 wheel 并离线安装,在仓库外运行已安装冒烟与全部测试;新增 cp1252 控制台回归测试
- sdist 包含更新日志与测试文件

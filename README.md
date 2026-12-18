> **已并入 [pykit](https://github.com/JAKE1266/pykit)，请使用 pykit codec** — 本仓库保留为历史参考。

# codec

零依赖的编解码命令行工具:**base64 / hex / url** 三种编码的编码与解码。解码宽容(缺 padding 自动补、空白/冒号/`0x` 前缀统统接受),格式自动检测,支持参数、stdin(`-`)与二进制输出(`--raw`)。只依赖 Python 标准库。

## 特性

- **base64** — 标准 / URL 安全(`-_`)双字母表,`--urlsafe` 解码时对 `+/` 做归一化,缺 padding 宽容补齐;RFC 4648 全向量锚定
- **hex** — 输出可大写、可带分隔符(`--sep " "` 或 `":"`);解码忽略空格/冒号/`0x` 前缀,奇数长度与非法字符明确报错
- **url** — 默认全转义(`%20`),`--plus-space` 用 `+`(表单语义);解码时 `+` → 空格默认开启、`--no-plus-space` 关闭,中文 UTF-8 原生支持
- **格式检测** — `detect` 按字符集特征给出候选(hex / url / base64)与解码预览;二进制结果自动转 hex 展示
- **二进制友好** — 解码结果不是合法 UTF-8 时提示用 `--raw` 直出字节,管道对接 `xxd` 等
- **零依赖** — 仅标准库(base64 / binascii / re / urllib.parse / argparse)

## 安装

```bash
pip install .        # 本地安装
# 或直接运行
python -m codec --help
```

## 使用

```bash
# base64
codec b64 encode "hello"               # aGVsbG8=
codec b64 decode aGVsbG8=
codec b64 encode "text" --urlsafe      # URL 安全字母表

# hex
codec hex encode "hello" --sep " "     # 68 65 6c 6c 6f
codec hex decode "48:65:6C:6C:6F"      # 宽容:冒号/空格/0x 前缀都行

# url
codec url encode "中文 参数"            # %E4%B8%AD%E6%96%87%20%E5%8F%82%E6%95%B0
codec url encode "a b" --plus-space    # a+b(表单语义)
codec url decode "a+b"                 # a b(默认 + 还原为空格)

# 格式检测
codec detect Zm9vYmFy                  # [base64] foobar
codec detect "68 65 6c 6c 6f" --json

# 管道与二进制
echo hello | codec b64 encode -
codec hex decode "fffe" --raw | xxd
```

### API

```python
from codec import b64_encode, b64_decode, hex_encode, hex_decode, url_encode, url_decode, detect

b64_encode(b"hello")                       # "aGVsbG8="
b64_decode("Zm9v\nYm Fy")                  # b"foobar"(空白宽容)
hex_decode("0x48:65")                      # b"He"
url_encode("中文")                          # "%E4%B8%AD%E6%96%87"
detect("Zm9vYmFy")                         # [{"format": "base64", "decoded": "foobar"}]
```

- `b64_decode(text, *, urlsafe=False)` — 空白忽略、padding 自动补;字母表外字符抛 `ValueError`
- `hex_decode(text)` — 奇数长度 / 非法字符抛 `ValueError`
- `url_encode(text, *, safe, plus_space)` / `url_decode(text, *, plus_space=True)` — 表单与纯 percent 两种语义
- `detect(text)` — 启发式候选列表,只报可能不作保证

## 测试

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

27 个单元测试:RFC 4648 全向量、缺 padding / 空白宽容往返、URL 安全字母表与归一化解码、hex 大写/分隔/0x/奇数长度、url 中文与 `+` 双语义、检测候选(hex/url/base64 与普通文本不误判)+ CLI 端到端(三模式往返/`--urlsafe` 字母表差异/stdin/`--raw` 二进制提示/JSON 检测/错误处理、非 UTF-8 终端)。

## CI

GitHub Actions 构建 wheel/sdist 后,在 ubuntu-24.04 / windows / macos × Python 3.9 / 3.11 / 3.13 的九个组合中离线安装真实 wheel,并于仓库外运行已安装冒烟与全部测试。

## License

MIT

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [difftool](https://github.com/JAKE1266/difftool) 文本差异 · [wordfreq](https://github.com/JAKE1266/wordfreq) 词频统计 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [envcheck](https://github.com/JAKE1266/envcheck) .env 校验 · [ipcalc](https://github.com/JAKE1266/ipcalc) 子网计算器 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [csv2md](https://github.com/JAKE1266/csv2md) CSV→Markdown · [namecase](https://github.com/JAKE1266/namecase) 命名风格转换 · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [stopwatch](https://github.com/JAKE1266/stopwatch) 正计时秒表 · [wordwrap](https://github.com/JAKE1266/wordwrap) 按显示宽度换行 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [checksum](https://github.com/JAKE1266/checksum) 批量校验和 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [passgen](https://github.com/JAKE1266/passgen) 密码/口令生成 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [datecalc](https://github.com/JAKE1266/datecalc) 日期计算 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [colortool](https://github.com/JAKE1266/colortool) 颜色换算与对比度 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*

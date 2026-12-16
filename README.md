![FORMA OBSCURA · 形与暗室](docs/forma-obscura.svg)

# FORMA OBSCURA · 形与暗室

[English](README.en.md)　/　[直接下载 Skill](https://github.com/jose070805/forma-obscura/releases/download/v1.1.0/forma-obscura.zip)　/　[阅读创作方法](skills/forma-obscura/SKILL.md)

**第一眼看见什么，第二眼才发现什么？**

一个字的空隙可以容纳一处风景。同一个镜头再次出现，少了一件东西，就过去了很多年。

Forma Obscura 是为 Codex 写的艺术指导 Skill。它从实际文案、底图和观看距离出发，帮你处理中文排版、海报与封面、片名字卡、作品集、建筑展板和网页。交给它一张现稿，它也可以先指出最影响画面的一处关系，再用实稿验证修改。

## 中文字体艺术指导 · v1.1

[选字与笔画练习](skills/forma-obscura/references/chinese-type.md)　/　[豆包工作版 ZIP](https://github.com/jose070805/forma-obscura/releases/download/v1.1.0/forma-obscura-doubao.zip)

> 用 $forma-obscura 试排「风过长廊」。给我两种字形方向，只改一笔表达风向，并写一条准确到每个字的生成提示词。

豆包工作用户在技能页选择上传技能，导入豆包工作版 ZIP。两个版本都包含四项中文文字练习，不附字体文件或私人样张。

## 安装

把下面这句发给 Codex 即可。

```text
请用 $skill-installer 安装 https://github.com/jose070805/forma-obscura/tree/main/skills/forma-obscura
```

也可以下载上面的 ZIP，将里面的 `forma-obscura` 文件夹放入 `$CODEX_HOME/skills/`。默认目录是 `~/.codex/skills/`。确认文件位于 `skills/forma-obscura/SKILL.md`。安装后在新会话里用 `$forma-obscura` 调用。

## 从一个具体问题开始

> 用 $forma-obscura 给这张封面改稿。保留照片和片名，让两个字之间的距离表达两个人的关系。按手机缩略图检查，保留可编辑文字。

> 用 $forma-obscura 看这段片头。找出观众第一次读完片名的时刻。只给剪辑建议，保留原有音乐与镜头。

> 用 $forma-obscura 审这张建筑展板。站在两米外要能先读出剖面的空间关系，走近后再看到尺寸。只动标题和注记。

## 四张练习

| [01　间隙](skills/forma-obscura/references/plates/interval.svg) | [02　暮色](skills/forma-obscura/references/plates/afterimage.svg) |
| --- | --- |
| ![字距与停顿](skills/forma-obscura/references/plates/interval.svg) | ![深环与亮核](skills/forma-obscura/references/plates/afterimage.svg) |
| 缩到 160 像素，红点会把一个词拆成两个吗？ | 抽掉颜色，最先看到的还是圆心吗？ |
| **03　双基线** | **04　重访** |
| ![中西文对齐](skills/forma-obscura/references/plates/two-baselines.svg) | ![同机位的三次变化](skills/forma-obscura/references/plates/return.svg) |
| 汉字与两行西文的外框等高，字面看起来也等重吗？ | 遮住时间码，哪一帧让你感觉有东西消失了？ |

## 带上自己的参考库

四张练习随包附带。核心指导可以直接阅读，离线检索工具只使用 Python 3.9 及以上版本的标准库。实际制图或剪辑取决于当前环境可用的工具。

在安装好的 Skill 目录运行下面的命令。

```sh
python -X utf8 scripts/pick.py -k notes 封面 负空间
python -X utf8 scripts/pick.py -k fonts 基线
python -X utf8 scripts/pick.py --check
```

按[参考库格式](skills/forma-obscura/references/catalog.md)准备自己的 `assets.json`，通过 `--root` 或 `FORMA_OBSCURA_LIBRARY` 指定目录。检索脚本只读、离线运行。检索结果和打开的原图可能进入当前会话，请按项目的保密要求选材。

---

[查看全部示例数据](skills/forma-obscura/references/assets.json)　·　[运行测试](tests/test_catalog.py)

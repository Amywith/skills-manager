# 技能管理中心

每个技能保留独立目录和仓库。用一份本地清单查找技能、检查变化，再由助手按需打包、比较版本和维护 GitHub 导航。

## 安装与使用

需要 Python 3.9 或更高版本，仅用标准库。首次安装可在终端执行以下命令。

```sh
git clone https://github.com/Amywith/skills-manager.git ~/.codex/skills/skills-manager
cd ~/.codex/skills/skills-manager
python3 scripts/catalog.py
```

打开 `~/.codex/skill-catalog/index.md` 即可查看清单。设置了 CODEX_HOME 时用它替代 ~/.codex。已有同名目录时先比较差异，避免覆盖。

在支持 Skill 的助手里试试这些指令。

- 用 `$skills-manager` 刷新清单，找出功能相近的技能。
- 对比指定技能与 GitHub 默认分支，只列差异。
- 把选中的技能打包给另一台电脑，附上安装说明。
- 发布指定技能，验证后更新公开导航。

## 分类配置

可选的 `~/.codex/skill-catalog/labels.json` 按来源和目录名设置中文名、类别和仓库。来源可以是 Codex、Agents 或系统。

```json
{
  "Codex/skills-manager": {
    "title": "技能管理中心",
    "group": "工具",
    "repo": "Amywith/skills-manager"
  }
}
```

扫描脚本读取 Codex、~/.agents/skills 和 Codex 系统技能目录中的直接子目录。它对比上次扫描的文件指纹，忽略隐藏文件、符号链接文件、依赖和缓存，不联网、不删除技能。清单含本机路径，请留在本地。

GitHub 操作由具备相应权限的助手按 [技能规则](SKILL.md) 执行。脚本不会自动发布、备份或覆盖远端。相关项目见 [技能导航](https://github.com/Amywith/my-skills)。

## 版本记录

**v1.0.0**　首次发布。支持本地分类、变化检测、同名与相同内容检查，以及助手执行的仓库管理流程。

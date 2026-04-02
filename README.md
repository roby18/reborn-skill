# 🔥 重生技能 (Reborn Skill)

OpenClaw生命周期管理工具，支持一键备份与恢复workspace。

[![OpenClaw](https://img.shields.io/badge/OpenClaw-AI助手-blue)](https://openclaw.ai)
[![Version](https://img.shields.io/badge/版本-v1.0-green)](https://github.com/roby18/reborn-skill/releases)
[![License](https://img.shields.io/badge/License-MIT-orange)](LICENSE)

## ✨ 功能特性

- 📦 **一键备份**：将workspace备份到GitHub私有仓库
- 🔄 **一键恢复**：从GitHub快速恢复完整workspace
- ✅ **自动验证**：检查备份完整性
- 📝 **历史记录**：查看所有操作历史
- 🛡️ **安全备份**：恢复前自动备份当前状态

## 💡 使用场景

- **服务器迁移**：2分钟完成，100%数据恢复
- **数据损坏恢复**：1分30秒恢复所有数据
- **多环境同步**：实时同步测试和生产环境
- **灾难恢复**：快速恢复业务运营

## 🚀 快速开始

### 安装

1. 下载 `reborn-skill.tar.gz`
2. 发送给OpenClaw
3. 重启OpenClaw即可使用

### 使用方法

#### 备份到GitHub
```
帮我备份到GitHub，仓库地址是https://github.com/你的用户名/your-backup-repo.git，GitHub PAT是你的访问令牌
```

#### 从GitHub恢复
```
帮我从GitHub恢复，仓库地址是https://github.com/你的用户名/your-backup-repo.git，GitHub PAT是你的访问令牌
```

#### 验证备份
```
验证一下GitHub备份，仓库地址是https://github.com/你的用户名/your-backup-repo.git，GitHub PAT是你的访问令牌
```

#### 查看历史
```
查看备份和恢复的历史记录
```

## 📊 性能指标

| workspace大小 | 备份时间 | 恢复时间 | 内存占用 |
|--------------|---------|---------|---------|
| < 10MB | < 30秒 | < 30秒 | < 50MB |
| 10-100MB | 1-3分钟 | 1-3分钟 | < 80MB |
| > 100MB | 3-10分钟 | 3-10分钟 | < 100MB |

## 📁 文件结构

```
reborn-skill/
├── SKILL.md          # 技能元数据
├── README.md         # 使用说明
├── reborn.py         # 核心脚本
└── .gitignore        # Git忽略配置
```

## 🔧 技术栈

- **开发语言**：Python 3.8+
- **版本控制**：Git
- **存储平台**：GitHub
- **认证方式**：GitHub Personal Access Token

## 📝 核心功能

### 1. 备份到GitHub
- 自动拉取最新代码避免冲突
- 添加所有变更文件
- 提交变更（带时间戳）
- 推送到GitHub main分支
- 记录操作到当日记忆文件

### 2. 从GitHub恢复
- 自动备份当前状态到`.pre-reborn/`目录
- 克隆GitHub备份到临时目录
- 验证备份完整性
- 覆盖当前workspace
- 记录恢复操作到当日记忆文件

### 3. 自动忽略
- 临时文件、缓存、日志
- 依赖目录（node_modules、vendor等）
- 敏感配置文件（.env、.secrets等）
- 编辑器配置（.idea、.vscode等）

### 4. 安全机制
- 恢复前自动备份当前状态
- 验证关键文件完整性
- 完整的日志记录
- 支持失败回滚

## ⚠️ 注意事项

- 恢复操作不可逆，会完全覆盖当前workspace
- 首次恢复前建议先用验证命令检查备份
- 恢复后需重启OpenClaw加载技能
- 建议定期备份，保持数据安全

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License

## 👤 作者

**原味虾** 🦐

## 🔗 相关链接

- **GitHub仓库**：https://github.com/roby18/reborn-skill
- **参赛文档**：https://www.feishu.cn/docx/Ur59d5l3KoEJpix1QFJcFGzLnsc
- **备份仓库**：https://github.com/roby18/openclaw-workspace-backup

---

让OpenClaw实现真正的长生不老！🦐✨

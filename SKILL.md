# 🔥 重生 Skill

## 功能说明
让你的OpenClaw实现**完整的生命周期管理**能力：
- **备份**：一键将workspace备份到GitHub私有仓库
- **恢复**：从GitHub快速恢复完整的workspace数据
- **验证**：验证GitHub备份的完整性
- **历史**：查看所有备份和恢复操作历史

## 核心能力
1. **一键备份**：一句话触发完整备份，自动提交所有变更到GitHub
2. **一键恢复**：一句话触发完整恢复，自动从GitHub拉取备份
3. **冲突处理**：备份前自动拉取最新代码，避免仓库冲突
4. **安全备份**：恢复前自动备份当前状态到.pre-reborn目录
5. **完整验证**：自动检查关键文件（IDENTITY.md、USER.md、SOUL.md、MEMORY.md）
6. **历史记录**：自动记录所有操作到当日记忆文件

## 使用方法

### 备份到GitHub
```plaintext
帮我备份到GitHub，仓库地址是https://github.com/你的用户名/your-backup-repo.git，GitHub PAT是你的访问令牌
```

### 从GitHub恢复
```plaintext
帮我从GitHub恢复，仓库地址是https://github.com/你的用户名/your-backup-repo.git，GitHub PAT是你的访问令牌
```

### 验证备份
```plaintext
验证一下GitHub备份，仓库地址是https://github.com/你的用户名/your-backup-repo.git，GitHub PAT是你的访问令牌
```

### 查看历史
```plaintext
查看备份和恢复的历史记录
```

## 配置要求

### 前置条件
1. **GitHub仓库**：创建一个空的私有仓库，不要初始化README、.gitignore等文件
2. **GitHub PAT**：生成具有repo权限的Personal Access Token
3. **Git工具**：本地已安装git命令（OpenClaw环境默认已安装）

### 备份范围
**自动备份的内容：**
- 所有.md配置文件（SOUL.md/USER.md/IDENTITY.md/MEMORY.md等）
- 所有自定义Skill目录
- memory目录下的所有记忆文件
- workspace下的所有项目数据

**自动忽略的内容：**
- 临时文件、缓存、日志
- 依赖目录（node_modules、vendor等）
- 敏感配置文件（.env、.secrets等）
- 编辑器配置（.idea、.vscode等）
- 参赛材料、临时备份目录

## 备份流程
1. 拉取最新代码避免冲突
2. 添加所有变更
3. 检查是否有变更
4. 提交变更
5. 推送到GitHub

## 恢复流程
1. 安全备份当前状态到.pre-reborn目录
2. 克隆GitHub备份到临时目录
3. 验证仓库结构和关键文件
4. 覆盖当前workspace
5. 记录恢复操作到当日记忆文件
6. 清理临时文件

## 注意事项

### ⚠️ 重要警告
1. **不可逆操作**：恢复会完全覆盖当前workspace，执行前请确认
2. **备份验证**：首次恢复前建议先用"验证"命令检查备份完整性
3. **Git状态**：如果当前workspace有未提交的变更，恢复后会丢失
4. **技能刷新**：恢复后需要重启OpenClaw才能加载新恢复的技能

### 🔄 推荐工作流
1. 首次使用"备份"功能配置GitHub仓库
2. 定期（如每日）手动或自动备份workspace到GitHub
3. 数据损坏或换机器时，使用"恢复"功能一键还原
4. 继续使用"备份"功能，保持备份连续性

## 常见问题

**Q: 恢复失败怎么办？**
A: 当前workspace已自动备份到`.pre-reborn/`目录，可以手动复制文件恢复。

**Q: 恢复后技能不生效？**
A: 需要重启OpenClaw才能加载新恢复的技能。使用重启命令或重启服务。

**Q: 可以从其他人的备份恢复吗？**
A: 技术上可行，但不建议。会继承他人的身份、记忆和配置，可能导致混乱。

**Q: 恢复后Git历史会丢失吗？**
A: 不会。保留了.git目录，Git提交历史完整保留。

**Q: 备份会不会泄露隐私？**
A: 所有备份都传到你自己的私有仓库，且自动忽略敏感配置文件，不会泄露隐私。

## 技术细节

### 备份路径
- 临时克隆目录：`/tmp/openclaw-reborn-{timestamp}/`
- 恢复前备份：`workspace/.pre-reborn/`
- 操作日志：`/tmp/openclaw-reborn.log`

### 关键文件验证
备份和恢复时会验证以下关键文件是否存在：
- IDENTITY.md
- USER.md
- SOUL.md
- MEMORY.md

### 记录格式
操作会以以下格式记录到当日记忆文件：
```markdown
## 备份操作
- 备份时间：YYYY-MM-DD HH:MM:SS
- 备份目标：https://github.com/...
- 状态：✅ 备份成功

## 重生操作
- 重生时间：YYYY-MM-DD HH:MM:SS
- 备份来源：https://github.com/...
- 状态：✅ 重生成功
```

## 版本信息
- **版本**：v1.0
- **更新日期**：2026-04-02
- **兼容性**：OpenClaw 全版本
- **依赖**：无（独立运行）
- **Python版本**：3.8+

---

让OpenClaw实现真正的长生不老！🦐✨

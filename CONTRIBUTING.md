# 贡献指南

感谢你对 Music Organizer 的关注!我们欢迎各种形式的贡献。

## 如何贡献

### 报告 Bug

如果你发现了 bug,请在 GitHub Issues 中创建一个新的 issue,并包含以下信息:

- 清晰的标题和描述
- 重现步骤
- 预期行为和实际行为
- 你的环境信息(操作系统、Python版本等)
- 如果可能,提供最小可复现示例

### 提出新功能

如果你有新功能的想法:

1. 先在 Issues 中搜索,确保没有重复
2. 创建一个新的 issue,描述你的想法
3. 等待维护者的反馈

### 提交代码

1. Fork 这个仓库
2. 创建你的特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交你的改动 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建一个 Pull Request

## 开发环境设置

```bash
# 克隆仓库
git clone https://github.com/PerryLink/music-organizer.git
cd music-organizer

# 安装 Poetry(如果还没有)
curl -sSL https://install.python-poetry.org | python3 -

# 安装依赖
poetry install

# 运行测试
poetry run pytest

# 运行代码检查
poetry run ruff check src/
poetry run black --check src/
```

## 代码规范

- 使用 Black 进行代码格式化
- 使用 Ruff 进行代码检查
- 遵循 PEP 8 规范
- 为新功能添加测试
- 更新相关文档

## 提交信息规范

使用清晰的提交信息:

- `feat: 添加新功能`
- `fix: 修复bug`
- `docs: 更新文档`
- `style: 代码格式调整`
- `refactor: 重构代码`
- `test: 添加测试`
- `chore: 构建/工具链更新`

## 测试

确保所有测试通过:

```bash
poetry run pytest -v
```

添加新功能时,请同时添加相应的测试。

## 文档

如果你的改动影响了用户使用方式,请更新 README.md 和相关文档。

## 行为准则

- 尊重所有贡献者
- 保持友好和专业
- 接受建设性的批评
- 关注对项目最有利的事情

## 问题?

如果你有任何问题,欢迎在 Issues 中提问!

---

再次感谢你的贡献! 🎉

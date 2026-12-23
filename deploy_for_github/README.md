# 喵护 MiaoCare · 宠物健康助手智能体

《人工智能技术》期末项目 · 猫系「莓果奶咖」主题 · 面向家庭犬猫的循证健康咨询与就医分诊 Web 应用。

本仓库是**可直接部署到 Render 的运行版**，只保留运行、构建知识库与自动化测试所需文件（42 个文件，约 0.8 MB），不含大体积截图、Word/PDF 和开发素材。

- **默认模式**：无需密钥，内置演示引擎（规则路由 + BM25 私有检索 + 结构化模板）。
- **可选在线模型**：在 Render 控制台设置 `LLM_API_KEY` 即可启用 OpenAI 兼容模型；密钥只从服务端环境变量读取。
- **核心能力**：34 篇 / 115 小节专属知识库；10 节点、9 连接工作流；七章系统提示词；固定五栏结构化回答；多轮风险升级；拒答与急症红线。
- **验证**：51 项自动化测试全部通过；首页 `#/chat`、`#/knowledge`、`#/workflow`、`#/prompt`、`#/settings`。

## Render 部署

仓库根目录已包含 `render.yaml`。Render 新建 **Blueprint** 并连接本仓库后会自动读取：

- Runtime：Node
- Build Command：`npm run build:kb`
- Start Command：`npm start`
- Plan：`free`
- `LLM_API_KEY`：可留空（演示模式）

## 本地运行

```powershell
npm start        # http://localhost:8787
npm test         # 51 项自动化测试
```

环境：Node.js ≥ 22，运行时零第三方依赖。

## 完整交付

完整提交包包含猫系项目 Word（精简版 12 页）、自主知识库 TXT/Word/PDF、14 张真实界面截图、测试记录和部署说明，随课程作业另行提交。

> 本应用仅用于健康科普与分诊演示，不替代执业兽医面诊、诊断或处方；急症请立即就医。

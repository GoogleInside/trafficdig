# TrafficDig — 网站流量查询与 SEO 体检

在 AI 对话中研究网站流量、寻找新网站，用免费的 HTML SEO 工具检查自己的网站。[English](README.md)

| 能力 | 不登录可以用什么 | 完整使用 |
|---|---|---|
| 静态 HTML SEO 体检 | 免费 CLI，本地目录可完全离线运行 | 无需升级 |
| 新网站发现 | 按网站访问规则浏览[新网站榜](https://trafficdig.com/new-sites) | Pro MCP `new_sites` |
| 竞品流量、增长和关键词 | 浏览 [TrafficDig 首页](https://trafficdig.com) | [已上线的 Pro MCP](https://trafficdig.com/zh/mcp)，个人密钥，6 个只读工具 |

先找方向，再比较竞品已有数据，最后检查自己的网站 HTML。开源代码采用 MIT 协议；线上数据和 Pro 服务另按网站规则提供。目前没有免登录 MCP 试用接口。

## 网站流量分析：TrafficDig 的产品功能

在挑赛道和做产品之前，用[网站流量查询](https://trafficdig.com)了解收录网站的月访问量与增长，再进入域名详情看注册时间、主要关键词和广告／支付信号。数据是否可用取决于域名和月份，不能将这些信号当成已核实收入。

| 产品功能 | 可以研究什么 | 官网入口 |
|---|---|---|
| 网站流量查询与详情页 | 已收录的月访问量、增长、注册时间与关键词 | [域名详情示例](https://trafficdig.com/canva.com) |
| 月度流量榜 | 按月比较网站的访问量 | [网站流量榜](https://trafficdig.com/leaderboard/traffic/top) |
| 增长网站发现 | 找流量正在增长的网站 | [增长网站榜](https://trafficdig.com/fastest-growing-websites) |
| 按国家发现新网站 | 对照不同市场的新站群体 | [美国新网站榜](https://trafficdig.com/new-sites/us) |
| 按注册月份发现新网站 | 区分注册月份和流量数据月份 | [2026 年 10 月注册网站](https://trafficdig.com/new-sites/2026/10) |
| 竞品拆解与竞品流量 | 对比域名流量与关键词，用 Pro MCP 查询广告账号关联 | [竞品研究入口](https://trafficdig.com) |
| SEO 体检 | 本仓库免费 CLI 检查导出的 HTML | [TrafficDig](https://trafficdig.com)与下方工具 |
| 网站研究指南 | 已发布的网站研究方法与教程 | [TrafficDig 指南](https://trafficdig.com/zh/guides) |
| 远程 MCP（Pro） | 在兼容 AI 客户端调用 6 个只读查询 | [MCP 接入教程](https://trafficdig.com/zh/mcp) |

阅读已发布的 [TrafficDig 指南](https://trafficdig.com/zh/guides)了解网站研究方法，按照 [MCP 接入教程](https://trafficdig.com/zh/mcp)连接 AI 客户端。远程 Pro MCP 服务现已上线。这里的 SEO 体检是仓库 CLI，不代表主站已有在线 SEO 体检 API。

## 常见问题：新网站发现与竞品流量

**TrafficDig 是 Similarweb alternative 吗？** 对关注网站流量、关键词和新网站发现的开发者，它提供另一种研究路径。覆盖范围、数据口径与可用维度不同，不承诺与 Similarweb 功能或数据完全一致，也不提供其 API。

**不配置 MCP 可以查网站流量吗？** 可以按网站访问规则浏览[官网](https://trafficdig.com)与[新网站榜](https://trafficdig.com/new-sites)。远程 MCP 需要 Pro 个人密钥，本地 SEO checker 免费。

**网站流量分析能证明竞品赚钱吗？** 不能。访问量、增长、广告及支付信号用于提出研究假设，不能证明收入、利润或共同所有者。

## 免费体检

Python 3.10 及以上，无第三方依赖、无需账户或密钥：

```sh
python3 cli/trafficdig-seo-check ./public
python3 cli/trafficdig-seo-check https://trafficdig.com --json
python3 -m unittest discover -s tests -v
```

检查 title/description 长度、h1、canonical、hreflang 双向、robots/noindex、sitemap 可达与条目数、OG/Twitter 卡、JSON-LD 语法、图片 alt、内链和可选 llms.txt。每条问题带来源和修复建议。退出码：0 无问题，1 有检查项，2 参数或目标无效。

目录模式只读本地文件、不联网，并检查本地内链目标。网址模式读取一个页面、直接语言版本及站点辅助文件，不爬取全部内链、不执行 JavaScript。sitemap 索引只统计子地图链接，不递归读取。字符长度是经验建议，不是排名分数或收录保证。默认最多检查 50 个本地 HTML（`--max-pages`），每请求超时 15 秒（`--timeout`），每资源 5 MiB。网址模式会访问页面声明的语言版本主机。

## Skill 与 Claude Code 插件

支持 Agent Skills 的客户端可加载 `skills/trafficdig/`。入口按流量研究、新网站发现、SEO 体检读取对应说明。[使用文档](skills/trafficdig/docs/index.html)。

从 GitHub 安装 Claude Code 插件：

```text
/plugin marketplace add GoogleInside/trafficdig
/plugin install trafficdig@trafficdig
```

在本地克隆的仓库里，也可以改用 `/plugin marketplace add .`。插件提供 `.mcp.json` 并声明敏感配置 `trafficdig_token`。在客户端受保护设置中填写，不提交真实密钥。各客户端对 userConfig 支持不同；不支持替换时，用客户端凭据存储直接配置远程 MCP。免费 CLI 无需启用认证插件。

## MCP 接入

按照已发布的 [TrafficDig MCP 接入教程](https://trafficdig.com/zh/mcp)登录，Pro 用户在「账户 → MCP 接入」创建个人密钥。账户锚点是 `/account#mcp`；网站研究方法见[指南](https://trafficdig.com/zh/guides)。

传输使用 Streamable HTTP：`https://trafficdig.com/mcp/<PERSONAL_KEY>`，或裸端点 `https://trafficdig.com/mcp` 配合 `Authorization: Bearer <PERSONAL_KEY>`。这些是配置模板，不是公开浏览链接。支持时优先用受保护请求头；URL 密钥可能进入日志。不要分享或提交密钥。

| 工具 | 用途 |
|---|---|
| `search_sites` | 在最新流量榜按文字、访问量、广告或支付信号筛选 |
| `get_site` | 单个域名的流量、增长、注册时间及关键词 |
| `list_board` | 月度流量或增长榜 |
| `new_sites` | 按注册月份找网站 |
| `related_sites` | 按广告账号找关联网站 |
| `keyword_lookup` | 按关键词找网站 |

[真实参数、返回和限制](skills/trafficdig/references/traffic-research.md)。列表默认 10 条、最多 25 条；未知值保留 null。目前类别筛选不可用。共享广告账号不能证明同一所有者，广告或支付信号不能证明收入，未收录不能解释成流量为零。

所有 MCP 调用均需 Pro。无效、撤销或过期密钥返回 401；非 Pro 返回 402；限额返回 429 与 Retry-After。每密钥每小时 120 次、UTC 每日 1000 次，包括协议请求。`server.json` 是待登记文件，不代表已发布到 MCP Registry。仓库不包含个人密钥。

示例：“比较两个域名最新收录月份的访问量和关键词”；“找某注册月份的 10 个新网站并分析赛道”；“检查我的导出 HTML 的 SEO”。

## 参与贡献

CLI 保持标准库、只读；新行为加入本地夹具与 unittest，提交前运行上述测试。仓库使用 MIT 协议。

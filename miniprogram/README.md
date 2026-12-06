# 跑者路书 · 小程序（miniprogram）

M2 路线详情页 + 首页路线列表 + 规划器（目标距离/主题寻踪）均已落地为微信小程序原生代码。**双轨数据源**：云数据库优先，未开通云环境时自动回退本地种子数据——导进开发者工具即可编译预览，不受云授权阻塞。

## 目录结构

```
miniprogram/
├─ app.js / app.json / app.wxss / sitemap.json
├─ data/
│  ├─ route-ljz_water_ring.js     # 种子：陆家嘴水环（GPX 实测，28 节点/28 段/16 POI）
│  └─ route-dongan_greenway.js    # 种子：东岸绿道（OSM authoring，22 节点/21 段/11 POI）
│                                  #   └ 每条种子内含 route/nodes/segments/pois 四段（单一数据源）
├─ images/
│  ├─ marker-node.png             # 节点圆点（tools/make_marker_icons.py 生成）
│  └─ marker-start.png            # 起点圆点
├─ pages/
│  ├─ index/                      # 首页：路线列表 + 规划器入口（2026-10-14）
│  ├─ route-detail/               # M2 路线详情页（地图分色+段卡联动+反查+筛选）
│  └─ planner/                    # 规划器：目标距离+主题寻踪+候选+地图预览（2026-10-14）
└─ utils/
   ├─ data-source.js              # 双轨数据源（云优先 / 本地回退）+ 路线列表
   ├─ planner.js                  # 规划引擎逻辑（移植自 tools/route_planner.py）
   └─ coord-transform.js          # WGS-84 → GCJ-02
cloudfunctions/
└─ import-seed-data/              # 云函数：种子数据灌入云数据库（幂等可重跑）
project.config.json               # 项目配置（appid 待填）
```

## 5 步跑起来

1. **注册小程序**（个人主体，免费）：微信公众平台 → 小程序 → 注册，拿到 AppID。
2. **填入 appid**：用微信开发者工具「导入项目」选择本目录（`project.config.json` 已配置好），或直接把 `project.config.json` 里的 `"appid": "touristappid"` 改成真实 AppID。
3. **编译预览**：此时不依赖云开发——页面右上徽标显示「数据源：本地种子」，地图/12 段卡片/联动交互全部可用。
4. **（可选）开通云开发**：开发者工具 → 云开发 → 开通（免费环境，**不要点"发布上线"**，否则 15 天后转付费）。开通后把环境 ID 填进 `miniprogram/app.js` 顶部的 `CLOUD_ENV`。
5. **灌数据**：右键 `cloudfunctions/import-seed-data` →「上传并部署：云端安装依赖」→ 云函数控制台点「运行」→ 返回 `{inserted:{routes:1,segments:12,nodes:12}}` 即成功。刷新小程序，徽标变「数据源：云数据库」。

## 坐标系（重要，2026-10-13 真机偏差修复）

- **数据层存 WGS-84**（GPS 原始坐标，华为 GPX 导出格式）：种子数据 `data/route-<routeId>.js`、云数据库三个集合均如此
- **展示层用 GCJ-02**（火星坐标）：小程序 `<map>` 腾讯地图底图、高德、百度国内版
- 两者在上海相差约 300~600m，直接混用会导致轨迹整体漂移、"点不在路上"（已实测：起点偏移 406m）
- 转换在 `utils/data-source.js` 出口统一完成（`utils/coord-transform.js`，国测局标准算法），**页面代码无感知**；数据库保留原始坐标，保真可回溯
- 注意：转换非幂等（对已转换坐标再转会再次偏移），`data-source.js` 用深拷贝保证只转一次；今后新增数据源（其他 GPX/KML）同样遵守"入库 WGS-84、出口转 GCJ-02"

## 数据更新流程

改数据不用碰小程序代码：

```
data/processed/*.json（勘校/编辑）
  → python tools/merge_access.py              # 把 data/access/<routeId>.json 合并进节点 access 字段
  → python tools/export_miniprogram_data.py [--nodes ... --segments ...]
                                              # 生成两份同源种子（含 pois）
  → 本地模式：重新编译即生效
  → 云模式：重跑 import-seed-data 云函数（幂等，自动替换旧数据）
```

## 当前功能 vs 待办

| 已实现 | 待办 |
|---|---|
| 首页：路线列表（2 条路线：陆家嘴水环/东岸绿道，类型徽标+分段统计+每卡规划入口） | 段属性勘校（路面/灯光/厕所/过街点）后补 chips |
| 原生 map：分段分色 polyline + 节点 marker + 视野自适应 | M5 内容层（跑者贴士聚合，需先定内容源与合规设计） |
| 段卡片：公里/用时/均速/途经点/待勘校标记；主体段/延伸段标签按路线泛化 | 收藏列表支持重命名/备注 |
| 卡片↔地图双向联动、点击地图反查最近段、分段筛选 | 东岸绿道实跑校准（OSM authoring 数据，6 个插值节点待勘校） |
| 规划器：目标距离+8 主题多选+起点限定+配速+候选地图预览；**支持环线与线性路线** | — |
| 📍 定位起点：wx.getLocation 匹配最近节点一键填入（app.json 已声明定位权限） | — |
| ★ 候选收藏：本地 storage 持久化（上限 50 条），收藏区一键重跑（跨路线自动切换） | — |
| ⤓ 导出 GPX：候选轨迹（WGS-84 原始坐标）复制到剪贴板，可导入 Keep/Garmin 等运动 App | — |
| ↗ 转发分享：规划器带参数分享（对方打开自动重跑）、详情页带 routeId 分享 | — |
| 🧭 跨路线导航：任意起点（定位/节点名匹配/POI 搜索）→ 目标路线，Top5 入口推荐 + 步行/跑步距离预测 + 地图预览；步行段接腾讯位置服务（`config.js` 填 key = 真实城市路径，无 key 自动降级直线×1.35 估算） | 域名白名单 `apis.map.qq.com`（正式版需在 mp 后台配置）；起点 POI 搜索依赖 key |
| 主题寻踪：POI 按路线注册表加载（水环 16 个/东岸 11 个，随路线种子导出） | — |
| POI/便利性评分入库为一等实体（`data/pois/`、`data/access/` → 种子与节点 `access` 字段） | — |
| 数据来源徽标 + 官方口径脚注 | — |

## 规划器页说明（2026-10-14）

- 逻辑在 `utils/planner.js`，与 Python 原型 `tools/route_planner.py` 同源同评分（已对账：8km/日落12km/夜景+补给9km/整圈 21km 候选一致）
- 三类形态：点对点（返程靠公共交通）、往返（原地折返）、整圈；超额目标按整圈×n+往返段
- 主题寻踪：POI 注册表 16 个/8 主题，`themeHits` 按里程排序输出"途经"动线；`confidence=approx` 的 POI 标注"（位置约）"
- 里程口径：POI 与弧段均用「修正后累计里程」（S11 扣 463m 后），避免两套里程错位
- 便利性评分来自 `data/access/<routeId>.json` 合并入节点 `access` 字段（仅采信节点备注/方案文档记载的轨道交通：芳甸路站 9 号线/北洋泾路站 6 号线，未臆造）

## 注意

- 勘路数据来自骑行（页面显示均速而非跑步配速）。
- 5 个插值节点位置待现场勘校，卡片带「位置待勘校」标记。
- marker 图标由 `tools/make_marker_icons.py` 本地生成，无外部资源依赖。

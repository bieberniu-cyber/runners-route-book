// miniprogram/config.example.js — 第三方服务配置模板
//
// 用法：复制本文件为 config.js（同目录），填入自己的 key。
// config.js 已加入 .gitignore，不会进入公开仓库。
//
// 一、腾讯位置服务 key（用于跨路线导航的城市道路步行规划 + POI 搜索）
//     申请：https://lbs.qq.com → 控制台 → 创建应用 → 添加 key（勾选 WebServiceAPI）→ 免费，每日 1 万次
//     安全域名：小程序后台「开发管理 → 开发设置 → 服务器域名 → request 合法域名」加 https://apis.map.qq.com
//     留空 = 城市道路段自动降级为「直线 × 绕行系数」估算（跨路线导航仍可用，仅无真实路径）
//
// 二、ChatECNU 大模型（聊天助手「路路」）
//     申请：登录 https://chat.ecnu.edu.cn → 左下角头像 → 我的令牌 → 创建 API Key
//     安全域名：小程序后台「开发管理 → 开发设置 → 服务器域名 → request 合法域名」加 https://chat.ecnu.edu.cn
//     留空 = 聊天页自动停用，其余功能不受影响
module.exports = {
  QQMAP_KEY: '',
  ECNU_API_KEY: '',
  ECNU_MODEL: 'ecnu-plus', // 可选 'ecnu-max'（旗舰，较贵）
};

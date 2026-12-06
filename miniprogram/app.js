// miniprogram/app.js — 跑者路书小程序入口
// 云开发环境：未开通时 wx.cloud.init 会失败，utils/data-source.js 已做容错回退本地数据
const CLOUD_ENV = ''; // TODO: 开通云开发后填入环境 ID（云开发控制台 → 设置 → 环境 ID），形如 'runner-book-1g2h3f'

App({
  onLaunch() {
    if (CLOUD_ENV) {
      try {
        wx.cloud.init({ env: CLOUD_ENV, traceUser: false });
      } catch (e) {
        console.warn('[cloud] init 失败，使用本地种子数据', e);
      }
    }
  },
  globalData: {
    cloudEnv: CLOUD_ENV,
  },
});
